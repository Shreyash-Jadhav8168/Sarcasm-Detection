import re
from .models import Evidence
from .sentiment import sentiment
def discourse(text,context,sent,cfg,current_speaker=None):
    """Compare clauses and recent conversation messages for incongruity."""
    out=[]; messages=(context or [])[-cfg.values['context_depth']:]; decay=cfg.values['context_decay']; weights=cfg.values['weights']
    clauses=re.split(r'\b(?:but|however|though|yet)\b',text,flags=re.I)
    if len(clauses)>1:
        a=sentiment(clauses[0],cfg)[0]['compound']; b=sentiment(clauses[-1],cfg)[0]['compound']
        if a*b<0 and abs(a)>=cfg.values['semantic_thresholds']['clause_compound'] and abs(b)>=cfg.values['semantic_thresholds']['clause_compound']:out.append(Evidence('D01','discourse',weights['D01'],text,'Contrasting clause polarity'))
    for back,msg in enumerate(reversed(messages)):
        prev=sentiment(msg.get('text',''),cfg)[0]; factor=decay[min(back,len(decay)-1)]; prior=msg.get('text','').lower(); now=text.lower()
        if prev['compound']<=-cfg.values['semantic_thresholds']['positive_compound'] and sent['compound']>=cfg.values['semantic_thresholds']['positive_compound']:
            same=bool(current_speaker is not None and msg.get('speaker')==current_speaker)
            w=weights['D02']*(cfg.values['same_speaker_context_factor'] if same else 1)*factor
            out.append(Evidence('D02','discourse',w,msg.get('text',''),'Positive reply after negative context'))
        if any(re.search(r'\b'+re.escape(n)+r'\b',prior) for n in cfg.negative) and len(text.split())<=cfg.values['short_reply_max_words'] and sent['compound']>=cfg.values['semantic_thresholds']['positive_compound']:out.append(Evidence('D05','discourse',weights['D05']*factor,text,'Short positive reaction to bad news'))
        if any(re.search(rule['pattern'],text,re.I) for rule in cfg.rules if rule['id']=='P02') and any(re.search(r'\b'+re.escape(n)+r'\b',prior) for n in cfg.negative):
            out.append(Evidence('D03','discourse',weights['D03']*factor,text,'Praise-formula reply after complaint'))
        shared=[p for p,value in cfg.lexicon.items() if value>2 and re.search(r"\b"+re.escape(p)+r"\b",prior) and re.search(r"\b"+re.escape(p)+r"\b",now)]
        opener=bool(re.match(r"\s*(?:oh|sure|yeah)\b",now))
        quoted=any(re.search(r"[\"\x27]\s*"+re.escape(word)+r"\s*[\"\x27]",now) for word in shared)
        if shared and (opener or quoted):
            out.append(Evidence('D04','discourse',weights['D04']*factor,text,'Echoed praise'))
        if back>=2:break
    return out
