# Sarcasm Detection and Sentiment Analysis

An interpretable English text analyzer using lexicon sentiment, pragmatic patterns, and short conversational context. No trained model is used.

## Install and run

```sh
python -m pip install -e '.[test]'
python -m sarcasm_detector.cli "Oh great, another Monday meeting." --json
python -m sarcasm_detector.web
python -m pytest
```

Python API: `SarcasmAnalyzer().analyze(text, context=[{"speaker":"A","text":"..."}])`. Context is oldest first. CLI supports `--context`, `--file`, `--csv`, `--json`, and `--explain`.

## Browser interface

Run `python -m sarcasm_detector.web` and open [http://127.0.0.1:8765](http://127.0.0.1:8765). Paste any English text, add earlier messages one per line if useful, then select **Analyze text**. The readout shows literal and intended sentiment, the sarcasm score and confidence, matched evidence, and per-token sentiment contributions. The server binds to localhost by default and uses only the Python standard library.

## Architecture

```text
text -> preprocessing -> lexicon sentiment -> pragmatic rules -> discourse context -> noisy-OR scoring -> JSON
```

Rule packs, lexicon, and cues are in `data/`; thresholds and weights are in `config/config.yaml`. Output carries matched rules and token contributions.

Run `python evaluate.py` to see accuracy, sarcasm precision/recall/F1, confusion matrix, and misclassified examples.

## Rule groups

| Layer | Rules | Signals |
| --- | --- | --- |
| Pragmatic | P01–P13 | Tags, stock phrases, emoji, quotes, punctuation, elongation, and flat praise |
| Semantic | S01–S03 | Praise paired with negative situations, mixed clause polarity, and intensified incongruity |
| Discourse | D01–D05 | Clause contrast, context reversal, complaint replies, echoed praise, and short positive replies to bad news |

## Rule reference

| ID | Evidence cue | Base weight |
| --- | --- | ---: |
| P01 | Explicit sarcasm tag | 0.90 |
| P02 | Stock sarcastic opener | 0.35 (tuned in config) |
| P03 | Love phrase paired with an unpleasant situation | 0.35 (tuned in config) |
| P04 | Hyperbolic positive phrase | 0.15 |
| P05 | Sarcastic emoji | 0.40 |
| P06 | Laughing emoji with negative sentiment | 0.15 |
| P07 | Scare quotes around praise | 0.25 |
| P08 | Ellipsis after positive wording | 0.10 |
| P09 | Repeated terminal punctuation with praise | 0.10 |
| P10 | Elongated positive word | 0.15 |
| P11 | Uppercase praise in a lowercase sentence | 0.10 |
| P12 | Rhetorical question opener | 0.20 |
| P13 | Short flat positive reaction | 0.10 |
| S01 | Positive wording in an unpleasant situation | 0.45 (tuned in config) |
| S02 | Strong opposing polarity across clauses | 0.20 |
| S03 | Intensified positive plus unpleasant situation | 0.10 |
| D01 | Clause polarity contrast | 0.20 |
| D02 | Positive reply after negative context | 0.30 |
| D03 | Praise formula after a complaint | 0.15 |
| D04 | Echoed praise | 0.20 |
| D05 | Short positive reply to bad news | 0.25 (tuned in config) |

## Limitations

Deadpan sarcasm without lexical or context cues is missed. Lexicon coverage is limited and does not account for domain slang, world knowledge, or long conversations. Weights are hand-tuned estimates, not learned values. Treat results as explainable estimates, not ground truth.
