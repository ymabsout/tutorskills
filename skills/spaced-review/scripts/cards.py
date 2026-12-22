import argparse
import json
import os
import sys
import tempfile
import uuid
from datetime import date, timedelta
from pathlib import Path

GROWTH = {"hard": 1.2, "good": 2.5, "easy": 3.5}
GRADES = ["again", *GROWTH]
MAX_INTERVAL = 365
FIRST_EASY = 4


class CardError(Exception):
    pass


def store_path():
    home = os.environ.get("TUTORSKILLS_HOME")
    return (Path(home) if home else Path.home() / ".tutorskills") / "cards.json"


def load(path):
    if not path.exists():
        return []
    try:
        cards = json.loads(path.read_text(encoding="utf-8"))
    except (json.JSONDecodeError, UnicodeDecodeError) as error:
        raise CardError(f"{path} is not valid JSON, nothing was changed: {error}")
    if not isinstance(cards, list):
        raise CardError(f"{path} should contain a list, nothing was changed")
    return cards


def save(path, cards):
    path.parent.mkdir(parents=True, exist_ok=True)
    handle, temporary = tempfile.mkstemp(dir=path.parent, suffix=".tmp")
    try:
        with os.fdopen(handle, "w", encoding="utf-8") as stream:
            json.dump(cards, stream, indent=2, ensure_ascii=False)
        os.replace(temporary, path)
    except BaseException:
        Path(temporary).unlink(missing_ok=True)
        raise


def next_interval(current, grade):
    if grade == "again":
        return 0
    if current == 0:
        return FIRST_EASY if grade == "easy" else 1
    return min(MAX_INTERVAL, max(current + 1, round(current * GROWTH[grade])))


def add(cards, items, today):
    if not isinstance(items, list):
        raise CardError("expected a JSON list of cards")
    known = {(card["topic"], card["front"]) for card in cards}
    added = []
    for item in items:
        if not isinstance(item, dict):
            raise CardError("each card must be an object")
        values = {}
        for field in ("topic", "front", "back"):
            value = item.get(field)
            if not isinstance(value, str) or not value.strip():
                raise CardError(f"each card needs a non-empty '{field}'")
            values[field] = value.strip()
        values["topic"] = values["topic"].lower()
        key = (values["topic"], values["front"])
        if key in known:
            continue
        known.add(key)
        added.append(
            {
                "id": uuid.uuid4().hex[:8],
                **values,
                "interval": 0,
                "due": today.isoformat(),
                "reviews": 0,
                "lapses": 0,
            }
        )
    cards.extend(added)
    return added


def find(cards, card_id):
    for card in cards:
        if card["id"] == card_id:
            return card
    raise CardError(f"no card with id {card_id}")


def due(cards, today, topic=None):
    ready = [card for card in cards if card["due"] <= today.isoformat()]
    return sorted(by_topic(ready, topic), key=lambda card: card["due"])


def by_topic(cards, topic):
    return [card for card in cards if not topic or card["topic"] == topic.lower()]


def grade(cards, card_id, result, today):
    card = find(cards, card_id)
    if card["due"] > today.isoformat():
        raise CardError(f"card {card_id} is not due until {card['due']}")
    card["interval"] = next_interval(card["interval"], result)
    card["due"] = (today + timedelta(days=card["interval"])).isoformat()
    card["reviews"] += 1
    card["lapses"] += result == "again"
    return card


def stats(cards, today):
    topics = {}
    for card in cards:
        topics[card["topic"]] = topics.get(card["topic"], 0) + 1
    upcoming = [card["due"] for card in cards if card["due"] > today.isoformat()]
    return {
        "total": len(cards),
        "due": len(due(cards, today)),
        "next_due": min(upcoming, default=None),
        "topics": topics,
        "failing": [card["id"] for card in cards if card["lapses"] >= 3],
    }


def question(card):
    return {key: card[key] for key in ("id", "topic", "front", "due", "lapses")}


def positive(value):
    number = int(value)
    if number < 1:
        raise argparse.ArgumentTypeError("must be at least 1")
    return number


def parser():
    root = argparse.ArgumentParser(description="Flashcards with spaced review")
    commands = root.add_subparsers(dest="command", required=True)
    commands.add_parser("add", help="add a JSON list of cards from stdin")
    listing = commands.add_parser("due", help="questions due today")
    listing.add_argument("--limit", type=positive, default=10)
    listing.add_argument("--topic")
    everything = commands.add_parser("list", help="all questions")
    everything.add_argument("--topic")
    for name in ("show", "remove"):
        commands.add_parser(name).add_argument("id")
    grading = commands.add_parser("grade")
    grading.add_argument("id")
    grading.add_argument("grade", choices=GRADES)
    commands.add_parser("stats")
    return root


def run(options, path, today, stdin):
    cards = load(path)
    if options.command == "due":
        return [question(c) for c in due(cards, today, options.topic)[: options.limit]]
    if options.command == "list":
        return [question(card) for card in by_topic(cards, options.topic)]
    if options.command == "show":
        return find(cards, options.id)
    if options.command == "stats":
        return stats(cards, today)
    if options.command == "add":
        try:
            items = json.load(stdin)
        except json.JSONDecodeError as error:
            raise CardError(f"stdin is not valid JSON: {error}")
        result = [question(card) for card in add(cards, items, today)]
    elif options.command == "grade":
        result = grade(cards, options.id, options.grade, today)
    else:
        result = find(cards, options.id)
        cards.remove(result)
    save(path, cards)
    return result


def main():
    options = parser().parse_args()
    try:
        result = run(options, store_path(), date.today(), sys.stdin)
    except (CardError, OSError) as error:
        sys.exit(f"error: {error}")
    print(json.dumps(result, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
