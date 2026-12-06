import unittest, core
class T(unittest.TestCase):
    def test_ok(self):
        self.assertTrue(core.check_velocity([(990, 6000), (995, 5000)], 1000)['block'])
if __name__=='__main__': unittest.main()
