from pathlib import Path
import sys
import unittest
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'live-test'))
from mixed_context import repair


def timed(text, pad=0):
    return [(w,i*.5+pad,i*.5+pad) for i,w in enumerate(text.split())]


class SwitchTests(unittest.TestCase):
    def test_shared_english_anchor(self):
        baseline = "We are all here for today"
        joint = "We are here ഇന്ന് വൈകുന്നേരം"
        self.assertEqual(repair(baseline,timed(joint),timed(joint,.12)),
                         "We are all here ഇന്ന് വൈകുന്നേരം")

    def test_reverse(self):
        joint = "ഇന്ന് നമുക്ക് meet in town"
        self.assertEqual(repair("in a meet in town",timed(joint),timed(joint,.12)),joint)

    def test_anchor_and_corroboration_required(self):
        baseline = "we plan to work next week"
        joint = "we plan to work അടുത്ത ആഴ്ച"
        for alt in ("we plan to work next week", "we plan to work അടുത്ത മാസം"):
            self.assertEqual(repair(baseline,timed(joint),timed(alt,.12)),baseline)
        self.assertEqual(repair(baseline,timed(joint),timed(joint,2)),baseline)

    def test_do_not_collapse_long_phrase(self):
        baseline = "one two three four five six seven eight"
        joint = "one two three ഇന്ന് വൈകിട്ട്"
        self.assertEqual(repair(baseline,timed(joint),timed(joint,.12)),baseline)

    def test_shifted_loanword(self):
        joint = "ഇന്ന് meeting കഴിഞ്ഞു പോയി"
        self.assertEqual(repair("ഇന്ന് മീറ്റിംഗ് meeting പോയി",timed(joint),timed(joint,.12)),joint)
