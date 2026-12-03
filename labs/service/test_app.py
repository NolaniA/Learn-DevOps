import unittest
from app import route
class ServiceTests(unittest.TestCase):
    def test_health(self): self.assertEqual(route('/health'),(200,{'status':'ok'}))
    def test_missing(self): self.assertEqual(route('/missing')[0],404)
    def test_version(self): self.assertIn('version',route('/')[1])
if __name__=='__main__': unittest.main()
