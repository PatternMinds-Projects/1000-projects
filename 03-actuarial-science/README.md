# Actuarial Science (250 Projects)

Life contingencies, mortality forecasting, general insurance ratemaking, loss reserving, credibility theory, survival analysis, collective risk models, ruin theory, and optimal reinsurance.

[Back to PatternMinds 1,000 Projects Home](../README.md)

## Difficulty Tiers

| Tier | Project IDs | Count | Focus | Catalog |
| :--- | :--- | :---: | :--- | :--- |
| **Easy** | `AS-001` to `AS-080` | 80 | Foundational concepts, clean implementations, first portfolio pieces | [Open easy.md](./easy.md) |
| **Intermediate** | `AS-081` to `AS-170` | 90 | Full modeling pipelines, estimation, backtesting, validation | [Open intermediate.md](./intermediate.md) |
| **Difficult** | `AS-171` to `AS-250` | 80 | Deep mathematical, probabilistic, statistical, and algorithmic problems | [Open difficult.md](./difficult.md) |

## How to Build a Standout Project in This Track

1. Pick one project matching your current skill tier and open its linked Kaggle or public dataset.
2. Create a clean repository with a clear problem statement, reproducible code, and visual diagnostics.
3. State your assumptions, validate out of sample, and document where the model breaks down.
4. Publish your notebook or codebase publicly and share a concise summary of what you learned.

## Sample Projects Preview

### Easy Samples

* `AS-001` **Complete Life Table Builder from Mortality Rates**: Construct full life table columns lx, dx, qx, px, Lx, Tx, and complete life expectancy ex from raw age specific death rates. ([Human Mortality Database](https://www.mortality.org/))
* `AS-002` **Force of Mortality and Survival Function Visualizer**: Compute empirical hazard rates and survival functions across ages and sexes to observe infant mortality, accident hump, and senescence. ([Human Mortality Database](https://www.mortality.org/))
* `AS-003` **Whole Life and Term Assurance Present Value Calculator**: Compute actuarial present values and net level annual premiums for whole life, term, and pure endowment contracts. ([Human Mortality Database](https://www.mortality.org/))

### Intermediate Samples

* `AS-081` **Poisson GLM Motor Claim Frequency Pricing Engine**: Fit an exposure offset Poisson Generalized Linear Model on French motor claims with log link, deviance diagnostics, and relativity tables. ([Kaggle French Motor Claims freMTPL2freq](https://www.kaggle.com/datasets/floser/french-motor-claims-datasets-fremtpl2freq))
* `AS-082` **Gamma and Inverse Gaussian Claim Severity GLM Comparator**: Model positive insurance claim amounts using Gamma and Inverse Gaussian GLMs and evaluate tail calibration via QQ deviance residuals. ([Kaggle Medical Cost Personal Datasets](https://www.kaggle.com/datasets/mirichoi0218/insurance))
* `AS-083` **Tweedie Compound Poisson Gamma Pure Premium GLM**: Directly model zero heavy insurance pure premiums with a Tweedie GLM while profiling the variance power parameter p between 1 and 2. ([Kaggle French Motor Claims freMTPL2freq](https://www.kaggle.com/datasets/floser/french-motor-claims-datasets-fremtpl2freq))

### Difficult Samples

* `AS-171` **Cramér Lundberg Ruin Theory Integro Differential Equation Solver**: Solve the classical renewal integro differential equation for ultimate ruin probability exactly via Laplace transforms and numerical Volterra schemes. ([Kaggle Auto Insurance Claims Data](https://www.kaggle.com/datasets/buntyshah/auto-insurance-claims-data))
* `AS-172` **Gerber Shiu Expected Discounted Penalty Function Solver**: Compute joint distributions of time to ruin, surplus immediately before ruin, and deficit at ruin under Erlang and phase type claims. ([Kaggle Auto Insurance Claims Data](https://www.kaggle.com/datasets/buntyshah/auto-insurance-claims-data))
* `AS-173` **Sparre Andersen Renewal Risk Process with Erlang Interarrival Times**: Generalize classical Poisson ruin theory to Erlang(2) and phase type claim interarrival times and compute exact ruin curves. ([Kaggle Auto Insurance Claims Data](https://www.kaggle.com/datasets/buntyshah/auto-insurance-claims-data))
