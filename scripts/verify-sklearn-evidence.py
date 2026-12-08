from collections import Counter
from csv import DictReader
from math import isclose, sqrt
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1] / "demos"


def rows(directory, name):
    with (ROOT / directory / name).open(encoding="utf-8", newline="") as source:
        return list(DictReader(source))


forecast = "forecasting"
historical = rows(forecast, "05_historical_demand.csv")
prepared = rows(forecast, "06_prepared_dataset.csv")
predictions = rows(forecast, "07_prediction_results.csv")
assert (len(historical), len(prepared), len(predictions)) == (180, 173, 35)
assert [row["Date"] for row in predictions] == [row["Date"] for row in prepared[-35:]]
demand = [int(row["Demand"]) for row in historical]
actual = [float(row["Actual_Demand"]) for row in predictions]
assert actual == demand[-35:]
estimates = [
    [float(row["Predicted_Demand"]) for row in predictions],
    [demand[index - 7] for index in range(145, 180)],
    [sum(demand[index - 7:index]) / 7 for index in range(145, 180)],
]
for comparison, predicted in zip(rows(forecast, "08_model_comparison.csv"), estimates, strict=True):
    errors = [abs(a - p) for a, p in zip(actual, predicted, strict=True)]
    assert isclose(sum(errors) / len(errors), float(comparison["MAE"]), abs_tol=0.01)
    assert isclose(sqrt(sum(e**2 for e in errors) / len(errors)), float(comparison["RMSE"]), abs_tol=0.01)
future = rows(forecast, "09_future_forecast.csv")
assert len(future) == 7 and isclose(sum(float(row["Forecasted_Demand"]) for row in future), 576.19)
for scenario in rows(forecast, "10_inventory_scenarios.csv"):
    assert int(scenario["Recommended_Order"]) == max(0, int(scenario["Required_Stock"])
        - int(scenario["Current_Stock"]) - int(scenario["Incoming_Stock"]))

maintenance = "predictive-maintenance"
history = rows(maintenance, "04_historical_sensor_data.csv")
assert len(history) == 200 and all(row["Actual_Status"] == "Normal" for row in history)
predictions = rows(maintenance, "06_anomaly_predictions.csv")
pairs = Counter((row["Actual_Status"], row["Predicted_Status"]) for row in predictions)
tn, fp, fn, tp = (pairs[actual, predicted] for actual in ("Normal", "Abnormal")
                 for predicted in ("Normal", "Abnormal"))
assert (tn, fp, fn, tp) == (37, 3, 0, 10)
reported = {row["Metric"]: float(row["Value"]) for row in rows(maintenance, "07_model_performance.csv")}
computed = dict(zip(("Accuracy", "Precision", "Recall", "F1 Score"),
                    ((tn + tp) / 50, tp / (tp + fp), tp / (tp + fn), 2 * tp / (2 * tp + fp + fn))))
assert all(isclose(value, reported[name]) for name, value in computed.items())
alert_dates = [row["Date"] for row in rows(maintenance, "09_maintenance_alerts.csv")]
assert sorted(alert_dates) == sorted(row["Date"] for row in predictions if row["Predicted_Status"] == "Abnormal")
assert len(rows(maintenance, "10_live_monitoring_results.csv")) == 15
print("Verified three forecast error comparisons, seven-day total, four inventory scenarios, and maintenance predictions, metrics and alerts.")
