"""Bounded delivery planning for selected synthetic orders."""

from itertools import permutations, product
from math import hypot
from typing import Annotated, Literal

from pydantic import BaseModel, Field, model_validator

from .analytics import DISTANCES, LOCATIONS


class Vehicle(BaseModel):
    id: str = Field(pattern=r"^[A-Z0-9-]{1,16}$")
    capacity: int = Field(strict=True, ge=1, le=999)
    status: Literal["assigned", "available", "maintenance"]


class DeliveryOrder(BaseModel):
    id: str = Field(pattern=r"^[A-Z0-9-]{1,16}$")
    name: str = Field(min_length=1, max_length=45, pattern=r"\S")
    x: int = Field(ge=0, le=100, strict=True)
    y: int = Field(ge=0, le=100, strict=True)
    demand: int = Field(ge=0, le=999, strict=True)
    selected: bool = Field(strict=True)


class FleetRequest(BaseModel):
    demands: list[Annotated[int, Field(strict=True, ge=0, le=999)]] = Field(
        default_factory=lambda: [3, 2, 4], min_length=3, max_length=3)
    orders: list[DeliveryOrder] | None = Field(default=None, max_length=4)
    fleet: list[Vehicle] = Field(min_length=1, max_length=6)
    shift_minutes: int = Field(strict=True, ge=1, le=720)
    select: str | None = Field(default=None, max_length=45)

    @model_validator(mode="after")
    def unique_ids(self):
        if len({vehicle.id for vehicle in self.fleet}) != len(self.fleet):
            raise ValueError("Vehicle IDs must be unique.")
        if self.orders is not None and len({order.id for order in self.orders}) != len(self.orders):
            raise ValueError("Delivery order IDs must be unique.")
        return self


def route_distance(route, matrix):
    return sum(matrix[a][b] for a, b in zip(route, route[1:]))


def exact_routes(demands, vehicles, shift, matrix):
    """Exhaustive assignment and stop order for this small set of orders."""
    stops = [i for i, demand in enumerate(demands) if i and demand]
    best = None
    for assignment in product(range(len(vehicles)), repeat=len(stops)):
        routes = []
        for index, vehicle in enumerate(vehicles):
            customers = [stop for stop, owner in zip(stops, assignment) if owner == index]
            if sum(demands[stop] for stop in customers) > vehicle.capacity:
                break
            route = min(([0, *order, 0] for order in permutations(customers)), key=lambda candidate: route_distance(candidate, matrix))
            if travel_minutes(route, matrix) > shift:
                break
            routes.append(route)
        else:
            key = (sum(route_distance(route, matrix) for route in routes), sum(len(route) > 2 for route in routes))
            if best is None or key < best[0]:
                best = (key, routes)
    return best[1] if best is not None else None


def travel_minutes(route, matrix):
    return 2 * route_distance(route, matrix) + 5 * max(0, len(route) - 2)


def native_routes(demands, vehicles, shift, matrix):
    from ortools.constraint_solver import pywrapcp, routing_enums_pb2

    stops = [0, *(i for i, demand in enumerate(demands) if i and demand)]
    manager = pywrapcp.RoutingIndexManager(len(stops), len(vehicles), 0)
    model = pywrapcp.RoutingModel(manager)

    def distance(a, b):
        return matrix[stops[manager.IndexToNode(a)]][stops[manager.IndexToNode(b)]]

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


def scenario(label, demands, vehicles, shift, matrix, locations):
    demand = sum(demands)
    capacity = sum(vehicle.capacity for vehicle in vehicles)
    base = {"id": label, "assigned_vehicles": len(vehicles), "capacity": capacity, "demand": demand, "unassigned_demand": demand,
            "capacity_utilisation": round(demand / capacity * 100, 2) if capacity else None}
    if not demand:
        return {**base, "status": "no_demand", "reason": "No deliveries required."}
    if demand > capacity:
        return {**base, "status": "infeasible", "reason": "Demand exceeds available capacity."}
    try:
        routes = native_routes(demands, vehicles, shift, matrix)
        engine = "ortools"
    except ImportError:
        routes = exact_routes(demands, vehicles, shift, matrix)
        engine = "enumeration"
    if routes is None:
        return {**base, "status": "no_solution", "engine": engine,
                "reason": "No route found under the vehicle and shift constraints."}
    served = sorted(stop for route in routes for stop in route[1:-1])
    expected = [i for i, value in enumerate(demands) if i and value]
    if served != expected or any(
        sum(demands[stop] for stop in route) > vehicle.capacity or travel_minutes(route, matrix) > shift
        for vehicle, route in zip(vehicles, routes)
    ):
        raise ValueError("Solver result violates delivery constraints.")
    trips = [
        {"vehicle": v.id, "capacity": v.capacity, "load": sum(demands[i] for i in route),
         "stops": [locations[i]["name"] for i in route], "distance_km": route_distance(route, matrix),
         "minutes": travel_minutes(route, matrix)}
        for v, route in zip(vehicles, routes) if len(route) > 2
    ]
    return {**base, "status": "feasible", "unassigned_demand": 0, "engine": engine, "trips": trips,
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
    locations = LOCATIONS
    matrix = DISTANCES
    demands = [0, *request.demands]
    if request.orders is not None:
        orders = [order for order in request.orders if order.selected]
        locations = [LOCATIONS[0], *(order.model_dump() for order in orders)]
        demands = [0, *(order.demand for order in orders)]
        coordinates = [(loc["x"], loc["y"]) for loc in locations]
        if coordinates != [(loc["x"], loc["y"]) for loc in LOCATIONS]:
            matrix = [[round(hypot(x - xx, y - yy) / 7) for xx, yy in coordinates]
                      for x, y in coordinates]
    return [scenario(label, demands, vehicles, request.shift_minutes, matrix, locations)
            for label, vehicles in candidates]
