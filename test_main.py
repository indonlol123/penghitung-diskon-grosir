import unittest
from main import diskon_grosir
class T(unittest.TestCase):
    def test_grosir(self): self.assertEqual(diskon_grosir(50,10000),(10,50000,450000))
if __name__=="__main__": unittest.main()
