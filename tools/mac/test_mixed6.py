import unittest
from unittest.mock import Mock, patch
import numpy as np
from recover import prepare, protect_script
from seams import bridge, reconcile
from speakers import label, spans
from worker import sections, transcribe


class Joins(unittest.TestCase):
    def setUp(self):
        self.words = [('ഒരു',3,3.5),('callൽ',4.6,5.1),('വരാം',5.2,6)]
        self.args = ('ഇന്ന് ഒരു call','ിൽ വരാം നാളെ')

    def test_latin_vowel(self):
        self.assertEqual(bridge(*self.args,self.words,5),'call-ഇൽ')

    def test_malayalam(self):
        self.words[1] = ('വീട്ടിൽ',4,5)
        self.assertEqual(bridge('ഒരു വീട്ട','ിൽ വരാം',self.words,5),'വീട്ടിൽ')

    def test_ambiguous(self):
        for words in (self.words*2,self.words[1:],self.words[:-1],[]):
            self.assertIsNone(bridge(*self.args,words,5))
        for other in ('on','call2','talkൽ','call'):
            self.words[1] = (other,4,5)
            self.assertIsNone(bridge(*self.args,self.words,5))

    def test_misaligned(self):
        self.assertIsNone(bridge(*self.args,self.words,6))
        self.assertIsNone(bridge('ഒരു call','വരാം നാളെ',self.words,5))

    def test_pair_is_reversible(self):
        left=dict(text=self.args[0],start=0,end=10)
        right=dict(text=self.args[1],start=10,end=20)
        model=Mock()
        model.joint.words.return_value=self.words
        reconcile(left,right,np.zeros(320000),model)
        self.assertEqual(len(model.joint.words.call_args.args[0]),160000)
        self.assertEqual((left['beforeJoin'],right['beforeJoin']),self.args)
        self.assertEqual(left['text']+' '+right['text'],'ഇന്ന് ഒരു call-ഇൽ വരാം നാളെ')
        self.assertTrue(left['joinsNext'] and left['checkAudio'] and right['checkAudio'])

    def test_different_speakers(self):
        left=dict(text=self.args[0],speaker=1)
        right=dict(text=self.args[1],speaker=2)
        reconcile(left,right,None,None)
        self.assertEqual((left['text'],right['text']),self.args)
        self.assertTrue(right['checkAudio'])


class SpeakerTests(unittest.TestCase):
    def test_turn_ownership(self):
        audio = np.zeros(16_000*130,dtype=np.float32)
        turns = [(0,2*16000,1),(3*16000,5*16000,2),(5*16000,8*16000,1)]
        ranges = list(spans(audio,turns,sections))
        self.assertEqual(ranges[0],(0,40000))
        self.assertEqual(ranges[-1][1],len(audio))
        self.assertTrue(all(0<j-i<=256000 for i,j in ranges))
        self.assertEqual([a for a,b in ranges][1:],[b for a,b in ranges][:-1])
        row={}
        label(row,turns,*ranges[1])
        self.assertEqual(row['speaker'],2)

    def test_long_pause_can_be_relabelled(self):
        audio=np.zeros(80000,np.float32)
        turns=[(0,32000,1),(48000,80000,1)]
        self.assertEqual(list(spans(audio,turns,sections)),[(0,40000),(40000,80000)])

    def test_keep_context_within_a_known_turn(self):
        audio=np.zeros(128000,np.float32)
        turns=[(0,32000,1),(48000,80000,1),(96000,128000,2)]
        self.assertEqual(list(spans(audio,turns,sections)),[(0,88000),(88000,128000)])

    def test_count_forwarding(self):
        audio=np.zeros(80000,np.float32)
        turns=[(0,32000,1),(48000,80000,2)]
        with patch('worker.engine'),patch('speakers.detect',return_value=turns) as detect:
            rows=list(transcribe(audio,'ml',False,False,labels=True,speaker_count=2))
            self.assertEqual(detect.call_args.args[1],2)
            self.assertEqual([r['speaker'] for r in rows],[1,2])

    def test_overlap_unknown(self):
        for turns in [[],[(0,3000,1)],[(0,32000,1),(20000,35000,2)]]:
            row={}
            label(row,turns,0,32000)
            self.assertNotIn('speaker',row)
            self.assertEqual(bool(row.get('overlap')),len(turns)>1)

    def test_missing_model_and_opt_in(self):
        with patch('worker.engine'),patch('speakers.detect',side_effect=OSError()) as detect:
            row,=transcribe(np.zeros(16000),'ml',False,False)
            detect.assert_not_called()
            row,=transcribe(np.zeros(16000),'ml',False,False,labels=True)
            self.assertTrue(row['speakerFailed'])


class Signals(unittest.TestCase):
    def test_click_and_offset(self):
        x=np.zeros(16000,np.float32)+.008
        x[1000:4000]+=.001
        x[8000]=1
        y=prepare(x)
        self.assertGreater(y[2000],.03)
        self.assertLess(max(y),1)
        self.assertEqual(x[8000],1)

    def test_moderate_peak_is_not_a_click(self):
        x=np.zeros(16000,np.float32)
        x[1000:4000]=.001
        x[8000]=.005
        self.assertIs(prepare(x),x)

    def test_normal_and_steady_are_unchanged(self):
        for x in [np.ones(16000),np.random.default_rng(9).normal(0,.0001,16000)]:
            self.assertIs(prepare(x),x)

    def test_two_witnesses(self):
        en='we talked about this'
        ml='ഇന്ന് ഒരു നല്ല ദിവസം'
        self.assertEqual(protect_script(en,ml,ml),ml)
        for original,joint,other in [(en,ml+' tomorrow',ml), (en,ml,''), (en+' 2',ml,ml),
                                     ('ഇന്ന് phone',ml,ml),(en,ml,'നാളെ മഴ ഉണ്ടാകും')]:
            self.assertEqual(protect_script(original,joint,other),original)
