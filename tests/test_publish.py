import unittest, tempfile, json, sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
import publish_news as app
class PublishTests(unittest.TestCase):
    def test_publish(self):
        with tempfile.TemporaryDirectory() as d:
            root=Path(d); old=app.ROOT; app.ROOT=root
            try:
                (root/'public/data').mkdir(parents=True)
                item=dict(id='a',date='2020-01-01',category='tn',title_en='Test',title_ta='சோதனை',summary_en='Test only',summary_ta='சோதனை',source='Test',url='https://example.com',approved=True)
                def write(rows):
                    (root/'editorial.json').write_text(json.dumps(rows))
                write([item,{**item,'id':'b','approved':False},{**item,'id':'c','date':'2999-01-01'}])
                app.publish()
                self.assertEqual([x['id'] for x in json.loads((root/'public/data/news.json').read_text())],['a'])
                write([{**item,'url':'javascript:alert(1)'}])
                with self.assertRaises(ValueError): app.publish()
                write([item,item])
                with self.assertRaises(ValueError): app.publish()
            finally: app.ROOT=old
