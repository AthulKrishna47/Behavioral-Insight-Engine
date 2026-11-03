# Behavioral Insight Engine

An explainable analytics system for daily behavior data. It detects trends and anomalies, backs every insight with evidence, scores its confidence, and **declines to produce an insight when there isn't enough data**.

## Why this exists

Most "insight" tools output conclusions without showing why. This project makes every claim traceable: each insight lists the numbers behind it, and the system says "not enough evidence" instead of guessing.

## What it does

| Capability | Method |
|---|---|
| Trend detection | Rolling averages over steps, sleep, screen time, deep work, exercise |
| Anomaly detection | Isolation Forest over daily records |
| Explanations | Human-readable reasons derived from feature deviations |
| Confidence scoring | Heuristic score from effect size and sample size (see Limitations) |
| Evidence sufficiency | Abstains below a minimum amount of data |

## Quick start

```bash
git clone https://github.com/AthulKrishnaAV47/Behavioral-Insight-Engine.git
cd Behavioral-Insight-Engine
pip install -r requirements.txt
python run.py        
pytest
```

## Example output

```
PATTERN DISCOVERY
Insight: Deep work improved.
Confidence: 0.95
Evidence: Average changed from 3.04 to 3.84 (+26.66%)

ANOMALY DETECTION
Date: 2026-01-20
Reason: reduced sleep (5.5 h), high screen time (8.5 h), low exercise (4 min)
Model score: 0.80
```

## Project structure

```
src/
  loader.py                  load data
  preprocess.py              cleaning
  features.py                feature engineering
  patterns.py                trend detection
  anomaly.py                 Isolation Forest
  evidence.py                evidence generation
  confidence.py              confidence scoring
  evidence_sufficiency.py    abstention logic
tests/                       pytest suite
decisions.md                 design decisions and trade-offs
```

## Limitations (honest version)

- The dataset is **synthetic**, so findings show the pipeline works, not that the insights hold for real people.
- Confidence scores are **heuristic, not calibrated probabilities**. An Isolation Forest score is not a probability of being anomalous.
- Test coverage currently focuses on patterns, evidence, and confidence; the anomaly module and loader need tests.

## Roadmap

- [ ] Evaluate on a real public wearable/sleep dataset
- [ ] Add a z-score baseline and compare against Isolation Forest
- [ ] Calibrate confidence (reliability diagram) or rename it to a score
- [ ] Add tests for `anomaly.py` and `loader.py`
- [ ] GitHub Actions workflow running pytest on every push
