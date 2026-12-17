import math
from .preprocessing import preprocess
from .intensifiers import apply_intensifiers
from .negation import negation_factor

def sentiment(text,cfg):
    """Compute lexicon sentiment with modifiers and explainable contributions."""
    tokens,_,_=preprocess(text); contributions=[]; total=0.; words=[t.lower for t in tokens]
    for i,t in enumerate(tokens):
        base=float(cfg.lexicon.get(t.lower,0)); v=base; mods=[]
        # Phrase exceptions come from data and can override ordinary composition.
        for phrase,override in cfg.negation_exceptions.items():
            parts=phrase.split()
            if override is not None and len(parts)<=i+1 and words[i-len(parts)+1:i+1]==parts:
                base=float(override); v=base; mods.append('exception:'+phrase); break
        if not v and not mods: continue
        scale,modifiers=apply_intensifiers(words,i,cfg); v*=scale; mods.extend(modifiers)
        factor,neg_modifiers=negation_factor(words,i,cfg); v*=factor; mods.extend(neg_modifiers)
        if t.is_upper:
            delta=cfg.values['emphasis']['all_caps'];v+=math.copysign(delta,v);mods.append('all_caps')
        t.valence=v;t.modifiers=mods;total+=v
        contributions.append({'token':t.text,'base':base,'modifiers':mods,'adjusted':round(v,3)})
    # Terminal exclamation adds emphasis in the direction of the sentence's overall polarity.
    count=min(len(text)-len(text.rstrip('!')),int(cfg.values['emphasis']['max_exclamations']))
    if count and contributions and total:
        boost=math.copysign(count*cfg.values['emphasis']['exclamation'],total);total+=boost
        contributions[-1]['modifiers'].append(f'terminal_exclamation:{count}')
        contributions[-1]['adjusted']=round(contributions[-1]['adjusted']+boost,3)
    alpha=float(cfg.values['alpha']); compound=total/math.sqrt(total*total+alpha) if total else 0.
    labels=cfg.values['sentiment_labels']; label='positive' if compound>=labels['positive'] else 'negative' if compound<=labels['negative'] else 'neutral'
    return {'compound':round(compound,3),'label':label,'token_contributions':contributions},tokens
