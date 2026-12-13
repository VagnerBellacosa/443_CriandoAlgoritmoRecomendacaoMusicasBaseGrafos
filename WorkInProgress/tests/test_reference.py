import unittest
from src.reference import recommend,read
class RecommendationTests(unittest.TestCase):
    def test_rank(self):
        r=recommend('u1'); self.assertEqual((r[0]['id'],r[0]['score']),('t2',9))
    def test_exclusion(self):
        self.assertFalse({'t1','t3'} & {r['id'] for r in recommend('u1',100)})
    def test_cold_start(self):
        r=recommend('u5'); self.assertEqual(r[0]['id'],'t1'); self.assertTrue(all(x['score']==0 for x in r))
    def test_unknown(self): self.assertEqual(recommend('missing'),[])
    def test_limit(self): self.assertEqual(len(recommend('u1',2)),2)
    def test_integrity(self):
        users={r['id'] for r in read('users.csv')}; tracks={r['id'] for r in read('tracks.csv')}
        for r in read('likes.csv'): self.assertIn(r['user_id'],users); self.assertIn(r['track_id'],tracks)
if __name__=='__main__': unittest.main()
