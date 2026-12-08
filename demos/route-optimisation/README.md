# Independent CVRP in Google Colab

The [original notebook with saved execution outputs](SupplyChain_IQ_Route_Optimization.ipynb) uses native Google OR-Tools in Colab. Colab hosts the Python runtime. OR-Tools solves the mathematical constraints without model training. Run `node verify-evidence.cjs` to reconcile saved outputs and CSV values without executing the notebook or installing packages.

## Geometry, demand and capacity

- [Customer coordinates and demand](08_customer_dataset.csv) and [recorded delivery-network plot](01_delivery_network.png). A central warehouse serves six customers requiring 27 crates.
- [Distance matrix](02_distance_matrix.csv) and [recorded heatmap](02_distance_matrix_heatmap.png). The matrix contains straight-line distances in synthetic kilometres.
- [Fleet availability input](07_fleet_dataset.csv). V005 is in maintenance and ineligible for recovery.
- [Manual and optimised route chart](03_manual_vs_optimized_routes.png), [performance chart](04_optimization_performance.png), [capacity recovery results](05_delivery_recovery_results.csv), and [alternative comparison chart](06_dynamic_fleet_comparison.png) with [tabular results](06_dynamic_fleet_results.csv).

| Step | Vehicle loads | Distance | Evidence |
|---|---|---:|---|
| Geographical grouping | 11 and 16 crates with 15 each available | — | Notebook rejects the one-crate overload. |
| Manual reassignment | 13 and 14 crates | 45.17 km | Illustrative feasible manual plan with longer cross-group legs. |
| Native OR-Tools plan | 14 and 13 crates | 36.20 km | Both routes start and end at the warehouse and serve every customer once. |
| Reduction | Same demand and capacity | 8.97 km | Notebook reports 19.85% using its unrounded calculation. |

```mermaid
flowchart LR
  A["Warehouse, six stops and crate demand"] --> B["Straight-line distance matrix"]
  A --> C["Manual grouping: 11 / 16"]
  C --> D["Overload check: 16 exceeds 15"]
  D --> E["Manual reassignment: 13 / 14, 45.17 km"]
  B --> F["OR-Tools CVRP: capacity and full customer coverage"]
  F --> G["Feasible solver result: 14 / 13, 36.20 km"]
  E --> H["Compare equal service and synthetic distance"]
  G --> H
```

## Recovery and management decision

```mermaid
flowchart LR
  A["27 crates requested"] --> B{"Assigned capacity 26"}
  B --> C["Capacity shortfall: 1 crate"]
  C --> D["Exclude maintenance and list available spares"]
  D --> E["Add V003 or V004: 3 vehicles, 31.32 km"]
  D --> F["Replace V001 or V002 with V004: 2 vehicles, 36.20 km"]
  E --> G["Compare distance, deployment and utilisation"]
  F --> G
  G --> H["Manager chooses a proposed plan"]
```

Adding V003 uses 69.23% of available capacity. Adding V004 uses 65.85%. The replacement alternatives use 96.43%. The shortest observed option uses three vehicles, while the fewest-vehicles option uses two. The saved notebook used a bounded search and did not establish a global optimum. This analysis excludes real road, loading, driver and scheduling details, full multi-trip operations and cash or fuel savings. The custom website uses its own three-stop fixture and verification results.
