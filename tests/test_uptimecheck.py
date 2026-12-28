import unittest,sys,os
sys.path.insert(0,os.path.dirname(os.path.dirname(__file__)))
from uptimecheck import classify
class T(unittest.TestCase):
 def test_states(self):
  self.assertEqual(classify(200,100),'UP');self.assertEqual(classify(500,100),'SERVER ERROR');self.assertEqual(classify(None,0),'DOWN')
if __name__=='__main__':unittest.main()
