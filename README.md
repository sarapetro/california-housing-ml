<div align="center">
  <img src="assets/portfolio-banner.svg" alt="California Housing — Can a Model Beat the Income Guess?" width="100%">
</div>

# Can a Model Beat the Income Guess?

**Beat the Baseline · California Housing · The geography of value and the limits of prediction**
[Notebook](notebook.ipynb) · [Project Poster](poster.pdf) · [Interactive Atlas](https://sarapetro.github.io/california-housing-ml/) · [Dataset](data/raw/california_housing.csv)

[![The geography of value: California's recorded housing values and a 43.3% reduction in test MAE](assets/california-atlas.svg)](assets/california-atlas.svg)

Income is a powerful starting point for estimating housing values. But California's geography, demographics and household characteristics tell a more complex story. This project asks how much of that complexity a nonlinear regression model can capture, and where its predictions still fall short.

**20,640 real 1990 census block groups. Eight features. Two baselines. One research question.** The target is each block group's recorded median house value, capped at $500,001, rather than the price of an individual house today.

## The finding

On the **4,128 held-out districts**, the tuned support vector regression (SVR) model reduces mean absolute error (MAE) by **43.30%** compared with the income-based baseline.

| Method | Test MAE | 95% bootstrap interval |
| --- | ---: | ---: |
| Income baseline | $64,506 | $62,774–$66,216 |
| Tuned SVR | **$36,574** | $35,230–$37,811 |
| Paired reduction | **$27,932** | $26,450–$29,335 |

### Additional evaluation metrics

| Method | RMSE | R² |
| --- | ---: | ---: |
| Training mean | $114,486 | -0.0002 |
| Income baseline | $85,347 | 0.4441 |
| Tuned SVR | $55,380 | 0.7660 |

The tuned SVR outperforms both baselines across all
three evaluation metrics, explaining 76.6% of the
target variance. MAE remains the primary metric.

The paired interval excludes zero, supporting improved performance on this evaluated sample. The test MAE is close to the cross-validation MAE of $36,615. Similar scores alone do not establish the absence of leakage or guarantee performance in new regions.

## The geography of value

The pixels above represent **712 occupied 0.2° latitude × longitude cells**, aggregated from all 20,640 records. Each color represents the median of the recorded block-group medians within that cell, not a model prediction. Numbered pins identify the three worst test predictions.

Training-set exploration revealed higher recorded values near coastal urban areas, especially San Francisco and Los Angeles. Income has the strongest individual linear correlation with house value (r = 0.69). Geographic features may be informative together even when their individual correlations are weak; the experiment does not isolate geography's contribution.

<div align="center">
  <img src="assets/geographical-house-values.png" alt="Geographical Distribution of House Values — training-set longitude and latitude scatterplot" width="75%">
  <p><em>Original notebook visualization: recorded median house values in the training districts (1990 census data), not predicted prices.</em></p>
</div>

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

## Where it struggles

The tuned model improves on the income baseline in every price band, yet substantial errors remain. Bands use training-set tercile thresholds applied to recorded test values.

| Recorded value | Test districts | Income MAE | SVR MAE |
| --- | ---: | ---: | ---: |
| Up to $141,400 | 1,378 | $56,275 | $24,221 |
| Above $141,400 through $230,700 | 1,398 | $40,574 | $29,240 |
| Above $230,700 | 1,352 | $97,640 | $56,747 |

**The higher-value band's SVR MAE is 2.34 times that of the lower-value band.**

### The three misses

| District row | Recorded | Predicted | Underestimate |
| --- | ---: | ---: | ---: |
| 12389 | $500,001* | $147,359 | $352,642 |
| 459 | $500,001* | $161,067 | $338,934 |
| 19542 | $450,000 | $137,862 | $312,138 |

\* Capped targets; their true uncapped values are unknown. The third district has only 22 residents. Unusual household characteristics and omitted local conditions offer hypotheses, not established causes.

## What can we conclude?

**Yes, for this evaluated sample.** The nonlinear SVR substantially improves prediction over an income-only baseline, but better predictive accuracy does not eliminate uncertainty. Its remaining errors in higher-value districts illustrate why overall MAE alone cannot describe reliability.

The 2,000 paired bootstrap resamples estimate test-sample uncertainty conditional on the fitted models. Spatial dependence can make a random split and row-wise bootstrap optimistic for geographic transfer. The intervals also omit training and tuning uncertainty. The historical data and target cap limit what these results can establish.

## Explore the work

The executed notebook contains the complete analysis: data contract, training-only exploration, preprocessing, baselines, model comparison, tuning, bootstrap intervals, residuals and failure cases.

The **California Housing Atlas** is a standalone interactive companion. Filter the real geographic grid by value, select individual pixels to inspect their medians and record counts, compare the five models, and explore test error by price band. Its map is descriptive and does not depict a statewide prediction-error surface.

## Run locally

```bash
git clone https://github.com/sarapetro/california-housing-ml.git
cd california-housing-ml
python -m pip install pandas numpy matplotlib seaborn scikit-learn joblib jupyterlab
jupyter lab notebook.ipynb
```

Choose **Run → Run All Cells**. The CSV is cached locally and the notebook uses a fixed seed. The SVR grid search may take several minutes.

To open the interactive Atlas:

```bash
python -m http.server 8000 --directory docs
```

Visit [http://localhost:8000](http://localhost:8000). The Atlas needs no external JavaScript libraries or network requests to display its data.

## Project structure

- `data/raw/` — cached California Housing dataset
- `notebook.ipynb` — complete executed analysis
- `best_model.joblib` — trained SVR pipeline
- `svr_tuning_results.csv` — hyperparameter tuning results
- `poster.pdf` — final project poster
- `assets/` — project visualizations
- `docs/` — interactive California Housing Atlas
- `README.md` — project documentation
## Team and sources

**Team A: Sara Petro · Elona Tarja · Sarita Koci**

[Assignment](https://evisp.github.io/ml-handbook/projects/beat-the-baseline/) · [scikit-learn dataset](https://scikit-learn.org/stable/modules/generated/sklearn.datasets.fetch_california_housing.html) · [Executed notebook](https://nbviewer.org/github/sarapetro/california-housing-ml/blob/main/notebook.ipynb)

The visualization is derived from the cached CSV; model results are from the saved notebook outputs. Dollar values are rounded for presentation.
