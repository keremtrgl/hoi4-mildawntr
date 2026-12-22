"""A focus or option that says "party X gains N%" must add N% to party X, not to a neighbouring slot."""
import collections
import glob
import os
from pathlib import Path
import re
import sys
import unittest

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / 'tools'))
from focus_layout import Block, parse, read  # noqa: E402

# Millennium Dawn's party_pop_array order
PARTIES = ('Western_Autocracy conservatism liberalism socialism Communist-State anarchist_communism Conservative Autocracy '
           'Mod_Vilayat_e_Faqih Vilayat_e_Faqih Kingdom Caliphate Neutral_Muslim_Brotherhood Neutral_Autocracy '
           'Neutral_conservatism oligarchism Neutral_Libertarian Neutral_green neutral_Social Neutral_Communism '
           'Nat_Populism Nat_Fascism Nat_Autocracy Monarchist').lower().split()


def tooltips():
    """key -> (party index, percent) for texts of the form [Party_L] Gains/Loses N%; other names are left out"""
    found = {}
    for path in (ROOT / 'localisation/english').rglob('*.yml'):
        for line in path.read_text(encoding='utf-8-sig').splitlines():
            m = re.match(r'\s*([\w.-]+):\d*\s+"(.*)"', line)
            names = re.findall(r'\[(?:TUR\.)?([\w-]+?)_L\]', m[2]) if m else []
            amount = re.search(r'(Gains|Loses) §[GR]([\d.]+)%', m[2]) if m else None
            if amount and len(names) == 1 and names[0].lower() in PARTIES:
                found[m[1]] = (PARTIES.index(names[0].lower()), float(amount[2]) * (1 if amount[1] == 'Gains' else -1))
    return found


def collect(block, texts, said, done):
    for key, value, _ in block:
        if key in ('add_to_variable', 'subtract_from_variable') and isinstance(value, Block):
            for name, amount, _ in value:
                m = re.fullmatch(r'party_pop_array\^(\d+)', str(name))
                if m and re.fullmatch(r'-?[\d.]+', str(amount)):
                    done.append((int(m[1]), round(float(amount) * (100 if key[0] == 'a' else -100), 2)))
        elif key == 'custom_effect_tooltip' and value in texts:
            said.append(texts[value])
        elif key == 'hidden_effect' and isinstance(value, Block):
            collect(value, texts, said, done)


def mismatches(root=ROOT):
    texts, rows = tooltips(), []

    def visit(block, name, line):
        said, done = [], []
        collect(block, texts, said, done)
        if said and done and collections.Counter(said) != collections.Counter(done):
            rows.append(f'{name}:{line}: text says {sorted(said)}, effect does {sorted(done)}')
        for key, value, at in block:
            if isinstance(value, Block) and key != 'hidden_effect':
                visit(value, name, at)
    for path in glob.glob(str(root / 'common/**/*.txt'), recursive=True) + glob.glob(str(root / 'events/*.txt')):
        visit(parse(read(path)), os.path.relpath(path, root), 0)
    return rows


class PartyTooltipTests(unittest.TestCase):
    def test_text_and_effect_agree(self):
        self.assertEqual(mismatches(), [])


if __name__ == '__main__':
    unittest.main()
