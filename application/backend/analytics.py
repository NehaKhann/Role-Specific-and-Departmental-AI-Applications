"""Forecasting, asset monitoring and route modelling."""

from functools import lru_cache
from itertools import permutations

import numpy as np
import pandas as pd


@lru_cache(maxsize=128)
def evaluate_forecast(history, horizon):
    """Direct horizon totals, with non-overlapping validation outcomes."""
    from sklearn.ensemble import HistGradientBoostingRegressor
    from sklearn.metrics import mean_absolute_error, root_mean_squared_error

    values = pd.Series(history, dtype=float)
    lag = values.shift(1)
    features = pd.DataFrame({
        "lag_1": lag,
        "lag_7": values.shift(7),
        "avg_7": lag.rolling(7).mean(),
        "avg_28": lag.rolling(28).mean(),
    })
    features.loc[len(values)] = [values.iloc[-1], values.iloc[-7],
                                 values.iloc[-7:].mean(), values.iloc[-28:].mean()]
    first_test = len(values) - 4 * horizon
    if first_test - horizon < 48:
        raise ValueError("Insufficient completed history for four chronological origins.")
    outputs = []
    for origin in [*range(first_test, len(values), horizon), len(values)]:
        training = range(28, origin - horizon + 1)
        targets = np.array([values.iloc[i:i+horizon].sum() for i in training])
        model = HistGradientBoostingRegressor(max_iter=80, max_leaf_nodes=7,
                                              min_samples_leaf=8, random_state=41)
        model.fit(features.iloc[list(training)], targets)
        baseline = float(features.loc[origin, "avg_28"] * horizon)
        prediction = max(0.0, float(model.predict(features.iloc[[origin]])[0]))
        actual = float(values.iloc[origin:origin+horizon].sum()) if origin < len(values) else None
        outputs.append({"origin": origin, "baseline": round(baseline, 2),
                        "ml": round(prediction, 2), "actual": actual})
    samples, current = outputs[:-1], outputs[-1]
    metrics = {method: round(mean_absolute_error([row["actual"] for row in samples],
                                                 [row[method] for row in samples]), 2)
               for method in ("baseline", "ml")}
    rmse = {method: round(root_mean_squared_error([row["actual"] for row in samples],
                                                  [row[method] for row in samples]), 2)
            for method in ("baseline", "ml")}
    preferred = min(metrics, key=metrics.get)
    return {"evaluation": samples, "forecast": current, "mae": metrics, "rmse": rmse,
            "preferred_by_mae": preferred, "horizon": horizon,
            "training_rule": "At each origin, all training targets finish before the forecast starts."}


@lru_cache(maxsize=16)
def equipment_score(rows):
    from sklearn.ensemble import IsolationForest

    frame = pd.DataFrame(rows, columns=["day", "vibration", "temperature", "load", "injected"])
    inputs = ["vibration", "temperature", "load"]
    model = IsolationForest(n_estimators=100, contamination=0.06, random_state=41, n_jobs=1)
    model.fit(frame.iloc[:45][inputs])
    test = frame.iloc[45:].copy()
    test["anomaly"] = (model.predict(test[inputs]) == -1)
    test["score"] = -model.decision_function(test[inputs])
    tp = int((test["anomaly"] & test["injected"].astype(bool)).sum())
    fp = int((test["anomaly"] & ~test["injected"].astype(bool)).sum())
    count = int(test["injected"].sum())
    current = test.iloc[-1]
    return {
        "risk": "Inspect" if current["anomaly"] else "Monitor",
        "recommendation": "Check sensor mounting, load and service history before scheduling an inspection."
        if current["anomaly"] else "Continue monitoring and follow the scheduled inspection plan.",
        "test": {"samples": len(test), "injected": count, "true_positive": tp,
                 "false_positive": fp, "precision": round(tp/(tp+fp), 3) if tp+fp else None,
                 "recall": round(tp/count, 3) if count else None},
        "readings": test.to_dict(orient="records"),
    }


LOCATIONS = (
    {"name": "Distribution centre", "x": 12, "y": 59},
    {"name": "North hub", "x": 31, "y": 23},
    {"name": "Harbour centre", "x": 75, "y": 64},
    {"name": "Service depot", "x": 48, "y": 82},
)
DISTANCES = ((0, 6, 9, 7), (6, 0, 8, 5), (9, 8, 0, 9), (7, 5, 9, 0))
DEMANDS = (0, 3, 2, 4)


def route_distance(route):
    return sum(DISTANCES[a][b] for a, b in zip(route, route[1:]))


def small_fixture_route(capacity, shift_minutes):
    """Exact fallback for this fixed one-vehicle, three-stop teaching fixture."""
    if capacity < sum(DEMANDS):
        return []
    candidates = [[0, *stops, 0] for stops in permutations(range(1, len(LOCATIONS)))]
    best = min(candidates, key=route_distance)
    minutes = 2 * route_distance(best) + 5 * (len(LOCATIONS) - 1)
    return best if minutes <= shift_minutes else []


@lru_cache(maxsize=64)
def solve_route(capacity, shift_minutes):
    baseline = [0, 1, 2, 3, 0]
    baseline_distance = route_distance(baseline)
    baseline_minutes = baseline_distance * 2 + 5 * (len(baseline) - 2)
    result = {"locations": LOCATIONS, "distance_matrix": DISTANCES, "demands": DEMANDS,
              "baseline": baseline, "baseline_km": baseline_distance,
              "baseline_minutes": baseline_minutes,
              "baseline_feasible": capacity >= sum(DEMANDS) and shift_minutes >= baseline_minutes}
    try:
        from ortools.constraint_solver import pywrapcp, routing_enums_pb2
    except ImportError:
        route = small_fixture_route(capacity, shift_minutes)
        return route_result(result, route, "enumeration", "OR-Tools native module unavailable.")

    manager = pywrapcp.RoutingIndexManager(len(LOCATIONS), 1, 0)
    routing = pywrapcp.RoutingModel(manager)
    distance_id = routing.RegisterTransitCallback(
        lambda a, b: DISTANCES[manager.IndexToNode(a)][manager.IndexToNode(b)]
    )
    time_id = routing.RegisterTransitCallback(
        lambda a, b: 2 * DISTANCES[manager.IndexToNode(a)][manager.IndexToNode(b)]
        + (5 if manager.IndexToNode(a) else 0)
    )
    load_id = routing.RegisterUnaryTransitCallback(lambda a: DEMANDS[manager.IndexToNode(a)])
    routing.SetArcCostEvaluatorOfAllVehicles(distance_id)
    routing.AddDimensionWithVehicleCapacity(load_id, 0, [capacity], True, "Capacity")
    routing.AddDimension(time_id, 0, shift_minutes, True, "Shift")
    params = pywrapcp.DefaultRoutingSearchParameters()
    params.first_solution_strategy = routing_enums_pb2.FirstSolutionStrategy.PATH_CHEAPEST_ARC
    params.time_limit.seconds = 1
    solution = routing.SolveWithParameters(params)
    if not solution:
        return route_result(result, [], "ortools", str(routing.status()))
    route = []
    node = routing.Start(0)
    while not routing.IsEnd(node):
        route.append(manager.IndexToNode(node))
        node = solution.Value(routing.NextVar(node))
    route.append(0)
    return route_result(result, route, "ortools", str(routing.status()))


def route_result(result, route, engine, detail):
    if not route:
        return {**result, "status": "no_solution", "route": [], "engine": engine, "detail": detail}
    distance = route_distance(route)
    return {**result, "status": "feasible", "route": route, "distance_km": distance,
            "minutes": distance * 2 + 5 * (len(route) - 2), "engine": engine, "detail": detail}
