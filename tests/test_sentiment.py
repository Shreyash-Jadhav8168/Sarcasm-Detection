from sarcasm_detector import SarcasmAnalyzer

def test_modifiers_and_negation():
    a=SarcasmAnalyzer()
    assert a.analyze("very good").literal_sentiment["compound"] > a.analyze("good").literal_sentiment["compound"]
    assert a.analyze("slightly good").literal_sentiment["compound"] < a.analyze("good").literal_sentiment["compound"]
    assert a.analyze("not good").literal_sentiment["compound"] < 0
    assert a.analyze("not not good").literal_sentiment["compound"] > 0
    assert a.analyze("not bad").literal_sentiment["compound"] > 0
    assert a.analyze("very really good").literal_sentiment["compound"] > a.analyze("very good").literal_sentiment["compound"]

def test_emphasis_and_contributions():
    a=SarcasmAnalyzer()
    assert a.analyze("GREAT!").literal_sentiment["compound"] > a.analyze("great").literal_sentiment["compound"]
    assert any("terminal_exclamation" in m for c in a.analyze("great!!!").literal_sentiment["token_contributions"] for m in c["modifiers"])
