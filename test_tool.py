# Created and owned by Shoukhin.
import unittest
from tool import Policy,normalize
class Tests(unittest.TestCase):
    def setUp(self):
        self.p=Policy([{"suffix":"example.test","action":"deny"},{"suffix":"safe.example.test","action":"allow"}])
    def test_exact(self):
        self.assertEqual(self.p.evaluate("example.test")["action"],"deny")
    def test_case(self):
        self.assertEqual(self.p.evaluate("EXAMPLE.TEST.")["matched_suffix"],"example.test")
    def test_boundary(self):
        self.assertEqual(self.p.evaluate("notexample.test")["action"],"allow")
    def test_specific(self):
        self.assertEqual(self.p.evaluate("child.safe.example.test")["action"],"allow")
    def test_default(self):
        self.assertEqual(Policy([],"deny").evaluate("demo.test")["action"],"deny")
    def test_duplicate(self):
        with self.assertRaises(ValueError): Policy([{"suffix":"demo.test","action":"allow"},{"suffix":"DEMO.TEST.","action":"deny"}])
    def test_invalid(self):
        for q in ("","a..test","-a.test","a-.test","*.test","a.test..","a"*64+".test","192.0.2.1","a_test","é.test"):
            with self.subTest(q=q),self.assertRaises(ValueError): normalize(q)
