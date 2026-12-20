# Operations Research (250 Projects)

Linear and integer programming, routing, scheduling, supply chain design, queueing systems, discrete event simulation, column generation, Benders decomposition, stochastic programming, and robust optimization.

[Back to PatternMinds 1,000 Projects Home](../README.md)

## Difficulty Tiers

| Tier | Project IDs | Count | Focus | Catalog |
| :--- | :--- | :---: | :--- | :--- |
| **Easy** | `OR-001` to `OR-080` | 80 | Foundational concepts, clean implementations, first portfolio pieces | [Open easy.md](./easy.md) |
| **Intermediate** | `OR-081` to `OR-170` | 90 | Full modeling pipelines, estimation, backtesting, validation | [Open intermediate.md](./intermediate.md) |
| **Difficult** | `OR-171` to `OR-250` | 80 | Deep mathematical, probabilistic, statistical, and algorithmic problems | [Open difficult.md](./difficult.md) |

## How to Build a Standout Project in This Track

1. Pick one project matching your current skill tier and open its linked Kaggle or public dataset.
2. Create a clean repository with a clear problem statement, reproducible code, and visual diagnostics.
3. State your assumptions, validate out of sample, and document where the model breaks down.
4. Publish your notebook or codebase publicly and share a concise summary of what you learned.

## Sample Projects Preview

### Easy Samples

* `OR-001` **Classic Diet Optimization Linear Program with Sensitivity Report**: Formulate a minimum cost daily nutrition plan meeting calorie, protein, and vitamin constraints while interpreting shadow prices. ([Kaggle Nutrition Data](https://www.kaggle.com/datasets?search=food+nutrition+calories+macros))
* `OR-002` **Multi Product Manufacturing Mix Profit Maximizer**: Optimize weekly production quantities across shared machine hours and raw material limits using SciPy HiGHS. ([Kaggle DataCo Smart Supply Chain](https://www.kaggle.com/datasets/shashwatwork/dataco-smart-supply-chain-for-big-data-analysis))
* `OR-003` **Transportation Problem Warehouse to Store Cost Minimizer**: Minimize shipping cost from five supply depots to twenty retail stores while verifying total unimodularity integrality. ([Kaggle Brazilian E-Commerce by Olist](https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce))

### Intermediate Samples

* `OR-081` **Capacitated Vehicle Routing Problem CVRP MILP and Clarke Wright**: Formulate and solve CVRP with Miller Tucker Zemlin subtour constraints and benchmark against Clarke Wright savings plus 2 Opt. ([OR-Library Benchmark Datasets](http://people.brunel.ac.uk/~mastjjb/jeb/info.html))
* `OR-082` **Vehicle Routing Problem with Time Windows VRPTW Using OR Tools and ALNS**: Optimize multi vehicle delivery routes honoring strict customer time windows, service times, and capacities. ([OR-Library Benchmark Datasets](http://people.brunel.ac.uk/~mastjjb/jeb/info.html))
* `OR-083` **Pickup and Delivery Routing with Precedence and Pairing Constraints**: Route courier vans picking up parcels from sellers and delivering to buyers with paired vehicle and precedence enforcement. ([Kaggle NYC Yellow Taxi Trip Data](https://www.kaggle.com/datasets/elemento/nyc-yellow-taxi-trip-data))

### Difficult Samples

* `OR-171` **Column Generation and Branch and Price for One Dimensional Cutting Stock**: Implement Gilmore Gomory delayed column generation solving knapsack pricing subproblems and branching with Ryan Foster rules. ([OR-Library Benchmark Datasets](http://people.brunel.ac.uk/~mastjjb/jeb/info.html))
* `OR-172` **Branch and Price for Vehicle Routing Problem with Time Windows VRPTW**: Solve set partitioning master LPs paired with Elementary Shortest Path with Resource Constraints ESPPRC label setting pricing. ([OR-Library Benchmark Datasets](http://people.brunel.ac.uk/~mastjjb/jeb/info.html))
* `OR-173` **Branch and Cut for Symmetric Traveling Salesperson with Subtour and Comb Cuts**: Implement lazy subtour elimination via Gomory Hu min cut trees and blossom separation inside a Branch and Bound engine. ([OR-Library Benchmark Datasets](http://people.brunel.ac.uk/~mastjjb/jeb/info.html))
