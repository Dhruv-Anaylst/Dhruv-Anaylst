[![Dhruv Agnihotri • IT audit, data analytics and applied machine learning](https://raw.githubusercontent.com/Dhruv-Anaylst/Dhruv-Anaylst/main/portfolio/cover.svg)](https://dhruvagnihotri.cv/projects/)

**[Explore 11 interactive projects](https://dhruvagnihotri.cv/projects/)** · [Résumé](https://dhruvagnihotri.cv/resume.pdf) · [LinkedIn](https://linkedin.com/in/dhruv-analyst) · [Project casebook (PDF)](https://github.com/Dhruv-Anaylst/Dhruv-Anaylst/blob/main/portfolio/Dhruv-Agnihotri-Projects.pdf)

I use **Python and SQL** to investigate payment discrepancies, measure model errors and build tools for reviewing data. I have a BCA and I’m pursuing an MCA in Software Engineering. I’m open to entry-level roles in IT audit, data analytics and applied machine learning.

## How can a ledger balance with four errors?

In a [simulated payments audit](https://github.com/Dhruv-Anaylst/Cybersecurity-Audit-Portfolio), the platform, processor and ledger each reported six entries totaling **$301**. I matched individual movements and found two pairs of errors that canceled each other out.

[![Four USD differences of −5, +5, +18 and −18 sum to zero. Absolute differences total $46.](https://raw.githubusercontent.com/Dhruv-Anaylst/Dhruv-Anaylst/main/portfolio/settlement.svg)](https://github.com/Dhruv-Anaylst/Cybersecurity-Audit-Portfolio/tree/main/insights)

I would hold sign-off and trace the source records. The $46 measures posting discrepancies. I’d need settlement records to determine whether any money was lost.

[Compare the controls](https://github.com/Dhruv-Anaylst/Cybersecurity-Audit-Portfolio/tree/main/insights) · [Read the SQL](https://github.com/Dhruv-Anaylst/Cybersecurity-Audit-Portfolio/blob/main/14-Payment-Reconciliation/reconcile.sql) · [Download the audit files](https://github.com/Dhruv-Anaylst/Cybersecurity-Audit-Portfolio/archive/refs/heads/main.zip)

## Data and business decisions

| Study | Finding from simulated data | Follow-up |
| --- | --- | --- |
| [Marketplace SQL](https://github.com/Dhruv-Anaylst/ecommerce-sql-analytics) | Holiday sales rose 27.7% while contribution fell 32.8%. | [Contribution per order](https://github.com/Dhruv-Anaylst/ecommerce-sql-analytics/tree/main/insights) |
| [Customer retention](https://github.com/Dhruv-Anaylst/customer-churn-prediction) | The top 280 accounts included 140 of 339 customers who churned. | [Cost of the next 140 calls](https://github.com/Dhruv-Anaylst/customer-churn-prediction/tree/main/insights) |
| [Retail margins](https://github.com/Dhruv-Anaylst/retail-sales-eda) | Every category improved, yet overall margin fell 5.04 percentage points. | [Discounts by category](https://github.com/Dhruv-Anaylst/retail-sales-eda/tree/main/insights) |

## Model evaluation

- **[Review classification](https://github.com/Dhruv-Anaylst/sentiment-analyzer-bert)** · BERT and TF–IDF agreed on nine incorrect labels in 72 synthetic reviews. [Test a review queue](https://github.com/Dhruv-Anaylst/sentiment-analyzer-bert/tree/main/insights)
- **[Forecasting](https://github.com/Dhruv-Anaylst/stock-forecasting-lstm)** · ARIMA narrowly beat the last closing price on a synthetic series. Removing either of two blocks reversed that result. [Check all 20 blocks](https://github.com/Dhruv-Anaylst/stock-forecasting-lstm/tree/main/insights)
- **[Movie recommendations](https://github.com/Dhruv-Anaylst/movie-recommender-app)** · Switching rankings gave 11 simulated viewers a new hit and cost six their previous hit. [Compare the same 195 viewers](https://github.com/Dhruv-Anaylst/movie-recommender-app/tree/main/insights)

Three further studies examine [geographic holdouts](https://github.com/Dhruv-Anaylst/california_house_price_prediction_model/tree/main/insights), [credit history across validation folds](https://github.com/Dhruv-Anaylst/Loan_Prediction_Modell/tree/main/insights) and [classification thresholds](https://github.com/Dhruv-Anaylst/heart_disease_prediction/tree/main/insights) on archived classroom datasets.

## Software

**[Screenroom](https://github.com/Dhruv-Anaylst/movie-recommender-app)** uses one [ranking engine](https://github.com/Dhruv-Anaylst/movie-recommender-app/blob/main/src/recommender.py) for a Streamlit app and a FastAPI service. [Interface tests](https://github.com/Dhruv-Anaylst/movie-recommender-app/blob/main/tests/test_interfaces.py)

**[Hari Om Construction](https://hariomconstruction.in/)** separates a public project gallery from a staff workspace. [Architecture](https://github.com/Dhruv-Anaylst/Hari_Om_Construction#architecture-and-data-flow) · [Offline checks](https://github.com/Dhruv-Anaylst/Hari_Om_Construction/blob/main/.github/tests/test_site.py)
