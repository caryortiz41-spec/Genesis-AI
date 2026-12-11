import sqlite3
import tempfile
import unittest
from pathlib import Path
from src.context import inject

class ContextTests(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.path=Path(self.tmp.name)/'test.db'
        with sqlite3.connect(self.path) as db:
            db.execute('CREATE TABLE facts(id TEXT,topic TEXT,content TEXT,source TEXT)')
            db.execute('INSERT INTO facts VALUES (?,?,?,?)',('a','resume','Synthetic career fact','test'))
    def payload(self,model='genesis-gabe:latest',query='resume'):
        return {'model':model,'messages':[{'role':'system','content':'Original instructions'},{'role':'user','content':query}]}
    def test_inject(self):
        p=self.payload(); self.assertTrue(inject(p,self.path)); self.assertIn('Synthetic career fact',p['messages'][0]['content']); self.assertIn('Original instructions',p['messages'][0]['content']); self.assertEqual(p['messages'][-1]['content'],'resume')
    def test_other_model(self):
        p=self.payload('other'); self.assertFalse(inject(p,self.path)); self.assertEqual(p['messages'][0]['content'],'Original instructions')
    def test_no_match(self):
        self.assertFalse(inject(self.payload(query='weather'),self.path))
    def test_all_genesis_models(self):
        from src.context import MODELS
        for model in MODELS:
            self.assertTrue(inject(self.payload(model+':test'),self.path))
