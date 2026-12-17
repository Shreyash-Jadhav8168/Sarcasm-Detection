from sarcasm_detector.config import Config
def test_config_and_data_packs():
    c=Config(); assert c.values['context_depth']==3
    assert len(c.lexicon)>=500 and len(c.negative)>=150
    assert c.emoji_cues['🙄']['type']=='sarcastic'
