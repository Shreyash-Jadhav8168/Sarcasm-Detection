from sarcasm_detector import SarcasmAnalyzer
from sarcasm_detector.negation import negation_factor
def test_negation_window_and_stops():
    c=SarcasmAnalyzer().config
    assert negation_factor(['not','really','good'],2,c)[0]<0
    assert negation_factor(['not','but','good'],2,c)[0]==1
