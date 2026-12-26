import unittest
import numpy as np
from recover import prepare, restore


class Recovery(unittest.TestCase):
    def test_gap_at_switch(self):
        self.assertEqual(restore('നാളെ meet here', 'നാളെ രാവിലെ meet here',
                                 'നാളെ രാവിലെ കാണാം', 'meet here'), 'നാളെ രാവിലെ meet here')

    def test_start_end(self):
        self.assertEqual(restore('are ready ഇന്ന്','we are ready ഇന്ന്','ഇന്ന്','We are ready.'),'we are ready ഇന്ന്')
        self.assertEqual(restore('see you നാളെ','see you നാളെ രാവിലെ','നാളെ രാവിലെ','see you'),'see you നാളെ രാവിലെ')

    def test_no_guess(self):
        original = 'നാളെ meet here'
        for joint in ('നാളെ രാവിലെ meet here','നാളെ 12 meet here','നാളെ meet meet here'):
            self.assertEqual(restore(original,joint,'ഇന്ന് നാളെ 12','meet here'),original)

    def test_no_replacement(self):
        self.assertEqual(restore('we go home','we stay home','','we stay home'),'we go home')

    def test_ambiguous(self):
        self.assertEqual(restore('we go we go','we go now we go','','go now we'),'we go we go')

    def test_quiet(self):
        x = np.zeros(16000,np.float32)
        x[4000:8000]=.001
        self.assertGreater(max(prepare(x)),.003)
        for data in [x*10,np.zeros_like(x),np.full_like(x,.001),np.tile([.001,-.001],8000)]:
            np.testing.assert_array_equal(prepare(data),data)


class SelectRecovery(unittest.TestCase):
    def test_three_readings(self):
        from recover import select, uncertain
        text='നാളെ meet here'
        joint='നാളെ രാവിലെ meet here'
        ml='നാളെ രാവിലെ'
        self.assertTrue(uncertain(text,ml,'meet here',joint))
        self.assertEqual(select(text,joint,ml,'meet here',joint),joint)
        self.assertEqual(select(text,joint,ml,'meet here',text),text)

    def test_protect_spoken_switch(self):
        from recover import select
        text='we can meet നാളെ രാവിലെ'
        self.assertEqual(select(text,text,'നാളെ രാവിലെ','we can meet tomorrow morning',
                                'we can meet tomorrow morning'),text)

    def test_restore_english(self):
        from recover import select
        text='we can മീറ്റ് ഹിയർ tomorrow'
        en='we can meet here tomorrow'
        self.assertEqual(select(text,en,'',en,en),en)
        self.assertEqual(select(text,en,'',en,'we can go'),text)
