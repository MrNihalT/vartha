import unittest
from consensus import choose, distance, compare
import numpy as np
from unittest.mock import Mock


class Consensus(unittest.TestCase):
    def test_ties_keep_first(self):
        self.assertEqual(choose(["വീട്", "വീടും", "വീട്ടിൽ"]), "വീട്")

    def test_majority(self):
        self.assertEqual(choose(["അവന്", "അവൻ", "അവൻ"]), "അവൻ")

    def test_no_deletion(self):
        self.assertEqual(choose(["ഒരു വാക്ക്", "", ""]), "ഒരു വാക്ക്")

    def test_distance(self):
        self.assertEqual(distance("ഒരു നല്ല ദിവസം".split(), "ഒരു ദിവസം".split()), 1)

    def test_agreement_stops_early(self):
        model = Mock()
        model.create_stream.return_value.result.text = "വീട്"
        self.assertEqual(compare(model, np.zeros(16000), None), ("വീട്", "വീട്"))
        self.assertEqual(model.decode_stream.call_count, 2)


if __name__ == '__main__':
    unittest.main()
