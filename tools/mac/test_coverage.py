from pathlib import Path
import sys
import unittest
from unittest.mock import patch, Mock
import numpy as np

root = Path(__file__).resolve().parents[2]
sys.path.insert(0,str(root/'tools/live-test'))
sys.path.insert(0,str(root/'tools/malayalam'))
from coverage_ml import decode, ranges, split_switch, read
from mixed_eval import scores


class Coverage(unittest.TestCase):
    def test_no_gaps_or_duplicates(self):
        for length in (1600, 1601, 160000, 160001, 1000007):
            x = np.random.default_rng(123).normal(size=length).astype('float32')
            spans = list(ranges(x))
            self.assertEqual(spans[0][0], 0)
            self.assertEqual(spans[-1][1], length)
            self.assertTrue(all(a<b and b-a<=160000 for a,b in spans))
            self.assertEqual([a for a,_ in spans[1:]],[b for _,b in spans[:-1]])

    def test_pause(self):
        x = np.ones(160000,np.float32)
        x[80000:84000] = 0
        self.assertTrue(80000 <= next(ranges(x))[1] <= 84000)

    def test_quiet_input(self):
        with patch('coverage_ml.read',return_value=('നാളെ meeting','നാളെ')) as reader:
            row, = decode(None,np.full(16000,0.001,np.float32),None)
            self.assertGreater(reader.call_args.args[1].max(),0.003)
            self.assertEqual(row['alternate'],'നാളെ')
            self.assertFalse(row['missed'])

    def test_silence(self):
        row, = decode(None,np.zeros(16000,np.float32),None)
        self.assertEqual(row['text'],'')
        self.assertFalse(row['missed'])

    def test_empty_is_visible(self):
        with patch('coverage_ml.read',return_value=('','')):
            row, = decode(None,np.ones(16000,np.float32),None)
            self.assertTrue(row['missed'])

    def test_switch_cut_requires_pause(self):
        words = [[s,i,i] for i,s in enumerate('ഇത് ഒരു പരീക്ഷണം one two three'.split())]
        x = np.ones(96000,np.float32)
        self.assertIsNone(split_switch(words,x))
        x[35000:38000] = 0
        self.assertTrue(35000 <= split_switch(words,x) < 38000)

    def test_error_categories(self):
        self.assertEqual(scores('നാളെ a b c','നാളെ c')['deletions'],2)
        self.assertEqual(scores('a b','a b b')['insertions'],1)
        self.assertEqual(scores('a b','a c')['substitutions'],1)


class MixedReview(unittest.TestCase):
    def run_review(self, enabled, error=None):
        from worker import transcribe
        model = Mock()
        model.phrase.return_value = "ഇന്ന് meeting"
        with patch('worker.engine'), patch('bilingual.Bilingual',return_value=model), patch('worker.compare',return_value=('','നാളെ')), patch('bilingual.recognize',return_value='Tomorrow'), \
             patch('coverage_ml.decode',return_value=[dict(text='മറ്റൊരു'),dict(text='reading')],side_effect=error) as decoder:
            rows = list(transcribe(np.ones(16000,np.float32),'both',False,False,enabled))
            self.assertEqual(decoder.call_count,int(enabled))
            return rows[0]

    def test_preserve_primary(self):
        off = self.run_review(False)
        on = self.run_review(True)
        self.assertEqual(on.pop('alternate'),'മറ്റൊരു reading')
        self.assertEqual(off,on)
        self.assertEqual(off['text'],'ഇന്ന് meeting')

    def test_failed_alternative_preserves_primary(self):
        row = self.run_review(True, RuntimeError())
        self.assertTrue(row['reviewFailed'])
        self.assertEqual(row['text'],'ഇന്ന് meeting')
