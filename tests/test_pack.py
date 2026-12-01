import unittest,sys,pathlib,struct
sys.path.insert(0,str(pathlib.Path(__file__).resolve().parents[1]/'tools'))
from pack import xex
class Pack(unittest.TestCase):
 def test_valid(self): self.assertEqual(xex([(0x2000,b'\x60')],0x2000),bytes.fromhex('ffff0020002060e002e1020020'))
 def test_overlap(self):
  with self.assertRaises(ValueError): xex([(0x2000,b'12'),(0x2001,b'3')],0x2000)
 def test_entry(self):
  with self.assertRaises(ValueError): xex([(0x2000,b'1')],0x3000)
 def test_bounds(self):
  with self.assertRaises(ValueError): xex([(65535,b'12')],65535)
 def test_runad(self):
  with self.assertRaises(ValueError): xex([(0x2e0,b'12')],0x2e0)
if __name__=='__main__':unittest.main()
