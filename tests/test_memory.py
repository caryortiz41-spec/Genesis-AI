import sqlite3
import tempfile
import unittest
from pathlib import Path
from src.memory import retrieve

class MemoryTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.path = Path(self.tmp.name) / 'fixture.db'
        with sqlite3.connect(self.path) as db:
            db.execute('CREATE TABLE facts(id TEXT, topic TEXT, content TEXT, source TEXT)')
            db.execute('INSERT INTO facts VALUES (?,?,?,?)', ('career','resume local LLM','Example person tests local models','Synthetic fixture'))
    def tearDown(self):
        self.tmp.cleanup()
    def test_relevant(self):
        self.assertEqual(retrieve(self.path,'Should I add my local LLM setup to my resume?')[0]['id'],'career')
    def test_unrelated(self):
        self.assertEqual(retrieve(self.path,'weather forecast'),[])
    def test_deleted(self):
        with sqlite3.connect(self.path) as db:
            db.execute('DELETE FROM facts')
        self.assertEqual(retrieve(self.path,'resume'),[])
    def test_missing(self):
        with self.assertRaises(sqlite3.OperationalError):
            retrieve(self.path.parent/'missing.db','resume')
        self.assertFalse((self.path.parent/'missing.db').exists())
