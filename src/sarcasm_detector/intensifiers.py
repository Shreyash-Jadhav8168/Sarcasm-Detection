"""Intensity modifier handling for sentiment tokens."""
def apply_intensifiers(words,index,cfg):
    """Return a capped scale and descriptions for modifiers in the local window."""
    window=int(cfg.values['intensifier_window']); lower=max(0,index-window); scale=1.0; descriptions=[]
    # Prefer two-word modifiers, then apply remaining one-word modifiers in order.
    consumed=set()
    for width in (2,):
        for start in range(index-width,lower-1,-1):
            phrase=' '.join(words[start:start+width])
            if phrase in cfg.intensifiers:
                scale=min(float(cfg.values['intensifier_scale_cap']),scale*(1+float(cfg.intensifiers[phrase])))
                descriptions.append('intensifier:'+phrase);consumed.update(range(start,start+width))
    for position in range(index-1,lower-1,-1):
        if position in consumed:continue
        phrase=words[position]
        if phrase in cfg.intensifiers:
            scale=min(float(cfg.values['intensifier_scale_cap']),scale*(1+float(cfg.intensifiers[phrase])))
            descriptions.append('intensifier:'+phrase)
    return scale,descriptions
