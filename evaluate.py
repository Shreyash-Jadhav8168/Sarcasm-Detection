import csv
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent / "src"))
from sarcasm_detector import SarcasmAnalyzer
def main():
    """Evaluate the hand-labeled fixture and print metrics/errors."""
    if hasattr(sys.stdout, 'reconfigure'): sys.stdout.reconfigure(errors='replace')
    an=SarcasmAnalyzer();tp=fp=tn=fn=0;sent_ok=0;rows=[]
    with open(Path(__file__).parent/'tests/fixtures/labeled_examples.csv',encoding='utf8',newline='') as f:
      for row in csv.DictReader(f):
        context=[{'speaker':'context','text':row['context']}] if row['context'] else []
        r=an.analyze(row['text'],context);pred=r.label=='sarcastic';actual=row['sarcasm']=='sarcastic'
        if pred and actual:tp+=1
        elif pred:fp+=1;rows.append(('FP',row,r))
        elif actual:fn+=1;rows.append(('FN',row,r))
        else:tn+=1
        sent_ok+=r.literal_sentiment['label']==row['sentiment']
    prec=tp/(tp+fp) if tp+fp else 0;rec=tp/(tp+fn) if tp+fn else 0;f1=2*prec*rec/(prec+rec) if prec+rec else 0
    print(f'accuracy={(tp+tn)/(tp+tn+fp+fn):.3f} precision={prec:.3f} recall={rec:.3f} F1={f1:.3f} sentiment_accuracy={sent_ok/(tp+tn+fp+fn):.3f}')
    print(f'confusion matrix [[TN={tn}, FP={fp}], [FN={fn}, TP={tp}]]')
    for kind,row,r in rows:print(kind,row['text'],[e.rule_id for e in r.evidence])
if __name__=='__main__':main()
