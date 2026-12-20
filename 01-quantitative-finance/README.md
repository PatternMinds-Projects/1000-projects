# Quantitative Finance (250 Projects)

Mathematical finance, asset pricing, volatility modeling, statistical arbitrage, stochastic control, derivatives pricing, and personal portfolio engineering using open market datasets.

[Back to PatternMinds 1,000 Projects Home](../README.md)

## Difficulty Tiers

| Tier | Project IDs | Count | Focus | Catalog |
| :--- | :--- | :---: | :--- | :--- |
| **Easy** | `QF-001` to `QF-080` | 80 | Foundational concepts, clean implementations, first portfolio pieces | [Open easy.md](./easy.md) |
| **Intermediate** | `QF-081` to `QF-170` | 90 | Full modeling pipelines, estimation, backtesting, validation | [Open intermediate.md](./intermediate.md) |
| **Difficult** | `QF-171` to `QF-250` | 80 | Deep mathematical, probabilistic, statistical, and algorithmic problems | [Open difficult.md](./difficult.md) |

## How to Build a Standout Project in This Track

1. Pick one project matching your current skill tier and open its linked Kaggle or public dataset.
2. Create a clean repository with a clear problem statement, reproducible code, and visual diagnostics.
3. State your assumptions, validate out of sample, and document where the model breaks down.
4. Publish your notebook or codebase publicly and share a concise summary of what you learned.

## Sample Projects Preview

### Easy Samples

* `QF-001` **Daily Log Return and Simple Return Comparator**: Compare arithmetic and logarithmic return series across large cap equities and quantify how compounding divergence grows with volatility. ([Kaggle S&P 500 Stock Data](https://www.kaggle.com/datasets/camnugent/sandp500))
* `QF-002` **Rolling Annualized Volatility Tracker**: Compute and visualize rolling 20, 60, and 252 day annualized equity volatility to spot calm and turbulent market regimes. ([Kaggle S&P 500 Stock Data](https://www.kaggle.com/datasets/camnugent/sandp500))
* `QF-003` **Maximum Drawdown and Recovery Duration Analyzer**: Measure peak to trough drawdowns, underwater equity curves, and time to recovery for individual stocks and equal weight baskets. ([Kaggle Huge US Stock Market Dataset](https://www.kaggle.com/datasets/borismarjanovic/price-volume-data-for-all-us-stocks-etfs))

### Intermediate Samples

* `QF-081` **Markowitz Efficient Frontier with Transaction Costs and Turnover Limits**: Solve convex mean variance portfolio optimization incorporating linear and quadratic trading costs plus maximum weight constraints. ([Kaggle S&P 500 Stock Data](https://www.kaggle.com/datasets/camnugent/sandp500))
* `QF-082` **Ledoit Wolf Covariance Shrinkage Portfolio Backtester**: Compare sample covariance, diagonal shrinkage, and constant correlation Ledoit Wolf shrinkage in out of sample minimum variance portfolios. ([Kaggle S&P 500 Stock Data](https://www.kaggle.com/datasets/camnugent/sandp500))
* `QF-083` **Black Litterman Asset Allocation Engine**: Implement the Black Litterman model blending equilibrium implied returns with quantitative investor views and confidence matrices. ([Yahoo Finance Market Data](https://finance.yahoo.com/))

### Difficult Samples

* `QF-171` **Heston Stochastic Volatility Characteristic Function Pricer and Calibrator**: Implement the Heston semi analytical pricing formula via Gil Pelaez Fourier inversion and calibrate parameters to option smiles. ([Kaggle Options Volatility](https://www.kaggle.com/datasets?search=options+chain+implied+volatility))
* `QF-172` **Carr Madan Fast Fourier Transform Option Pricing Engine**: Price an entire strike grid simultaneously under Heston and Variance Gamma dynamics using damped Carr Madan FFT. ([Kaggle Options Chain](https://www.kaggle.com/datasets?search=options+pricing+strikes))
* `QF-173` **COS Method Fourier Cosine Expansion Derivative Pricer**: Implement Fang and Oosterlee COS method to price European and Bermudan options with exponential convergence. ([Kaggle Options Pricing](https://www.kaggle.com/datasets?search=stock+options+chain))
