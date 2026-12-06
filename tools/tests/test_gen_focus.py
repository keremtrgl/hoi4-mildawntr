"""The focus generator writes the same blocks every time, keeps file encodings and refuses bad specs."""
from pathlib import Path
import sys
import tempfile
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import gen_focus

TREE = 'focus_tree = {\r\n\tid = MD_TEST\r\n\tfocus = {\r\n\t\tid = TEST_root\r\n\t\tx = 0\r\n\t\ty = 0\r\n\t}\r\n}\r\n'
LOC = '﻿l_english:\r\n TEST_root:0 "Root"\r\n'
SPEC = '''
tree_file = "common/national_focus/MD_TEST.txt"
marker = "test batch"

[[focus]]
id = "TEST_child"
x = 2
y = 1
cost = "small"
prerequisites = [["TEST_root"]]
icon = "GFX_focus_test"
filters = ["FOCUS_FILTER_TEST"]
reward = """
add_political_power = 50
if = { limit = { has_war = no }
add_stability = 0.02
}
"""
ai = 10
name_en = "The Child"
desc_en = "A child focus."
name_tr = "Çocuk"
desc_tr = "Bir çocuk odağı."
'''
SPRITES = {'GFX_focus_test', 'GFX_FOCUS_FILTER_TEST'}


class GenFocusTests(unittest.TestCase):
    def setUp(self):
        self.dir = tempfile.TemporaryDirectory()
        root = Path(self.dir.name)
        (root / 'common/national_focus').mkdir(parents=True)
        (root / 'common/national_focus/MD_TEST.txt').write_bytes(TREE.encode('utf-8'))
        for path in (gen_focus.LOC_EN, gen_focus.LOC_TR):
            (root / path).parent.mkdir(parents=True, exist_ok=True)
            (root / path).write_bytes(LOC.encode('utf-8'))
        self.root = root

    def tearDown(self):
        self.dir.cleanup()

    def spec(self, text=SPEC):
        path = self.root / 'spec.toml'
        path.write_text(text, encoding='utf-8')
        return str(path)

    def run_gen(self, text=SPEC):
        return gen_focus.generate(self.spec(text), root=str(self.root), sprites=SPRITES)

    def test_writes_focus_and_both_texts_keeping_encodings(self):
        self.run_gen()
        tree = (self.root / 'common/national_focus/MD_TEST.txt').read_bytes()
        self.assertIn(b'id = TEST_child', tree)
        self.assertIn(b'prerequisite = { focus = TEST_root }', tree)
        self.assertIn(b'cost = 5.00', tree)
        self.assertNotIn(b'\n\n', tree.replace(b'\r\n', b'\n').replace(b'\r', b''))  # no stray blank lines
        self.assertEqual(tree.count(b'\n'), tree.count(b'\r\n'))  # CRLF kept
        self.assertTrue(tree.rstrip().endswith(b'}'))
        for path in (gen_focus.LOC_EN, gen_focus.LOC_TR):
            data = (self.root / path).read_bytes()
            self.assertTrue(data.startswith(b'\xef\xbb\xbf'))
            self.assertIn(b' TEST_child_desc:0 "', data)
        self.assertIn('Çocuk', (self.root / gen_focus.LOC_TR).read_text(encoding='utf-8-sig'))

    def test_rerun_replaces_instead_of_duplicating(self):
        self.run_gen()
        first = (self.root / 'common/national_focus/MD_TEST.txt').read_bytes()
        self.run_gen()
        second = (self.root / 'common/national_focus/MD_TEST.txt').read_bytes()
        self.assertEqual(first, second)
        self.assertEqual(second.count(b'id = TEST_child'), 1)

    def test_nested_reward_is_indented(self):
        self.run_gen()
        tree = (self.root / 'common/national_focus/MD_TEST.txt').read_bytes().decode('utf-8')
        self.assertIn('\t\t\tif = { limit = { has_war = no }\r\n\t\t\t\tadd_stability = 0.02\r\n\t\t\t}', tree)

    def test_refuses_unknown_prerequisite(self):
        with self.assertRaisesRegex(gen_focus.SpecError, 'unknown focus TEST_missing'):
            self.run_gen(SPEC.replace('[["TEST_root"]]', '[["TEST_missing"]]'))

    def test_refuses_turkish_letters_in_english(self):
        with self.assertRaisesRegex(gen_focus.SpecError, 'name_en uses'):
            self.run_gen(SPEC.replace('name_en = "The Child"', 'name_en = "Ataşehir"'))

    def test_refuses_missing_sprite_and_duplicate_id(self):
        with self.assertRaisesRegex(gen_focus.SpecError, 'no sprite GFX_focus_other'):
            self.run_gen(SPEC.replace('GFX_focus_test', 'GFX_focus_other'))
        with self.assertRaisesRegex(gen_focus.SpecError, 'already used'):
            self.run_gen(SPEC.replace('id = "TEST_child"', 'id = "TEST_root"').replace('[["TEST_root"]]', '[]'))


if __name__ == '__main__':
    unittest.main()
