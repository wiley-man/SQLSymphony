import os
import sys
sys.path.append(os.path.abspath(os.curdir))

import unittest
from sqllib.symphony.extras import DynamicQuery

class TestDynamicQuery(unittest.TestCase):
    
    def setUp(self):
        query = "SELECT * FROM {{table}} LIMIT {{limit}}"
        data = {"table":"employees","limit":"100"}
        self.query = DynamicQuery(query, data)
        self.tokenizer = DynamicQuery.detokenizer
        self.rendered_query = "SELECT * FROM employees LIMIT 100"
        
    def test_isa_dynamicquery(self):
        self.assertIsInstance(self.query,DynamicQuery)
        
    def test_returns_nonempty_str(self):
        self.assertIsInstance(self.query.render(),str,"rendered query is not of type str")
        self.assertTrue(len(self.query.render()) > 0,"rendered query is of zero length")
        
    def test_renders_query(self):
        self.assertNotRegex(self.query.render(),f"{self.tokenizer[0]}.*?{self.tokenizer[1]}", "Found tokens in in rendered query")
        self.assertEqual(self.query.render(),self.rendered_query,"Expected query does not match")
        
    def test_prints_rendered_query(self):
        self.assertEqual(str(self.query),self.rendered_query,"Dunder str does not match rendered query")
        
if __name__ == "__main__":
    unittest.main(verbosity=1)
    