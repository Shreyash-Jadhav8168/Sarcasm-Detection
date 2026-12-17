from sarcasm_detector import SarcasmAnalyzer
def test_explicit_tag_override_and_confidence():
    r=SarcasmAnalyzer().analyze('Best day /s');assert r.sarcasm_score>=.9 and r.label=='sarcastic'
    assert 0<=r.confidence<=.99
