# Prophet financial forecasting experiment

This standalone Google Colab exercise shows how a finance team could use revenue forecasts to prepare budgets, plan spending and investigate cash-flow deviations. Prophet is an open-source time-series library originally developed at Facebook, now Meta. It was chosen to model growth and yearly seasonality. FinGuard’s working website uses a separate linear trend model. [Official Prophet documentation](https://meta.github.io/prophet/)

## Open and run

1. Open the [original executed notebook](../../../notebooks/FinGuard_AI_Financial_Forecasting.ipynb). The saved outputs are the evidence for slides 172–173.
2. In [Google Colab](https://colab.research.google.com/), use **File → Upload notebook** and choose a local copy of the notebook. Alternatively, use the [GitHub opening link](https://colab.research.google.com/github/NehaKhann/Role-Specific-and-Departmental-AI-Applications/blob/main/Day-04-Finance-Legal-and-Compliance/notebooks/FinGuard_AI_Financial_Forecasting.ipynb). GitHub access to the private repository and separate Colab authorisation are required. If the direct link fails, use **File → Open notebook → GitHub → Include private repos** or upload the file manually. An authenticated Colab session was not tested during the presentation update. [Colab upload instructions](https://research.google.com/colaboratory/faq.html)
3. Run cells in order. The first cell installs Prophet in Colab. The notebook also imports pandas, NumPy, Matplotlib and scikit-learn. For a separate local Python environment, the equivalent setup is `python -m pip install prophet pandas numpy matplotlib scikit-learn jupyter` followed by `jupyter notebook`. The supplied notebook does not pin a package lock. Version changes and uncertainty sampling may alter results on a rerun.

## Data and model

All monetary data are synthetic. Month zero begins at MYR 100,000 before seasonality and noise. Month index adds MYR 2,500 per month. A sine wave adds yearly variation with MYR 15,000 amplitude. Normal noise uses a MYR 5,000 standard deviation and NumPy seed 42. The final dataset spans 60 months from January 2021 to December 2025.

The initial 36-month exercise used 24 training months. Its reported seasonality warning and automatic reduction in candidate changepoints motivated extending the training window to 48 months. The supplied evidence includes the initial chart, but no raw warning log. The final fit sets yearly Fourier order 3, disables daily and weekly terms, and sets `n_changepoints=10`. These are candidate locations for changes in growth, without a requirement that ten actual changes occur. The original revised notebook chart retains a stale 2023–2025 title. The executed table and axis span 2021–2025. The slide crops the stale title and labels the saved plot accurately.

## Historical evaluation

Train on 2021–2024 and evaluate on 12 withheld months in 2025. Seasonal Naive uses revenue from the matching calendar month one year earlier. Mean absolute error (MAE) is the average size of a miss. Root mean squared error (RMSE) takes the square root of mean squared error, giving large misses greater weight. Both are reported in MYR.

| Model | MAE | RMSE |
|---|---:|---:|
| Seasonal Naive | 31,902.47 | 32,150.64 |
| Prophet | 3,641.57 | 3,951.19 |

The recorded reductions were approximately 88.59% and 87.71%. The synthetic data deliberately include growth and yearly variation. Seasonal Naive repeats the previous year without adjusting for growth. This experiment does not establish that Prophet will win on other datasets.

## Forecast and crisis scenario

After evaluation, refit on all 60 months and forecast three unseen months beyond December 2025. No known actuals were available in the dataset. The default 80% model-based intervals are lower and upper estimates under the model’s assumptions and do not guarantee coverage. [Prophet uncertainty intervals](https://meta.github.io/prophet/docs/uncertainty_intervals.html)

| Month | Predicted revenue (MYR) | Lower | Upper |
|---|---:|---:|---:|
| January 2026 | 248,982.53 | 243,989.74 | 254,047.47 |
| February 2026 | 256,677.85 | 251,848.90 | 261,579.56 |
| March 2026 | 265,608.37 | 260,798.99 | 270,645.59 |

The hypothetical loss of a major customer reduces January revenue by 30%. Predicted revenue × 70% = MYR 174,287.77. Predicted revenue − simulated revenue = MYR 74,694.76. The simulation is below MYR 243,989.74, so the Python rule prints “WARNING: Revenue below expected range!” and asks finance to review budget and cash flow. Prophet supplies the estimate; the explicit comparison supplies the warning. Finance managers would investigate before changing commitments.

There was no actual loss, deployed notification, automatic budget change or demonstrated real-world financial accuracy. Models depend on historical quality and may not anticipate a new disruption.

## Archived screenshots

- [01 Initial 36-month chart](screenshots/01_initial_2023_2025_chart.png), [02 all holdout predictions](screenshots/02_holdout_predictions.png), [03 holdout plot](screenshots/03_holdout_chart.png), [04 model comparison](screenshots/04_model_comparison.png)
- [05 raw forecast](screenshots/05_raw_future_forecast.png), [06 formatted forecast](screenshots/06_formatted_future_forecast.png), [07 forecast chart](screenshots/07_future_forecast_chart.png), [08 crisis output](screenshots/08_crisis_simulation.png)

The original evidence index identifies screenshots 02–04 for slide 172 and 06–08 for slide 173. Screenshot 01 illustrates the earlier 36-month trial. Screenshot 05 shows the raw table for the final experiment.
