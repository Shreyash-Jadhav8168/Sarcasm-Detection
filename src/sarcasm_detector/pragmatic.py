import re
from .sentiment import sentiment
from .models import Evidence

def pragmatic(text,sent,cfg):
    """Collect configured surface patterns and semantic incongruity cues."""
    out=[]; enabled=cfg.values['enabled']['pragmatic']
    if enabled:
        for rule in cfg.rules:
            matches=list(re.finditer(rule['pattern'],text,re.I))
            if not matches: continue
            if rule['id']=='P11': matches=[m for m in matches if m.group().isupper()]
            if rule['id']=='P09' and not re.search(r'\b(?:great|good|wonderful|perfect|nice|love|best|excellent|awesome)\b',text,re.I): continue
            if rule['id']=='P03' and not any(re.search(r'\b'+re.escape(term)+r'\b',text,re.I) for term in cfg.negative): continue
            if rule['id']=='P06' and sent['label']!='negative': continue
            if matches: out.append(Evidence(rule['id'],'pragmatic',cfg.values.get('pattern_weights',{}).get(rule['id'],rule['weight']),'; '.join(m.group() for m in matches),rule['explanation']))
    # Require the positive wording and negative situation to occur in the same sentence.
    if cfg.values['enabled']['semantic']:
        for sentence in [part for part in re.split(r'(?<=[.!?])|[\n]+',text) if part.strip()]:
            low=sentence.lower(); neg=[term for term in cfg.negative if re.search(r'\b'+re.escape(term)+r'\b',low)]
            guarded=bool(re.search(r"\b(?:not|never|no)\s+(?:very\s+)?(?:good|great|nice|wonderful|perfect)\b",low))
            local_sentiment=sentiment(sentence,cfg)[0]
            if local_sentiment['compound']>=cfg.values['semantic_thresholds']['positive_compound'] and neg and not guarded:
                out.append(Evidence('S01','semantic',cfg.values['weights']['S01'],neg[0],'Positive wording with negative situation'))
                if re.search(r'\b(?:so|absolutely|really)\s+(?:love|thrilled|happy|excited)\b',low):
                    out.append(Evidence('S03','semantic',cfg.values['weights']['S03'],neg[0],'Intensified positive with negative situation'))
    # Strong polarity contrast across clauses is a separate semantic signal.
    clauses=re.split(r'[,;—–]|\b(?:but|however|although|though|yet)\b',text,flags=re.I)
    if cfg.values['enabled']['semantic'] and len(clauses)>1:
        vals=[]
        for clause in clauses:
            value=sum(float(cfg.lexicon.get(w.lower(),0)) for w in re.findall(r"[A-Za-z']+",clause))
            vals.append(value)
        threshold=cfg.values['semantic_thresholds']['strong_valence']
        for i,a in enumerate(vals):
            for j in range(i+1,len(vals)):
                b=vals[j]
                positive_first=a>0 and b<0
                intensified=bool(re.search(r'\b(?:very|really|extremely|absolutely|totally|so|incredibly|super|utterly|quite)\b',clauses[i]+' '+clauses[j],re.I))
                if a*b<0 and abs(a)>=threshold and abs(b)>=threshold and (positive_first or intensified):
                    out.append(Evidence('S02','semantic',cfg.values['weights']['S02'],text,'Strong opposite polarity across clauses'));return out
    return out
