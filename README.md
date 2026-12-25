# Taxi Fare Prediction

Predicts the total price of a taxi trip.

<!-- demo:start -->
[![Watch the demo of Taxi Fare Prediction](./demo-thumbnail.jpg)](https://drive.google.com/file/d/1l8xRo4qv-KwVcuvV40alph_thF0X39v7/view)

**[Watch the video on Google Drive](https://drive.google.com/file/d/1l8xRo4qv-KwVcuvV40alph_thF0X39v7/view)** (3:07, AI voice) · [Architecture](./ARCHITECTURE.md) · [Narration script](./DEMO_SCRIPT.md)

**Status:** Completed - baseline live tested
<!-- demo:end -->

## The problem

A taxi price depends on distance, time, place and extras. This course competition asks for a model that learns it from past trips.

## What it does

- 10,000 past trips
- Two full notebooks
- Short baseline script
- Five-fold cross-validation

## How it works

```mermaid
flowchart LR
    n00["Trips<br/>Distance, time, place"]
    n10["Features<br/>Hour, weekday, minutes"]
    n20["Models<br/>Linear and tree based"]
    n30["Price<br/>With average error"]
    n00 --> n10
    n10 --> n20
    n20 --> n30
```

## Components

| Part | Where | What it does |
|---|---|---|
| Notebook | `ASSIGNMENT_1/taxi_fare_prediction.ipynb` | Full analysis |
| Kaggle notebook | `ASSIGNMENT_1/kaggle_best_notebook.ipynb` | Version for Kaggle |
| Baseline | `baseline.py` | Quick check in one script |

## Design decisions

- Always compare with a simple guess first
- Cross-validation gives a fair score

## Run it

```
pip install pandas scikit-learn
python baseline.py
```

## Built with

Python, pandas, scikit-learn, XGBoost

## Known limits

- The notebooks have no saved results
- The baseline is not tuned

## Not in this repository

- The competition data and task sheet: get them from Kaggle
