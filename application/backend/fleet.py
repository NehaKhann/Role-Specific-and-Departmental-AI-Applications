"""Bounded delivery planning on the website's synthetic three-stop fixture."""

from itertools import permutations, product
from typing import Annotated, Literal

from pydantic import BaseModel, Field, model_validator

from .analytics import DISTANCES, LOCATIONS, route_distance


class Vehicle(BaseModel):
    id: str = Field(pattern=r"^[A-Z0-9-]{1,16}$")
    capacity: int = Field(strict=True, ge=1, le=999)
    status: Literal["assigned", "available", "maintenance"]


class FleetRequest(BaseModel):
    demands: list[Annotated[int, Field(strict=True, ge=0, le=999)]] = Field(min_length=3, max_length=3)
    fleet: list[Vehicle] = Field(min_length=1, max_length=6)
    shift_minutes: int = Field(strict=True, ge=1, le=720)
    select: str | None = Field(default=None, max_length=45)

    @model_validator(mode="after")
    def unique_ids(self):
        if len({vehicle.id for vehicle in self.fleet}) != len(self.fleet):
            raise ValueError("Vehicle IDs must be unique.")
        return self


def exact_routes(demands, vehicles, shift):
    """Exhaustive assignment and stop order for this small fixed fixture."""
    stops = [i for i, demand in enumerate(demands) if i and demand]
    best = None
    for assignment in product(range(len(vehicles)), repeat=len(stops)):
        routes = []
        for index, vehicle in enumerate(vehicles):
            customers = [stop for stop, owner in zip(stops, assignment) if owner == index]
            if sum(demands[stop] for stop in customers) > vehicle.capacity:
                break
            route = min(([0, *order, 0] for order in permutations(customers)), key=route_distance)
            if travel_minutes(route) > shift:
                break
            routes.append(route)
        else:
            key = (sum(map(route_distance, routes)), sum(len(route) > 2 for route in routes))
            if best is None or key < best[0]:
                best = (key, routes)
    return best[1] if best is not None else None


def travel_minutes(route):
    return 2 * route_distance(route) + 5 * max(0, len(route) - 2)


def native_routes(demands, vehicles, shift):
    from ortools.constraint_solver import pywrapcp, routing_enums_pb2

    stops = [0, *(i for i, demand in enumerate(demands) if i and demand)]
    manager = pywrapcp.RoutingIndexManager(len(stops), len(vehicles), 0)
    model = pywrapcp.RoutingModel(manager)

    def distance(a, b):
        return DISTANCES[stops[manager.IndexToNode(a)]][stops[manager.IndexToNode(b)]]

    distance_callback = model.RegisterTransitCallback(distance)
    time_callback = model.RegisterTransitCallback(
        lambda a, b: 2 * distance(a, b) + (5 if manager.IndexToNode(a) else 0)
    )
    load_callback = model.RegisterUnaryTransitCallback(
        lambda a: demands[stops[manager.IndexToNode(a)]]
    )
    model.SetArcCostEvaluatorOfAllVehicles(distance_callback)
    model.AddDimensionWithVehicleCapacity(load_callback, 0, [v.capacity for v in vehicles], True, "Capacity")
    model.AddDimension(time_callback, 0, shift, True, "Shift")
    params = pywrapcp.DefaultRoutingSearchParameters()
    params.first_solution_strategy = routing_enums_pb2.FirstSolutionStrategy.PARALLEL_CHEAPEST_INSERTION
    params.time_limit.FromMilliseconds(200)
    solution = model.SolveWithParameters(params)
    if solution is None:
        return None
    routes = []
    for index in range(len(vehicles)):
        current = model.Start(index)
        route = [0]
        while not model.IsEnd(current):
            current = solution.Value(model.NextVar(current))
            route.append(stops[manager.IndexToNode(current)])
        routes.append(route)
    return routes


def scenario(label, demands, vehicles, shift):
    demand = sum(demands)
    capacity = sum(vehicle.capacity for vehicle in vehicles)
    base = {"id": label, "assigned_vehicles": len(vehicles), "capacity": capacity, "demand": demand,
            "capacity_utilisation": round(demand / capacity * 100, 2) if capacity else None}
    if not demand:
        return {**base, "status": "no_demand", "reason": "No deliveries required."}
    if demand > capacity:
        return {**base, "status": "infeasible", "reason": "Demand exceeds available capacity."}
    try:
        routes = native_routes(demands, vehicles, shift)
        engine = "ortools"
    except ImportError:
        routes = exact_routes(demands, vehicles, shift)
        engine = "enumeration"
    if routes is None:
        return {**base, "status": "no_solution", "engine": engine,
                "reason": "No route found under the vehicle and shift constraints."}
    served = sorted(stop for route in routes for stop in route[1:-1])
    expected = [i for i, value in enumerate(demands) if i and value]
    if served != expected or any(
        sum(demands[stop] for stop in route) > vehicle.capacity or travel_minutes(route) > shift
        for vehicle, route in zip(vehicles, routes)
    ):
        raise ValueError("Solver result violates delivery constraints.")
    trips = [
        {"vehicle": v.id, "capacity": v.capacity, "load": sum(demands[i] for i in route),
         "stops": [LOCATIONS[i]["name"] for i in route], "distance_km": route_distance(route),
         "minutes": travel_minutes(route)}
        for v, route in zip(vehicles, routes) if len(route) > 2
    ]
    return {**base, "status": "feasible", "engine": engine, "trips": trips,
            "vehicles_used": len(trips), "distance_km": sum(trip["distance_km"] for trip in trips)}


def compare_fleet(request):
    assigned = [v for v in request.fleet if v.status == "assigned"]
    spares = [v for v in request.fleet if v.status == "available"]
    candidates = [("Assigned fleet", assigned)]
    for spare in spares:
        candidates.append(("Add " + spare.id, [*assigned, spare]))
        candidates.extend(("Replace " + v.id + " with " + spare.id,
                           [spare if other.id == v.id else other for other in assigned])
                          for v in assigned)
    demands = [0, *request.demands]
    return [scenario(label, demands, vehicles, request.shift_minutes) for label, vehicles in candidates]
