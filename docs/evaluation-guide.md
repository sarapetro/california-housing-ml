# Evaluation and reproducibility guide

This guide reorganizes previously published project documentation so the comparison metrics and model-selection protocol can be consulted together. No results have been recalculated.

**Team A: Sara Petro · Elona Tarja · Sarita Koci**

[Project overview](../README.md) · [Executed notebook](../notebook.ipynb) · [Dataset](../data/raw/california_housing.csv)

## Before running the notebook

From the repository root, run `python scripts/validate_cached_dataset.py` to check the cached CSV schema, row count, finite numeric fields and capped targets. The check does not establish the absence of leakage or reproduce the trained model.

## Why two baselines and two models?

All five approaches use the same five cross-validation folds of the 16,512 training districts. Lower MAE is better.

| Approach | Purpose | CV MAE |
| --- | --- | ---: |
| Training mean | Predict a constant training-set average. | $91,391 |
| Income baseline | Predict the mean value of one of ten income groups. | $63,853 |
| Linear regression | Use all eight features in a linear model. | $52,906 |
| Default SVR | Capture nonlinear relationships with an RBF kernel. | $39,512 |
| Tuned SVR | Select C = 10, gamma = 0.5, epsilon = 0.05 using training CV. | **$36,615** |

Ridge regression barely improved linear regression ($52,902 vs. $52,906). The larger improvement was associated with the nonlinear model rather than regularization alone.

The 80/20 random split uses seed 42. Exploratory analysis and model selection take place on training data; the baselines and SVR scaling are fitted inside each training fold. The selected model is refit on the training set and evaluated on the held-out set. Capped observations remain in the analysis.

## Additional held-out evaluation metrics

| Method | RMSE | R² |
| --- | ---: | ---: |
| Training mean | $114,486 | -0.0002 |
| Income baseline | $85,347 | 0.4441 |
| Tuned SVR | $55,380 | 0.7660 |

The tuned SVR outperforms both baselines across all
three evaluation metrics, explaining 76.6% of the
target variance. MAE remains the primary metric.

## Source history

- The model-selection and comparison text is preserved from [Elona's original documentation commit](https://github.com/sarapetro/california-housing-ml/commit/4bb178bafb7ab123136f822421e0b441fefbc327).
- The additional evaluation metrics and interpretation are preserved from [Sara's final documentation commit](https://github.com/sarapetro/california-housing-ml/commit/4fe7981a8a5ea355b8b2faecb3d3f711d8a9b79a).
- The full team is credited above; these commit links identify the provenance of the transferred text, not exclusive ownership of the underlying research.
