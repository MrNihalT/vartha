import unittest
from context_review import suggest


class ContextReview(unittest.TestCase):
    def test_alternative_without_rewrite(self):
        r = suggest("ഇന്ന് meeting ഉണ്ട്", "ഇന്ന് മീറ്റിംഗ് ഉണ്ട്",
                    "ഇന്ന് മീറ്റിംഗ് ഉണ്ട്", "meeting")
        self.assertEqual(r["text"], "ഇന്ന് meeting ഉണ്ട്")
        self.assertEqual(r["alternative"], "ഇന്ന് മീറ്റിംഗ് ഉണ്ട്")

    def test_joined_word(self):
        r = suggest("we take note book", "we take notebook", "", "we take notebook")
        self.assertEqual(r["text"], "we take notebook")
        self.assertFalse(r["alternative"])

    def test_disagreement(self):
        r = suggest("നാളെ വരാം", "ഇന്ന് വരാം", "അവൻ വരാം", "")
        self.assertEqual(r["text"], "നാളെ വരാം")

    def test_same(self):
        r = suggest("Hello.", "Hello", "", "hello")
        self.assertEqual(r, {"text":"Hello.", "alternative":""})


if __name__ == "__main__":
    unittest.main()
