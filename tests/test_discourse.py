from sarcasm_detector import SarcasmAnalyzer

def test_context_rules():
    a=SarcasmAnalyzer(); context=[{"speaker":"A","text":"Your flight has been cancelled."}]
    result=a.analyze("Wonderful.",context)
    assert result.label=="sarcastic" and {'D02','D05'} <= {e.rule_id for e in result.evidence}
    assert a.analyze("Wonderful.",[{"speaker":"A","text":"You won the lottery!"}]).label=="not_sarcastic"
    assert 'D03' in {e.rule_id for e in a.analyze('Oh great.',[{"speaker":"A","text":"The deadline moved up."}]).evidence}
    assert 'D04' in {e.rule_id for e in a.analyze('Oh, great service.',[{"speaker":"A","text":"Great service."}]).evidence}
    assert 'D01' in {e.rule_id for e in a.analyze('Good but broken.').evidence}
    same=a.analyze('Wonderful.',context,current_speaker='A')
    d02=next(e for e in same.evidence if e.rule_id=='D02')
    assert d02.weight==0.15
    assert 'D02' not in {e.rule_id for e in a.analyze('Wonderful.',[{"speaker":"A","text":"You won the lottery!"}]).evidence}
