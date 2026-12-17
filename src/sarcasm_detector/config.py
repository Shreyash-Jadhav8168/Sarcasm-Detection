"""Load YAML configuration and all data packs."""
import json
from pathlib import Path

class Config:
    """Load and expose analyzer configuration and lexicon files."""
    def __init__(self,path=None):
        """Load analyzer settings and data relative to the selected project root."""
        module_dir=Path(__file__).resolve().parent
        project_root=module_dir.parents[1]
        default_root=project_root if (project_root/'data').exists() else module_dir
        cp=Path(path).resolve() if path else default_root/'config/config.yaml'
        self.root=cp.parent.parent
        try:
            import yaml
        except ImportError as exc:
            raise RuntimeError('PyYAML is required; install the project dependencies') from exc
        self.values=yaml.safe_load(cp.read_text(encoding='utf8')) or {}
        def load_json(name): return json.loads((self.root/'data'/name).read_text(encoding='utf8'))
        self.lexicon=load_json('sentiment_lexicon.json')
        self.intensifiers=load_json('intensifiers.json')
        self.rules=load_json('sarcasm_phrases.json')
        self.negative=[x.strip().lower() for x in (self.root/'data/negative_situations.txt').read_text(encoding='utf8').splitlines() if x.strip()]
        self.negations=set((self.root/'data/negations.txt').read_text(encoding='utf8').split())
        self.negation_exceptions=load_json('negation_exceptions.json')
        self.emoji_cues=load_json('emoji_cues.json')
