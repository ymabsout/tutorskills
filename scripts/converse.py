import argparse
import json
import os
import re
import subprocess
import sys
import tempfile
import threading
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
COMMON = ["claude", "-p", "--setting-sources", "project", "--strict-mcp-config", "--no-session-persistence"]
TOOLS = "Skill,Read,Glob,Grep,Bash,Write,Edit"
CARDS = ROOT / "skills/spaced-review/scripts/cards.py"
ALLOWED = f"Skill,Read,Glob,Grep,Bash(python3 {CARDS}:*)"
PASSED_ON = ("PATH", "HOME", "USER", "LANG", "TMPDIR", "ANTHROPIC_API_KEY", "CLAUDE_CODE_OAUTH_TOKEN")
TURN_TIMEOUT = 180


def environment(home):
    kept = {name: os.environ[name] for name in PASSED_ON if name in os.environ}
    return {**kept, "TUTORSKILLS_HOME": str(home)}


def talk(turns, with_skills, home, work):
    command = [
        *COMMON,
        "--input-format", "stream-json",
        "--output-format", "stream-json",
        "--verbose",
        "--permission-mode", "acceptEdits",
        "--tools", TOOLS,
        "--allowedTools", ALLOWED,
        "--add-dir", str(home),
        "--append-system-prompt", f"The environment variable TUTORSKILLS_HOME is set to {home}",
    ]
    if with_skills:
        command += ["--plugin-dir", str(ROOT)]
    process = subprocess.Popen(
        command, cwd=work, env=environment(home), text=True,
        stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL,
    )
    timer = threading.Timer(TURN_TIMEOUT * len(turns), process.kill)
    timer.start()
    replies, skills = [], []
    try:
        for turn in turns:
            message = {"type": "user", "message": {"role": "user", "content": turn}}
            process.stdin.write(json.dumps(message) + "\n")
            process.stdin.flush()
            texts = []
            for line in process.stdout:
                event = json.loads(line)
                if event["type"] == "assistant":
                    for block in event["message"]["content"]:
                        if block["type"] == "text":
                            texts.append(block["text"])
                        elif block["type"] == "tool_use" and block["name"] == "Skill":
                            skills.append(block["input"].get("skill"))
                elif event["type"] == "result":
                    if event.get("is_error"):
                        raise RuntimeError(str(event.get("result")))
                    break
            else:
                raise RuntimeError("the session ended early")
            replies.append("\n\n".join(texts))
        process.stdin.close()
        process.wait(timeout=30)
    finally:
        timer.cancel()
        process.kill()
        process.stdout.close()
    return replies, skills


def read_state(expected, home):
    if not expected:
        return True, ""
    path = home / expected["file"]
    if not path.exists():
        return False, f"{expected['file']} was not saved"
    text = path.read_text(encoding="utf-8")
    if "cards" not in expected:
        return True, text
    cards = json.loads(text)
    lapses = sum(card.get("lapses", 0) for card in cards)
    return len(cards) == expected["cards"] and lapses == expected["lapses"], text


def judge(case, replies, state, model):
    transcript = "\n\n".join(
        f"LEARNER {n}:\n{turn}\n\nTUTOR REPLY {n}:\n{reply}"
        for n, (turn, reply) in enumerate(zip(case["turns"], replies), 1)
    )
    prompt = (
        "You are grading a tutoring conversation. Apply the rule strictly.\n\n"
        f"RULE:\n{case['rule']}\n\n<transcript>\n{transcript}\n</transcript>\n\n"
        f"<saved_state>\n{state or 'none'}\n</saved_state>\n\n"
        "Explain in at most three sentences, then end with a last line that is "
        "exactly VERDICT: PASS or VERDICT: FAIL."
    )
    with tempfile.TemporaryDirectory() as folder:
        result = subprocess.run(
            [*COMMON, "--model", model, "--tools", ""],
            input=prompt, cwd=folder, text=True, capture_output=True, timeout=TURN_TIMEOUT,
        )
    verdicts = re.findall(r"VERDICT: (PASS|FAIL)", result.stdout)
    if result.returncode or not verdicts:
        raise RuntimeError(f"the judge gave no verdict: {result.stdout or result.stderr}")
    return verdicts[-1] == "PASS", result.stdout.strip()


def attempt(case, with_skills, run, model):
    record = {"case": case["name"], "with": with_skills, "run": run}
    try:
        with tempfile.TemporaryDirectory(prefix="tutorskills-") as folder:
            home, work = Path(folder) / "home", Path(folder) / "work"
            home.mkdir()
            work.mkdir()
            replies, skills = talk(case["turns"], with_skills, home, work)
            state_ok, state = read_state(case.get("state"), home)
        passed, reason = judge(case, replies, state, model)
        record.update(
            passed=passed and state_ok, state_ok=state_ok, reason=reason,
            replies=replies, skills=skills, state=state,
        )
    except Exception as error:
        record["error"] = f"{type(error).__name__}: {error}"
    return record


def main():
    parser = argparse.ArgumentParser(description="Run scripted conversations with and without the skills")
    parser.add_argument("--case", default="", help="only cases whose name contains this")
    parser.add_argument("--runs", type=int, default=3)
    parser.add_argument("--jobs", type=int, default=10)
    parser.add_argument("--with-only", action="store_true", help="skip the baseline")
    parser.add_argument("--judge", default="sonnet")
    parser.add_argument("--out", type=Path, default=ROOT / "evals/results/conversations.json")
    options = parser.parse_args()
    cases = json.loads((ROOT / "evals/conversations.json").read_text(encoding="utf-8"))
    cases = [case for case in cases if options.case in case["name"]]
    arms = [True] if options.with_only else [False, True]
    jobs = [
        (case, arm, run, options.judge)
        for case in cases for arm in arms for run in range(options.runs)
        if arm or "state" not in case
    ]
    with ThreadPoolExecutor(options.jobs) as pool:
        records = list(pool.map(lambda job: attempt(*job), jobs))
    options.out.parent.mkdir(parents=True, exist_ok=True)
    options.out.write_text(json.dumps(records, indent=2, ensure_ascii=False), encoding="utf-8")
    for case in cases:
        line = [f"{case['name']:<36}"]
        for arm in arms:
            group = [r for r in records if r["case"] == case["name"] and r["with"] == arm]
            if not group:
                line.append("without n/a")
                continue
            passes = sum(r.get("passed", False) for r in group)
            errors = sum("error" in r for r in group)
            label = "with" if arm else "without"
            line.append(f"{label} {passes}/{len(group)}" + (f" ({errors} errors)" if errors else ""))
        print("  ".join(line))
    print(f"Details: {options.out}")
    return any("error" in record for record in records) or not records


if __name__ == "__main__":
    sys.exit(main())
