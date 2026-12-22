"""An event's title or description never shares its text key with one of its options.

The report card's fourth option was once .d, the key of its description, and the card showed the option's text.
"""
from pathlib import Path
import re
import unittest

ROOT = Path(__file__).resolve().parents[2]
START = re.compile(r"(?m)^(?:country|news|state)_event\s*=\s*\{")
OPTION = re.compile(r"(?m)^\s*name\s*=\s*\"?([\w.\-]+)")
HEADER = re.compile(r"\b(?:title|desc|text)\s*=\s*\"?([\w.\-]+)")


def event_blocks(text):
    text = re.sub(r"#.*", "", text)
    for start in START.finditer(text):
        depth = 0
        for end in range(start.end() - 1, len(text)):
            depth += (text[end] == "{") - (text[end] == "}")
            if depth == 0:
                yield text[start.start():end + 1]
                break


def shared_keys(text):
    return [key for block in event_blocks(text) for key in set(OPTION.findall(block)) & set(HEADER.findall(block))]


class EventKeys(unittest.TestCase):
    def test_finds_a_shared_key(self):
        event = "country_event = {\n\tid = a.1\n\tdesc = a.1.d\n\toption = {\n\t\tname = a.1.d\n\t}\n}\n"
        self.assertEqual(shared_keys(event), ["a.1.d"])
        self.assertEqual(shared_keys(event.replace("desc = a.1.d", "desc = a.1.desc")), [])

    def test_no_event_shares_keys(self):
        found = {}
        for path in sorted((ROOT / "events").glob("*.txt")):
            keys = shared_keys(path.read_text(encoding="utf-8-sig", errors="replace"))
            if keys:
                found[path.name] = keys
        self.assertEqual(found, {})


if __name__ == "__main__":
    unittest.main()
