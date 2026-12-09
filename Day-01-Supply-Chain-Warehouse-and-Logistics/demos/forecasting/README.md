# Independent demand forecasting

Open the original SupplyChain IQ notebook in Colab and execute its sections in order. Its saved output uses 180 synthetic records, shifted lag and rolling features, a chronological split, a Random Forest and two naive baselines. The notebook records the implementation and environment. The PNG and CSV exports retain their original names and content.

On 35 one-day-ahead holdout records, Mean Absolute Error and Root Mean Squared Error were 5.66 and 7.16 for Random Forest, 6.11 and 7.40 for Seasonal Naive, and 8.65 and 10.34 for the seven-day moving average. This ranking applies to this fixture. Evaluate baselines again for each new dataset.

The recursive seven-day forecast totals 576.19 units. Round up to 577, add 50 safety stock and subtract 350 on hand and zero inbound to produce a 277-unit draft. Recursive forecasts can accumulate errors. The website uses a separate historical-average inventory policy. Use the holdout chart and future forecast chart to discuss that distinction.

From the repository root, run `python scripts/verify-sklearn-evidence.py` to reconcile exports without fitting or loading a model.
