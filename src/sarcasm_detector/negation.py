"""Negation window and exception handling."""
def negation_factor(words,index,cfg):
    """Return the configured damped polarity flip and an explanation if negated."""
    n=0;walked=0;j=index-1;window=int(cfg.values['negation_window'])
    while j>=0 and walked<window:
        word=words[j]
        if any(ch in word for ch in '.!?;,') or word in {'but','however','although','though','yet','—','–'}:break
        if word in cfg.negations or word.endswith("n't") or word.endswith('n’t'):n+=1
        if word.isalpha():walked+=1
        j-=1
    prior=' '.join(words[max(0,index-int(cfg.values['negation_window'])):index+1])
    if n%2 and 'not only' not in prior and not any(k in prior for k in ('no doubt','not bad')):
        return float(cfg.values['negation_flip_factor']),['negation']
    return 1.0,[]
