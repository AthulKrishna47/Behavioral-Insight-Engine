# Behavioral Insight Engine

An explainable behavioral analytics system that discovers patterns, detects anomalies, generates evidence-backed insights, and assigns confidence scores from user behavioral data.

## Features

### Pattern Discovery
- Detects trends in:
  - Steps
  - Sleep Hours
  - Screen Time
  - Deep Work Hours
  - Exercise Minutes

### Anomaly Detection
- Uses **Isolation Forest** to identify unusual behavioral records.

### Insight Generation
- Generates human-readable explanations for detected anomalies and trends.

### Confidence Scoring
- Assigns confidence scores to detected patterns and anomalies.

### Evidence Sufficiency
- Abstains from generating insights when insufficient data is available.

---

## Tech Stack

- Python
- Pandas
- NumPy
- Scikit-Learn
- PyTest

---

## Project Structure

```text
Behavioral-Insight-Engine/
│
├── data/
│   └── Chronis_TaskA_Synthetic_Behavioral_Data_v2-2.csv
│
├── src/
│   ├── __init__.py
│   ├── loader.py
│   ├── preprocess.py
│   ├── features.py
│   ├── patterns.py
│   ├── anomaly.py
│   ├── evidence.py
│   ├── confidence.py
│   └── evidence_sufficiency.py
│
├── tests/
│   ├── test_confidence.py
│   ├── test_evidence.py
│   ├── test_patterns.py
│   └── test_evidence_sufficiency.py
│
├── app.py
├── requirements.txt
├── README.md
├── decisions.md
└── .gitignore
```

---

## Installation

Clone the repository:

```bash
git clone https://github.com/your-username/Behavioral-Insight-Engine.git
cd Behavioral-Insight-Engine
```

Install dependencies:

```bash
pip install -r requirements.txt
```

---

## Run the Project

```bash
python app.py
```

---
## Example Output

```text
============================================================
PATTERN DISCOVERY
============================================================

Insight: Deep work improved.

Confidence: 0.95

Evidence:
Average changed from 3.04 to 3.84

Percent Change: 26.66%

----------------------------------------

============================================================
ANOMALY DETECTION
============================================================

Date: 2026-01-20

Reason:
- reduced sleep (5.5 hours)
- high screen time (8.5 hours)
- low exercise (4 min)

Model Confidence: 0.80
```

---

## Run Tests

```bash
pytest
```

Expected Output:

```text
=========================
9 passed
=========================
```

---



## Engineering Decisions

Detailed design decisions are documented in:

```text
decisions.md
```

Topics covered:

- Rolling Averages
- Trend Detection
- Isolation Forest
- Confidence Scoring
- Evidence Sufficiency
- System Limitations

---

## Future Improvements

- Real-time behavioral monitoring
- Interactive dashboard
- Forecasting future behavioral trends
- Statistical confidence estimation
- Explainable AI enhancements

---
