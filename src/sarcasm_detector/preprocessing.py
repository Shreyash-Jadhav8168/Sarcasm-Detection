import re
from .models import Token
def preprocess(text):
    """Tokenize input while preserving original spans and surface cues."""
    pattern=r"[\w]+(?:['’][\w]+)?|[\U0001F300-\U0001FAFF]|[^\w\s]"
    tokens=[]
    for m in re.finditer(pattern,text):
        raw=m.group(); collapsed=re.sub(r"(.)\1{2,}",r"\1",raw.lower())
        tokens.append(Token(raw,collapsed,m.start(),m.end(),raw.isupper() and len(raw)>=2,bool(re.search(r"(.)\1{2,}",raw,re.I))))
    expanded=text.lower().replace("can't","can not").replace("won't","will not").replace("don't","do not")
    expanded=re.sub(r"n't\b"," not",expanded)
    sentences=[s for s in re.split(r"(?<=[.!?])|[\n]+",text) if s.strip()]
    return tokens,sentences,expanded
def clauses(text):
    """Split text into clauses at punctuation and contrast connectors."""
    return [x.strip() for x in re.split(r"[,;—–-]|\b(?:but|however|although|though|yet)\b",text,flags=re.I) if x.strip()]
