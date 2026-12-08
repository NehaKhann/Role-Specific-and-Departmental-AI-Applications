# Independent predictive maintenance

Open the original notebook `SupplyChain_IQ_Predictive_Maintenance_ipyn.ipynb` in Colab and run its sections in order. It trains Isolation Forest on 200 synthetic normal conveyor records using temperature, vibration and current. The version, feature order, seed and model parameters are in `13_model_metadata.json`. Use the original sensor, confusion matrix and anomaly charts alongside the prediction and alert records.

The holdout has 37 true negatives, 3 false positives, zero false negatives and 10 true positives. Accuracy is 94%, precision 76.92%, recall 100%, and F1 86.96%. The separate monitoring simulation has 15 saved records. The synthetic test has no basis for predicting a failure date or remaining useful life. Inspection and sensor validation remain technician decisions.

The website retrains from the supplied CSV and stores its own synthetic predictions. The serialized model from the ZIP was excluded and was never loaded. From the repository root, run `python scripts/verify-sklearn-evidence.py` to reconcile exported results.
