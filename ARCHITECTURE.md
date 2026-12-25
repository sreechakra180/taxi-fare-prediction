# Architecture: Taxi Fare Prediction

## Overview

A taxi price depends on distance, time, place and extras. This course competition asks for a model that learns it from past trips. Predicts the total price of a taxi trip.

## Diagram

```mermaid
flowchart LR
  n0["Trips<br/><small>Distance, time, place</small>"]
  n1["Features<br/><small>Hour, weekday, minutes</small>"]
  n2["Models<br/><small>Linear and tree based</small>"]
  n3["Price<br/><small>With average error</small>"]
  n0 --> n1
  n1 --> n2
  n2 --> n3
```

## Components

| Component | Location | Responsibility |
|---|---|---|
| Notebook | `ASSIGNMENT_1/taxi_fare_prediction.ipynb` | Full analysis |
| Kaggle notebook | `ASSIGNMENT_1/kaggle_best_notebook.ipynb` | Version for Kaggle |
| Baseline | `baseline.py` | Quick check in one script |

## Data flow

1. Load the trips
2. Build time features
3. Fill missing values
4. Compare models with cross-validation

## Key design decisions

- Always compare with a simple guess first
- Cross-validation gives a fair score

## Limitations and current status

**Status:** Completed - baseline live tested

- The notebooks have no saved results
- The baseline is not tuned
