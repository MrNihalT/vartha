import unittest
from review import reconcile


class Review(unittest.TestCase):
    def test_ending(self):
        self.assertEqual(reconcile("അവന് വന്നു", "അവൻ വന്നു", "അവൻ വന്നു", ""), "അവൻ വന്നു")

    def test_chillu_requires_stem(self):
        self.assertEqual(reconcile("വീട്ടില്", "വീട്ടിൽ", "വീട്ടില്", ""), "വീട്ടിൽ")
        self.assertEqual(reconcile("വീട്ടില്", "നാട്ടിൽ", "വീട്ടില്", ""), "വീട്ടില്")

    def test_script_guard(self):
        self.assertEqual(reconcile("we met", "ഞാൻ വന്നു", "ഞാൻ വന്നു", ""), "we met")

    def test_mixed_suffix_and_digits(self):
        draft = "meeting-ൽ 12"
        self.assertEqual(reconcile(draft, "മീറ്റിംഗ് 10", "മീറ്റിംഗ് 10", ""), draft)

    def test_disagreement(self):
        self.assertEqual(reconcile("ഞാൻ വരാം", "ഞാൻ വന്നു", "ഞാൻ പോകാം", ""), "ഞാൻ വരാം")

    def test_confirmed_loan(self):
        self.assertEqual(reconcile("ഇന്ന് meeting ഉണ്ട്", "ഇന്ന് മീറ്റിംഗ് ഉണ്ട്",
                                   "ഇന്ന് മീറ്റിംഗ് ഉണ്ട്", "meeting"), "ഇന്ന് meeting ഉണ്ട്")

    def test_no_insertions(self):
        self.assertEqual(reconcile("we met", "we met today", "", "we met today"), "we met")

    def test_english(self):
        self.assertEqual(reconcile("We read books.", "we need books", "", "we need books"),
                         "We need books.")


if __name__ == "__main__":
    unittest.main()
