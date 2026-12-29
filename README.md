[![Dhruv Agnihotri • IT audit, data analytics and applied machine learning](https://raw.githubusercontent.com/Dhruv-Anaylst/Dhruv-Anaylst/main/portfolio/cover.svg)](https://dhruvagnihotri.cv/projects/)

**[Explore 11 interactive projects](https://dhruvagnihotri.cv/projects/)** · [PDF casebook](https://github.com/Dhruv-Anaylst/Dhruv-Anaylst/blob/main/portfolio/Dhruv-Agnihotri-Projects.pdf) · [Résumé](https://dhruvagnihotri.cv/resume.pdf) · [LinkedIn](https://linkedin.com/in/dhruv-analyst)

I use Python and SQL to investigate discrepancies, test assumptions and explain which decisions the evidence supports. I have a BCA and I’m studying software engineering in an MCA program. I’m open to entry-level roles in IT audit, analytics and applied ML.

## Three places to start

| If you’re interested in | Start with | Inspect the evidence |
|---|---|---|
| Technology risk | [Why three matching totals conceal four payment errors](https://github.com/Dhruv-Anaylst/Cybersecurity-Audit-Portfolio) | [Reconciliation SQL](https://github.com/Dhruv-Anaylst/Cybersecurity-Audit-Portfolio/blob/main/14-Payment-Reconciliation/reconcile.sql) |
| Data analytics | [How sales rose 27.7% while contribution fell 32.8%](https://github.com/Dhruv-Anaylst/ecommerce-sql-analytics) | [Quarterly bridge](https://github.com/Dhruv-Anaylst/ecommerce-sql-analytics/blob/main/reports/tables/holiday_bridge.csv) |
| Applied ML | [Who gets one of 280 available calls](https://github.com/Dhruv-Anaylst/customer-churn-prediction) | [Capacity and recall](https://github.com/Dhruv-Anaylst/customer-churn-prediction/blob/main/reports/demo/capacity.csv) |

## A closer look at payment reconciliation

In a simulated payments audit, the platform, processor and ledger each reported six USD entries totaling **$301**. Checking individual movements uncovered a duplicate posting, a missing posting and two offsetting differences. I would hold sign-off until each exception has been traced and retested.

[![Ledger minus platform. Four differences of minus 5, plus 5, plus 18 and minus 18 dollars cancel out in the total.](https://raw.githubusercontent.com/Dhruv-Anaylst/Cybersecurity-Audit-Portfolio/main/14-Payment-Reconciliation/variance.svg)](https://github.com/Dhruv-Anaylst/Cybersecurity-Audit-Portfolio/tree/main/14-Payment-Reconciliation)

[Inspect the SQL](https://github.com/Dhruv-Anaylst/Cybersecurity-Audit-Portfolio/blob/main/14-Payment-Reconciliation/reconcile.sql) · [Trace individual payments](https://github.com/Dhruv-Anaylst/Cybersecurity-Audit-Portfolio/blob/main/14-Payment-Reconciliation/results.csv) · [Reproduce the analysis](https://github.com/Dhruv-Anaylst/Cybersecurity-Audit-Portfolio/blob/main/REVIEW.md)

## Security and assurance

The [audit portfolio](https://github.com/Dhruv-Anaylst/Cybersecurity-Audit-Portfolio) uses fictional records, repeatable tests and documented decisions. These are learning projects built with AI assistance.

| Question | Project | Technique |
|---|---|---|
| Why does a payment conflict remain after removing a grant? | [Entitlement graph](https://github.com/Dhruv-Anaylst/Cybersecurity-Audit-Portfolio/tree/main/09-Entitlement-Graph) | Nested permissions, entity scope and waiver reviews |
| Should a more accurate model go live? | [Model governance](https://github.com/Dhruv-Anaylst/Cybersecurity-Audit-Portfolio/tree/main/13-Model-Governance) | Paired predictions, urgent-case recall and staffing limits |
| Which service recovers last when systems share a crew? | [Resilience simulation](https://github.com/Dhruv-Anaylst/Cybersecurity-Audit-Portfolio/tree/main/11-Resilience-Simulation) | Dependency scheduling and sensitivity analysis |
| What evidence would justify closing a finding? | [Remediation retest](https://github.com/Dhruv-Anaylst/Cybersecurity-Audit-Portfolio/tree/main/12-Closure-Retest) | Release approvals, gateway logs and recovery drills |

[All 14 workstreams](https://github.com/Dhruv-Anaylst/Cybersecurity-Audit-Portfolio) · [Interactive downloads](https://github.com/Dhruv-Anaylst/Cybersecurity-Audit-Portfolio/releases/latest) · [Automated checks](https://github.com/Dhruv-Anaylst/Cybersecurity-Audit-Portfolio/actions/workflows/verify.yml)

## Data and machine learning

These six studies use synthetic data. Each repository includes the input or generator, analysis code, charts and automated tests. I use them to explore decisions a team could make under uncertainty.

| Study | What I found | Evidence |
|---|---|---|
| [Marketplace SQL](https://github.com/Dhruv-Anaylst/ecommerce-sql-analytics) | Holiday net sales rose 27.7% while contribution fell 32.8%. I traced the change through discounts, returns and costs. | [Contribution bridge](https://github.com/Dhruv-Anaylst/ecommerce-sql-analytics/blob/main/reports/figures/holiday_bridge.svg) |
| [Customer retention](https://github.com/Dhruv-Anaylst/customer-churn-prediction) | The highest-ranked 20% of accounts included 140 of 339 churners. A pilot would test whether calling them helps. | [Capacity curve](https://github.com/Dhruv-Anaylst/customer-churn-prediction/blob/main/reports/demo/campaign.png) |
| [Review classification](https://github.com/Dhruv-Anaylst/sentiment-analyzer-bert) | BERT made six more correct predictions than TF–IDF but misread 11 positive reviews as negative. | [Confusion matrices](https://github.com/Dhruv-Anaylst/sentiment-analyzer-bert/blob/main/reports/figures/confusion.png) |
| [Forecast evaluation](https://github.com/Dhruv-Anaylst/stock-forecasting-lstm) | ARIMA beat the last close in 11 of 20 blocks. Its average lead was too small to be convincing. | [Paired errors](https://github.com/Dhruv-Anaylst/stock-forecasting-lstm/blob/main/reports/figures/comparison.png) |
| [Movie recommendations](https://github.com/Dhruv-Anaylst/movie-recommender-app) | Replaying 195 viewers’ histories put audience similarity ahead of a hybrid on the ranking metric NDCG@5. | [Ranking comparison](https://github.com/Dhruv-Anaylst/movie-recommender-app/blob/main/reports/ranking.png) |
| [Retail margins](https://github.com/Dhruv-Anaylst/retail-sales-eda) | Every category improved, yet the overall margin fell 5.04 percentage points as sales shifted toward furniture. | [Sales mix](https://github.com/Dhruv-Anaylst/retail-sales-eda/blob/main/reports/figures/mix.png) |

## Model validation

Three classroom studies explore what can change a reported score. The [housing experiment](https://github.com/Dhruv-Anaylst/california_house_price_prediction_model) holds out entire geographic areas. The [loan label study](https://github.com/Dhruv-Anaylst/Loan_Prediction_Modell) measures the effect of missing credit history. The [heart dataset study](https://github.com/Dhruv-Anaylst/heart_disease_prediction) tracks duplicate rows and classification errors across thresholds.

## Applications

- **[Movie discovery](https://github.com/Dhruv-Anaylst/movie-recommender-app)** uses the same ranking engine in Streamlit, FastAPI and the offline evaluation. [Inspect the engine](https://github.com/Dhruv-Anaylst/movie-recommender-app/blob/main/src/recommender.py) or [review the interface tests](https://github.com/Dhruv-Anaylst/movie-recommender-app/blob/main/tests/test_interfaces.py).
- **[Hari Om Construction](https://hariomconstruction.in/)** is a live company website with a public project gallery and a separate office workspace. [Review the architecture](https://github.com/Dhruv-Anaylst/Hari_Om_Construction) and [offline website tests](https://github.com/Dhruv-Anaylst/Hari_Om_Construction/blob/main/.github/tests/test_site.py).

[Download the project casebook](https://raw.githubusercontent.com/Dhruv-Anaylst/Dhruv-Anaylst/main/portfolio/Dhruv-Agnihotri-Projects.pdf) · [Connect on LinkedIn](https://linkedin.com/in/dhruv-analyst)
