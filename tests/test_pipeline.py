import json,time
import pytest
from sarcasm_detector import SarcasmAnalyzer

def test_acceptance_examples():
    a=SarcasmAnalyzer()
    assert a.analyze("I love this phone, it works great.").label=="not_sarcastic"
    assert a.analyze("Oh great, another Monday meeting.").label=="sarcastic"
    assert a.analyze("This is not good.").literal_sentiment['label']=='negative'
    assert a.analyze("Yeah right, like that will work. 🙄").label=='sarcastic'
    assert a.analyze("Thanks for your help!").label=='not_sarcastic'
    assert a.analyze('Best day ever /s').sarcasm_score>=.90
    assert a.analyze('I failed the exam 😂').sarcasm_score<=.55

def test_empty_type_json_determinism_and_length():
    a=SarcasmAnalyzer(); assert a.analyze('').literal_sentiment['label']=='neutral'
    with pytest.raises(TypeError): a.analyze(None)
    first=a.analyze('Fine 🙄').to_json();assert json.loads(first)['sarcasm']['label'];assert first==a.analyze('Fine 🙄').to_json()
    start=time.perf_counter();a.analyze('great '*1667);assert time.perf_counter()-start<2

def test_layers_can_be_disabled():
    a=SarcasmAnalyzer(); text='Oh great, another meeting.'
    a.config.values['enabled']['pragmatic']=False
    assert 'P02' not in {e.rule_id for e in a.analyze(text).evidence}
    a.config.values['enabled']['discourse']=False
    assert not any(e.layer=='discourse' for e in a.analyze(text,[{'speaker':'A','text':'A bad delay.'}]).evidence)
    a.config.values['enabled']['semantic']=False
    assert 'S01' not in {e.rule_id for e in a.analyze(text).evidence}
