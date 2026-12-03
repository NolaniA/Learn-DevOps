import unittest, tempfile
from pathlib import Path
import app
class CourseTests(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory(); self.old=app.DB; app.DB=Path(self.tmp.name)/'p.sqlite3'; self.c=app.connect()
    def tearDown(self): self.c.close(); app.DB=self.old; self.tmp.cleanup()
    def payload(self,n=0,correct=True):
        s=app.LESSONS['01']['steps'][n]; return dict(lesson='01',step=n,choice=s['answer'] if correct else (s['answer']+1)%len(s['options']),evidence='sample output',confirmed=True)
    def test_content(self):
        self.assertEqual(len(app.LESSONS),32)
        for l in app.LESSONS.values():
            for s in l['steps']: self.assertIn(s['answer'],range(len(s['options'])))
        self.assertNotIn('answer',app.public_course()['lessons'][0]['steps'][0])
    def test_lock(self):
        with self.assertRaises(ValueError):
            with self.c: app.submit(self.c,self.payload(1))
    def test_retry_and_persistence(self):
        self.assertFalse(app.submit(self.c,self.payload(correct=False))['passed']); self.assertTrue(app.submit(self.c,self.payload())['passed']); self.assertTrue(app.submit(self.c,self.payload(1))['passed'])
        with app.connect() as c: self.assertEqual(app.state(c)['01:0']['attempts'],2); self.assertTrue(app.state(c)['01:1']['passed'])
    def test_evidence_required(self):
        p=self.payload(); p['confirmed']=False
        with self.assertRaises(ValueError): app.submit(self.c,p)
    def test_preserve_pass(self):
        app.submit(self.c,self.payload()); r=app.submit(self.c,self.payload(correct=False)); self.assertTrue(r['passed']); self.assertFalse(r['correct'])
if __name__=='__main__': unittest.main()
