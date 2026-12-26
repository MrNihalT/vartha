import sys
from pathlib import Path
import unittest
import numpy as np

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'live-test'))
from specialists import boundary, english_end, english_supported, loanwords, route


def timed(text, offset=0):
    return [(word,i*.5+offset,i*.5+offset) for i,word in enumerate(text.split())]


class Specialists(unittest.TestCase):
    def test_directions(self):
        self.assertEqual(english_end(timed("we are ready നാളെ കാണാം"),True),3)
        self.assertEqual(english_end(timed("നാളെ കാണാം we are ready"),False),2)
        self.assertIsNone(english_end(timed("ഒരു meeting ഇന്ന് നടക്കും"),True))

    def test_pause(self):
        x = np.ones(80000,np.float32)
        self.assertIsNone(boundary(x,('yes',2,2),('നാളെ',3,3)))
        x[32000:40000]=0
        cut = boundary(x,('yes',2,2),('നാളെ',3,3))
        self.assertTrue(32000<cut<40000)

    def test_missing_verifier(self):
        joint = timed("are we ready")
        self.assertFalse(english_supported("are we ready","no",joint))
        self.assertTrue(english_supported("are we ready","are we ready",joint))

    def test_onset_preserves_next_word(self):
        words=timed("ഒരു call ചെയ്യാം",.24)
        indic=timed("ഒരു കോൾ ചെയ്യാം")
        self.assertEqual(loanwords(indic,words,timed("ഒരു call ചെയ്യാം",.36),0),"ഒരു call ചെയ്യാം")
        self.assertEqual(loanwords(indic,words,[],0),"ഒരു കോൾ ചെയ്യാം")

    def test_single_loan_preserves_previous(self):
        original="അത് നല്ലൊരു call ആയിരുന്നു"
        x="അത് call ആയിരുന്നു"
        self.assertEqual(route(None,None,timed(x),timed(x,.12),original),original)

    def test_multiple_loans_missing_neighbour(self):
        x="ഇന്ന് call ചെയ്യാം നാളെ meet ചെയ്യാം"
        old="ഇന്ന് കോൾ call നാളെ meet മാത്രം"
        self.assertEqual(route(None,None,timed(x),timed(x,.12),old),x)
        self.assertEqual(route(None,None,timed(x),[],old),old)
