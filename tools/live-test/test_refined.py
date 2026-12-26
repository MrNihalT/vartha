import unittest
from unittest.mock import Mock, patch
from refined import merge, refined


def timed(text, delay=0):
    return [[word, delay+i*.4, delay+i*.4+.15] for i, word in enumerate(text.split())]


class Switches(unittest.TestCase):
    def check(self, ml, joint, expected, evidence=("meeting",)):
        self.assertEqual(merge(timed(ml), timed(joint, .3), set(evidence)), expected)

    def test_neighbour_is_protected(self):
        self.check("ഇന്ന് മീറ്റിംഗ് ഉണ്ട്", "ഇന്ന് meeting ഉണ്ട്", "ഇന്ന് meeting ഉണ്ട്")

    def test_inflection(self):
        self.check("ഇന്ന് മീറ്റിംഗിൽ വരണം", "ഇന്ന് meeting വരണം", "ഇന്ന് മീറ്റിംഗിൽ വരണം")
        self.check("ഇന്ന് മീറ്റിംഗിൽ വരണം", "ഇന്ന് meeting-ൽ വരണം", "ഇന്ന് meeting-ൽ വരണം")

    def test_chillu_needs_evidence(self):
        self.check("നാളെ അവന് വരാം", "നാളെ അവന് വരാം", "നാളെ അവന് വരാം")
        self.check("അവന് വന്നു", "അവൻ വന്നു", "അവൻ വന്നു")

    def test_false_switch(self):
        self.check("അവൻ ഇവിടെ വന്നു", "അവൻ an വന്നു", "അവൻ ഇവിടെ വന്നു")

    def test_supported_insertion(self):
        self.check("ഇന്ന് മീറ്റിംഗ് ഉണ്ട്", "ഇന്ന് meeting ഉണ്ട്", "ഇന്ന് meeting ഉണ്ട്", ())

    @patch("refined.recognize", side_effect=["Can we meet tomorrow?", "can we meet tomorrow"])
    def test_short_english_with_wrong_script(self, recognize):
        model = Mock()
        model.joint.words.return_value = timed("ഒരു തെറ്റായ വായന")
        self.assertEqual(refined(model, [], split=False), "Can we meet tomorrow?")

    @patch("refined.recognize", return_value="notebook")
    def test_two_words_heard_as_one(self, recognize):
        model = Mock()
        model.joint.words.return_value = timed("note book ഇവിടെ ഉണ്ട്")
        self.assertEqual(refined(model, [], split=False), "note book ഇവിടെ ഉണ്ട്")

    def test_ambiguous_insertion(self):
        self.assertEqual(merge(timed("ഇന്ന് ഉണ്ട്"), timed("ഇന്ന് meeting ഉണ്ട്", .25),
                               {"meeting"}), "ഇന്ന് ഉണ്ട്")


if __name__ == "__main__":
    unittest.main()
