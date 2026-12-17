import argparse,csv,json,sys
from .pipeline import SarcasmAnalyzer
def main():
    """Run the sarcasm detector CLI."""
    if hasattr(sys.stdout,'reconfigure'): sys.stdout.reconfigure(encoding='utf-8',errors='replace')
    p=argparse.ArgumentParser();p.add_argument('text',nargs='?');p.add_argument('--context',action='append',default=[]);p.add_argument('--file');p.add_argument('--csv');p.add_argument('--text-col',default='text');p.add_argument('--json',action='store_true');p.add_argument('--explain',action='store_true');a=p.parse_args();an=SarcasmAnalyzer()
    if a.csv:
        with open(a.csv,encoding='utf8',newline='') as f:
            for row in csv.DictReader(f):print(an.analyze(row[a.text_col]).to_json())
        return
    texts=open(a.file,encoding='utf8').read().splitlines() if a.file else [a.text or sys.stdin.read()]
    for text in texts:
        r=an.analyze(text,[{'speaker':'context','text':x} for x in a.context])
        if a.json or a.explain:print(r.to_json())
        else:print(f'{r.label} ({r.confidence:.3f}) - {r.literal_sentiment["label"]}; '+', '.join(e.rule_id for e in r.evidence[:3]))
if __name__=='__main__':main()
