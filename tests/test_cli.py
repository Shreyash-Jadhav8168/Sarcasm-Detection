import json
from sarcasm_detector.cli import main
def test_cli_json(monkeypatch,capsys):
    monkeypatch.setattr('sys.argv',['sarcasm-detector','Oh great, another meeting.','--json'])
    main();assert json.loads(capsys.readouterr().out)['sarcasm']['label']=='sarcastic'
