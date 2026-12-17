import math
from .models import Result
def score(result,cfg):
    """Combine evidence and populate verdict and intended sentiment."""
    raw=1-math.prod(1-max(0,min(1,e.weight)) for e in result.evidence)
    incongruity=any(e.rule_id in {'S01','D01','D02','D05','P01','P03'} for e in result.evidence)
    ids={e.rule_id for e in result.evidence}
    phrase_with_surface='P02' in ids and bool(ids & {'P05','P06','P08','P09','P10','P11','P12'})
    if not incongruity and not phrase_with_surface and result.literal_sentiment['label']!='positive':raw*=cfg.values['scoring']['negative_gate_multiplier']
    if any(e.rule_id=='P01' for e in result.evidence):raw=max(raw,cfg.values['scoring']['explicit_tag_minimum'])
    digits=cfg.values['round_digits']; result.sarcasm_score=round(max(0,min(1,raw)),digits); th=cfg.values['thresholds']; x=result.sarcasm_score
    result.label='sarcastic' if x>=th['sarcastic'] else 'possibly_sarcastic' if x>=th['possible'] else 'not_sarcastic'
    conf=x if result.label=='sarcastic' else 1-x if result.label=='not_sarcastic' else 1-2*abs(x-(th['possible']+th['sarcastic'])/2)
    layers={e.layer for e in result.evidence};result.layers_agreeing=len(layers)
    result.confidence=round(min(cfg.values['confidence_cap'],conf+(cfg.values['scoring']['three_layer_confidence_bonus'] if len(layers)==3 else 0)),digits)
    lit=result.literal_sentiment; compound=lit['compound']
    if result.label=='sarcastic' and lit['label']=='positive':compound*=cfg.values['scoring']['intended_flip_factor']
    labels=cfg.values['sentiment_labels']; label='positive' if compound>=labels['positive'] else 'negative' if compound<=labels['negative'] else 'neutral'
    result.intended_sentiment={'compound':round(compound,digits),'label':label,'uncertain':result.label=='possibly_sarcastic'}
    return result
