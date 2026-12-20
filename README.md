# PatternMinds 1,000 Projects

A curated catalog of **1,000 distinct, practical, and mathematically rich portfolio projects** across four quantitative disciplines: **Quantitative Finance**, **Machine Learning**, **Actuarial Science**, and **Operations Research**.

Every single project is built for independent learners, students, researchers, and career switchers who want to develop real depth and publish standout public work without needing proprietary institutional data or internal enterprise systems.

## The Four Tracks (250 Projects Each)

| Track | IDs | Easy | Intermediate | Difficult | Total | Browse |
| :--- | :--- | :---: | :---: | :---: | :---: | :--- |
| **01. Quantitative Finance** | `QF-001` to `QF-250` | 80 | 90 | 80 | **250** | [Explore Track](./01-quantitative-finance/README.md) |
| **02. Machine Learning** | `ML-001` to `ML-250` | 80 | 90 | 80 | **250** | [Explore Track](./02-machine-learning/README.md) |
| **03. Actuarial Science** | `AS-001` to `AS-250` | 80 | 90 | 80 | **250** | [Explore Track](./03-actuarial-science/README.md) |
| **04. Operations Research** | `OR-001` to `OR-250` | 80 | 90 | 80 | **250** | [Explore Track](./04-operations-research/README.md) |
| **Total Catalog** | **1,000 Unique Projects** | **320** | **360** | **320** | **1,000** | [CSV](./data/projects.csv) / [JSON](./data/projects.json) |

## Difficulty Tiers Explained

* **Easy (80 per track, 320 total):** Approachable foundational problems designed to help you master core mechanics, write clean reproducible code, and publish your first portfolio repositories.
* **Intermediate (90 per track, 360 total):** Complete modeling, statistical estimation, backtesting, validation, and data pipeline challenges using real public datasets.
* **Difficult (80 per track, 320 total):** Deep mathematical, probabilistic, statistical, and algorithmic problems such as rough volatility, stochastic control, variational inference, causal discovery, Cramér Lundberg ruin theory, Branch and Price, and Stochastic Dual Dynamic Programming.

## How to Pick a Project and Use Dataset Links

1. **Choose your track and tier:** Start with an Easy project if you are learning the fundamentals, move to Intermediate for complete pipelines, and tackle Difficult projects when you want research grade portfolio pieces.
2. **Open the linked dataset:** Every project includes a verified link to a Kaggle dataset, a curated Kaggle dataset search query, or an established public repository such as FRED, Kenneth French Data Library, Human Mortality Database, CAS NAIC Schedule P, UCI, OpenML, MIPLIB, Stanford SNAP, or OR Library.
3. **Build in public:** Fork this repository or create a dedicated repo per project. Include a clear README explaining the mathematical formulation, data preparation, validation results, visual plots, and limitations.

## Machine Readable Master Catalog

Both complete datasets of all 1,000 projects are included for filtering, study trackers, and programmatic search:

* [`data/projects.csv`](./data/projects.csv)
* [`data/projects.json`](./data/projects.json)

Columns: `id`, `track`, `difficulty`, `title`, `problem_statement`, `key_methods`, `deliverable`, `dataset_name`, `dataset_url`.

## Repository Structure

```text
1000-projects/
├── README.md
├── 01-quantitative-finance/
│   ├── README.md
│   ├── easy.md
│   ├── intermediate.md
│   └── difficult.md
├── 02-machine-learning/
│   ├── README.md
│   ├── easy.md
│   ├── intermediate.md
│   └── difficult.md
├── 03-actuarial-science/
│   ├── README.md
│   ├── easy.md
│   ├── intermediate.md
│   └── difficult.md
├── 04-operations-research/
│   ├── README.md
│   ├── easy.md
│   ├── intermediate.md
│   └── difficult.md
├── data/
│   ├── projects.csv
│   └── projects.json
└── scripts/
    └── verify_catalog.py
```

## Maintained by PatternMinds Solutions

Curated for builders, quantitative thinkers, and self learners worldwide under [PatternMinds Projects](https://github.com/PatternMinds-Projects).
