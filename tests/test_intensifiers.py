from sarcasm_detector import SarcasmAnalyzer
from sarcasm_detector.intensifiers import apply_intensifiers
def test_intensifier_scales_and_records():
    c=SarcasmAnalyzer().config; scale,mods=apply_intensifiers(['very','really','good'],2,c)
    assert scale>1 and len(mods)==2
