from .config import Config
from .sentiment import sentiment
from .pragmatic import pragmatic
from .discourse import discourse
from .models import Result,Evidence
from .scoring import score
from .preprocessing import preprocess
class SarcasmAnalyzer:
    """Rule-based, explainable sentiment and sarcasm analyzer."""
    def __init__(self,config_path=None):
        """Create an analyzer, optionally using a project config file."""
        self.config=Config(config_path)
    def analyze(self,text,context=None,current_speaker=None):
        """Analyze text and optional earlier messages."""
        if not isinstance(text,str):raise TypeError('text must be a string')
        context=context or []; tokens,sentences,_=preprocess(text); literal,tokens=sentiment(text,self.config)
        ev=[]
        if self.config.values['enabled']['pragmatic']:ev+=pragmatic(text,literal,self.config)
        if self.config.values['enabled']['discourse']:ev+=discourse(text,context,literal,self.config,current_speaker)
        if not text.strip():ev.append(Evidence('EMPTY','semantic',0,'','Empty input is neutral'))
        result=Result(text,tokens,sentences,literal,evidence=ev,context_used=context[-3:])
        return score(result,self.config)
