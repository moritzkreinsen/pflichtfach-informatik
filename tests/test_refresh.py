import sys, unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
from refresh_news import combine

def snapshot(day, *keys):
    return {'last_success':f'2026-12-{day:02d}T12:00:00Z','articles':[
        dict(id=k,url='https://example.org/'+k,title=k,summary='',summary_source='',manual=0,review='{}') for k in keys]}

class RefreshTests(unittest.TestCase):
    def test_union_survives_rebuild(self):
        base=snapshot(1,'a')
        first=snapshot(7,'a','b')
        last=snapshot(14,'a','c','duplicate','Portalsuche')
        last['articles'][2]['url']='https://example.org/b'
        merged=combine(base,[last,first,snapshot(1,'obsolete')])
        self.assertEqual([x['id'] for x in merged['articles']],['a','b','c'])
        self.assertEqual(merged['last_success'],last['last_success'])
        self.assertEqual(combine(merged,[first,last]),merged)
