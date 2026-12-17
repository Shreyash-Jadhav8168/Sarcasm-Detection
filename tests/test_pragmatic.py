from sarcasm_detector import SarcasmAnalyzer

def ids(text): return {e.rule_id for e in SarcasmAnalyzer().analyze(text).evidence}
def test_pragmatic_rules():
    cases={
      "Love Mondays /s":("P01",), "Oh great, another meeting.":("P02",),
      "I love it when my email gets ignored.":("P03",), "Best day ever.":("P04",),
      "Fine 🙄":("P05",), "I failed again 😂":("P06",),
      "Your 'helpful' advice":("P07",), "Sure, that sounds great...":("P08",),
      "Wonderful!!!":("P09",), "Greeeat.":("P10",), "thanks so MUCH":("P11",),
      "Oh really?":("P12",), "Wonderful.":("P13",)
    }
    for text,expected in cases.items(): assert set(expected)<=ids(text),text
    assert "P01" not in ids("Love Mondays")
    assert "P03" not in ids("I love this new phone")
    assert "P05" not in ids("Fine")
    assert "P06" not in ids("I love the result 😂")
    assert "P09" not in ids("Terrible!!!")
    assert "P11" not in ids("Thanks so much")
    assert "P13" not in ids("Wonderful service")
    no_cue={"P02":"A meeting starts now.","P04":"I enjoy the weekend.","P07":"Your helpful advice.","P08":"That sounds great.","P10":"Great.","P12":"Really nice."}
    for rule,text in no_cue.items(): assert rule not in ids(text),(rule,text)

def test_semantic_rules():
    assert 'S01' in ids('Oh great, another deadline.')
    assert 'S01' not in ids('This is not good; the deadline is close.')
    assert 'S02' in ids('Wonderful, but awful.')
    assert 'S03' in ids('I absolutely love waiting in traffic.')
    assert 'S02' not in ids('Good and nice.')
    assert 'S03' not in ids('I love waiting in traffic.')
