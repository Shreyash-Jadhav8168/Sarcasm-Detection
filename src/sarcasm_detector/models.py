from dataclasses import dataclass, field, asdict
import json
@dataclass
class Token:
    """A token with source offsets and sentiment annotations."""
    text:str; lower:str; start:int; end:int; is_upper:bool=False; is_elongated:bool=False; valence:float=0.; modifiers:list=field(default_factory=list)
@dataclass
class Evidence:
    """One weighted, human-readable reason for the analysis."""
    rule_id:str; layer:str; weight:float; span:str; explanation:str
@dataclass
class Result:
    """Complete sentiment and sarcasm analysis result."""
    original_text:str; tokens:list; sentences:list; literal_sentiment:dict; sarcasm_score:float=0.; label:str="not_sarcastic"; confidence:float=1.; intended_sentiment:dict=field(default_factory=dict); evidence:list=field(default_factory=list); context_used:list=field(default_factory=list); layers_agreeing:int=0
    def to_dict(self):
        """Serialize the result with stable JSON-compatible keys."""
        return {'text':self.original_text,'context_used':self.context_used,'literal_sentiment':self.literal_sentiment,'sarcasm':{'score':self.sarcasm_score,'label':self.label,'confidence':self.confidence,'layers_agreeing':self.layers_agreeing,'evidence_count':len(self.evidence)},'intended_sentiment':self.intended_sentiment,'evidence':[asdict(e) for e in self.evidence]}
    def to_json(self):
        """Return readable UTF-8-preserving JSON."""
        return json.dumps(self.to_dict(),ensure_ascii=False,indent=2)
