import unittest
from scripts.market_residue_audit_v2 import py_refs
class MarketResidueV2Tests(unittest.TestCase):
 def test_import_and_subprocess_are_visible(self):
  refs,err=py_refs('import subprocess\nfrom x import y\nsubprocess.run(["python", "x.py"])\n')
  self.assertIsNone(err);self.assertTrue(any(x['kind']=='import' for x in refs));self.assertTrue(any(x['kind']=='call' for x in refs))
 def test_parse_error_is_not_suppressed(self):
  refs,err=py_refs('def bad(:\n');self.assertIsNone(refs);self.assertIn('SyntaxError',err)
if __name__=='__main__':unittest.main()
