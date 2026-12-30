![Sohan Miryalkar • Quantitative research, data science, machine learning and AI](assets/research.svg)

<p align="center">
  <a href="lab/README.md">Quant notebook</a> &nbsp; · &nbsp;
  <a href="https://sohan-live-project-lab.miryalkarsohan.chatgpt.site/">Live demos</a> &nbsp; · &nbsp;
  <a href="https://www.linkedin.com/in/sohanmiryalkar/">LinkedIn</a> &nbsp; · &nbsp;
  <a href="mailto:miryalkarsohan@gmail.com">Email</a>
</p>

I’m Sohan. I build models and AI tools for decisions where mistakes have different costs. How many customers can a team afford to call? When is an anomaly worth investigating? What evidence should an analyst see before trusting an AI answer?

My background includes graduate work in data science at Drexel University and projects at Accenture, Rizzle AI and DigiQuanta. I’m interested in **quantitative research, data science, machine learning and applied AI** roles.

## Quant notebook

Three experiments in [plain Python](lab/experiments.py) with synthetic inputs. Each includes a benchmark and a [reproducible test](lab/test_lab.py).

| Experiment | What happened |
| :--- | :--- |
| [Trading costs](lab/README.md#trading-costs) | A 20-day momentum rule lost 26.15% before fees. Charging 10 basis points per trade increased the loss to 31.83%. |
| [Portfolio risk](lab/README.md#portfolio-risk) | A minimum-variance allocation had 12.03% volatility in the holdout year, compared with 13.22% for equal weights. |
| [Option pricing](lab/README.md#option-pricing) | The Black–Scholes price fell just outside the Monte Carlo confidence interval. How often should that happen? |

## Selected projects

| | |
| :--- | :--- |
| [![Which model catches more churners?](assets/churn.svg)](https://github.com/sohanmirylkar/DSCI-521-001-Final-Project) <br> [**Which model catches more churners?**](https://github.com/sohanmirylkar/DSCI-521-001-Final-Project) <br> Compare precision and recall. | [![When should a network alert fire?](assets/signals.svg)](https://github.com/sohanmirylkar/INFO-629-001) <br> [**When should a network alert fire?**](https://github.com/sohanmirylkar/INFO-629-001) <br> Calibrate reconstruction error thresholds. |
| [![What follows an investor meeting?](assets/graph.svg)](https://github.com/sohanmirylkar/AI-Relationship-Intelligence-Platform) <br> [**What follows an investor meeting?**](https://github.com/sohanmirylkar/AI-Relationship-Intelligence-Platform) <br> [Explore the analyst console](https://sohan-live-project-lab.miryalkarsohan.chatgpt.site/#irip) | [![Which passage supports an answer?](assets/rag.svg)](https://github.com/sohanmirylkar/contextline-rag-workbench) <br> [**Which passage supports an answer?**](https://github.com/sohanmirylkar/contextline-rag-workbench) <br> Inspect citations and cosine similarity. |
| [![How do prices track revenue?](assets/stocks.svg)](https://github.com/sohanmirylkar/Analyzing_Historical_Stock_Revenue_Data_and_Building_a_Dashboard) <br> [**How do prices track revenue?**](https://github.com/sohanmirylkar/Analyzing_Historical_Stock_Revenue_Data_and_Building_a_Dashboard) <br> [Explore Tesla and GameStop](https://sohan-live-project-lab.miryalkarsohan.chatgpt.site/#stocks) | [![Where should a family relocate?](assets/geo.svg)](https://github.com/sohanmirylkar/capstone) <br> [**Where should a family relocate?**](https://github.com/sohanmirylkar/capstone) <br> Rank districts by rent and amenities. |

<sub>The churn chart shows reported scores. The other covers illustrate the project concepts.</sub>

## One model decision

In my [credit card churn study](https://github.com/sohanmirylkar/DSCI-521-001-Final-Project), the model with the highest precision missed more customers who left.

| Model | Precision | Recall | F1 |
| :--- | ---: | ---: | ---: |
| Logistic regression | 51.9% | **80.6%** | 63.1% |
| Random forest | **92.0%** | 74.2% | **82.1%** |

**With a limited call list**, I’d start with the random forest. About 92 of every 100 customers it flagged actually left. **If missing a customer costs more**, I’d test logistic regression. Its recall was 6.4 percentage points higher.

The next experiment I’d run is to compare both models at the same call budget and measure how many churners each captures.

## Research questions

- [Market regimes](lab/README.md#portfolio-risk) · How quickly do portfolio weights become stale after correlations change?
- [Model selection](https://github.com/sohanmirylkar/DSCI-521-001-Final-Project) · Does the recall advantage survive a fixed outreach budget?
- [AI evaluation](https://github.com/sohanmirylkar/contextline-rag-workbench) · Can retrieval scores distinguish a missing answer from a poorly worded question?

<details>
<summary><b>Tools by domain</b></summary>

| Area | Methods and tools |
| --- | --- |
| [Quantitative finance](lab/README.md) | Monte Carlo simulation, time series, covariance estimation |
| [Machine learning](https://github.com/sohanmirylkar/INFO-629-001) | Python, scikit-learn, PyTorch, autoencoders |
| [Applied AI](https://github.com/sohanmirylkar/contextline-rag-workbench) | Retrieval, embeddings, LLM evaluation |
| [Data science](https://github.com/sohanmirylkar/DSCI-591-001-PROJECT) | pandas, NumPy, SQL, Lorenz curves, Gini coefficients |
| [Engineering](https://github.com/sohanmirylkar/flowmetric-analytics-automation) | FastAPI, PostgreSQL, Docker, data validation |

</details>

## Public activity

<!-- public:start -->
**14 public projects** · 0 stars · Updated 2026-12-30 UTC  
Recently pushed · [Analyzing_Historical_Stock_Revenue_Data_and_Building_a_Dashboard](https://github.com/sohanmirylkar/Analyzing_Historical_Stock_Revenue_Data_and_Building_a_Dashboard) · [AI-Relationship-Intelligence-Platform](https://github.com/sohanmirylkar/AI-Relationship-Intelligence-Platform) · [website](https://github.com/sohanmirylkar/website)  
Newest · [learnloom-adaptive-learning](https://github.com/sohanmirylkar/learnloom-adaptive-learning) · [contextline-rag-workbench](https://github.com/sohanmirylkar/contextline-rag-workbench) · [flowmetric-analytics-automation](https://github.com/sohanmirylkar/flowmetric-analytics-automation)

`····························` 0 public pushes visible in the last 28 days. Sampled from the latest 100 public events. Excludes this profile.

Notebook · [Trading costs](lab/README.md#trading-costs) · [Portfolio risk](lab/README.md#portfolio-risk) · [Option pricing](lab/README.md#option-pricing)
<!-- public:end -->

[Get in touch](mailto:miryalkarsohan@gmail.com) about research, engineering roles or a project you’d like to compare notes on.
