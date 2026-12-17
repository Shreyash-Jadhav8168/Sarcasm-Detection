import json
from sarcasm_detector.models import Token,Evidence,Result
def test_result_serialization():
    r=Result('great',[Token('great','great',0,5)],['great'],{'compound':.5,'label':'positive'})
    r.evidence=[Evidence('P02','pragmatic',.5,'great','test')]
    d=json.loads(r.to_json());assert d['text']=='great' and d['evidence'][0]['rule_id']=='P02'
