from sarcasm_detector.preprocessing import preprocess,clauses

def test_spans_elongation_and_splitting():
    tokens,sentences,normalized=preprocess("Greeeat! Don't go. Fine 🙄")
    assert tokens[0].is_elongated and tokens[0].lower=='great' and tokens[0].start==0
    assert len(sentences)==3 and 'do not' in normalized and 'can not' in preprocess("can't go")[2]
    assert len(clauses('Good, but bad; still fine'))==3
