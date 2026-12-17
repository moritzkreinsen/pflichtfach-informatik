import json, tempfile, unittest
from pathlib import Path
from unittest.mock import patch
from test_static import fixture, ID, build, parse_proposal
from news_data import public_articles

class ExclusionTests(unittest.TestCase):
    def test_checkbox_without_regions(self):
        def body(**fields):
            return '```json\n' + json.dumps(dict(version=1,article_id=ID,**fields)) + '\n```'
        self.assertEqual(parse_proposal(body(exclude=True), fixture(), {ID:['HE']}), (ID,None))
        for fields in [dict(exclude=False),dict(exclude=1),dict(exclude=True,regions=['NW'])]:
            with self.assertRaises(ValueError):
                parse_proposal(body(**fields), fixture(), {})

    def test_issue(self):
        def body(**changes):
            data = dict(version=1, article_id=ID, previous_regions=['NW'], exclude='unrelated')
            data.update(changes)
            return '```json\n' + json.dumps(data) + '\n```'
        self.assertEqual(parse_proposal(body(), fixture(), {}), (ID,'unrelated'))
        for change in [dict(exclude='unknown'),dict(regions=['HE']),dict(previous_regions=['BY']),dict(url='https://example.org')]:
            with self.assertRaises(ValueError):
                parse_proposal(body(**change), fixture(), {})

    def test_hidden_in_json_and_rss_even_after_reimport(self):
        data = fixture()
        row = data['articles'][0]
        data['articles'].append(dict(row,id='b'*64))
        entry = {k: row[k] for k in ('title','url','source')}
        entry.update(reason='unrelated',issue=42)
        with tempfile.TemporaryDirectory() as tmp, patch('news_data.load_exclusions',return_value={ID:entry}):
            root=Path(tmp)
            self.assertEqual(public_articles(data,{}),[])
            build(root,data,{})
            self.assertEqual(json.loads((root/'data/news.json').read_text())['articles'],[])
            for feed in ('all','NW','HE-NW'):
                self.assertNotIn('<item>',(root/'feeds'/f'{feed}.rss').read_text())
