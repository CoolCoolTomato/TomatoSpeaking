"""Convert the numbered IELTS Markdown question-bank format to importable JSON."""
import argparse
from collections import Counter
import json
from pathlib import Path
import re


def convert(text):
    questions = []
    part = None
    family = None
    topic = None
    card = None
    group = ""
    for number, raw in enumerate(text.splitlines(), 1):
        line = raw.strip().replace("**", "")
        if not line:
            continue
        if line.startswith("# "):
            if "Part 1" in line:
                family = "P1"
            elif "Part 2" in line and "Part 3" in line:
                family = "P23"
            else:
                raise ValueError(f"Line {number}: unknown section: {line}")
            topic, part, card = None, None, None
        elif line.startswith("## "):
            topic = re.sub(r"^##\s+\d+\.\s*", "", line)
            if not family or topic.startswith("##"):
                raise ValueError(f"Line {number}: topic outside a section")
            part = "P1" if family == "P1" else None
            group = "" if family == "P1" else "p23-" + re.sub(r"[^a-z0-9]+", "-", topic.split("（")[0].lower()).strip("-")
            card = None
        elif line in ("Part 2", "Part 3") and family == "P23" and topic:
            part = "P2" if line == "Part 2" else "P3"
            if part == "P3" and card is None:
                raise ValueError(f"Line {number}: P3 has no linked P2 card")
        elif line == "You should say:" and part == "P2" and card:
            continue
        elif line.startswith("- ") and part == "P2" and card:
            card["cuePoints"].append(line[2:])
        elif part in ("P1", "P3") and topic and re.match(r"^\d+\.\s+", line):
            questions.append(dict(topic=topic, part=part, prompt=re.sub(r"^\d+\.\s+", "", line), cuePoints=[], group=group))
        elif part == "P2" and topic and line.startswith("Describe ") and card is None:
            card = dict(topic=topic, part=part, prompt=line, cuePoints=[], group=group)
            questions.append(card)
        else:
            raise ValueError(f"Line {number}: unrecognized content: {line}")

    unique = {}
    duplicates = 0
    for q in questions:
        key = (q["topic"], q["part"], q["prompt"], q["group"])
        if key in unique:
            if unique[key] != q:
                raise ValueError(f"Conflicting cue points for {q['topic']}")
            duplicates += 1
        else:
            unique[key] = q
        if not (0 < len(q["topic"]) <= 120 and 0 < len(q["prompt"]) <= 5000 and len(q["group"]) <= 120):
            raise ValueError(f"Field length exceeds import limits: {q['topic']}")
        if len(q["cuePoints"]) > 12 or any(len(c) > 1000 for c in q["cuePoints"]):
            raise ValueError(f"Cue points exceed import limits: {q['topic']}")
        if q["part"] == "P2" and not q["cuePoints"]:
            raise ValueError(f"Missing cue points: {q['topic']}")
    return list(unique.values()), duplicates


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path)
    parser.add_argument("destination", type=Path)
    args = parser.parse_args()
    questions, duplicates = convert(args.source.read_text(encoding="utf-8-sig"))
    args.destination.parent.mkdir(parents=True, exist_ok=True)
    args.destination.write_text(json.dumps(questions, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(dict(total=len(questions), parts=dict(Counter(q["part"] for q in questions)), duplicate_entries_removed=duplicates), ensure_ascii=False))
