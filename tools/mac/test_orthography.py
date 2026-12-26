import unittest
from orthography import correct, learn


class Spelling(unittest.TestCase):
    def test_context(self):
        model=learn(["ഞാൻ വീട്ടിൽ", "അവൾ വീട്ടിൽ"])
        self.assertEqual(correct("വീട്ടില്",model),"വീട്ടിൽ")

    def test_words(self):
        model=learn(["ഇന്ന് നാളെ " + str(i) for i in range(5)])
        self.assertEqual(correct("ഇന്ന്നാളെ",model),"ഇന്ന് നാളെ")

    def test_preserve_switch(self):
        model=learn(["അവൻ വീട്ടിൽ", "ഞാൻ വീട്ടിൽ"])
        text="2 English names meeting-ൽ 2026"
        self.assertEqual(correct(text,model),text)

    def test_unsupported_ending(self):
        self.assertEqual(correct("അവന്",learn([])),"അവന്")


if __name__=="__main__":
    unittest.main()
