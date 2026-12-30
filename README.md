![Sohan Miryalkar — Quantitative research, data science, machine learning and applied AI](./assets/research.svg)

[LinkedIn](https://www.linkedin.com/in/sohanmiryalkar/)  ·  [Email](mailto:miryalkarsohan@gmail.com)  ·  [Interactive demos](https://sohan-live-project-lab.miryalkarsohan.chatgpt.site/)  ·  [All repositories](https://github.com/sohanmirylkar?tab=repositories)

I build models and tools for people making decisions under uncertainty. My favorite part is figuring out **which errors matter most** and how to measure them.

My background includes graduate work in data science at Drexel University and AI and data projects at Accenture, Rizzle AI, and DigiQuanta.

## Which customers should a retention team call?

In my [credit card churn study](https://github.com/sohanmirylkar/DSCI-521-001-Final-Project), the best model depended on how many calls the team could make.

| Model | Precision | Recall | F1 |
| :--- | ---: | ---: | ---: |
| Logistic regression | 51.9% | **80.6%** | 63.1% |
| Random forest | **92.0%** | 74.2% | **82.1%** |

**With a limited call list**, I’d start with the random forest. About 92 of every 100 customers it flagged actually left. **If missing a customer costs more**, I’d test logistic regression, which identified 6.4 percentage points more of the customers who left.

The next experiment I’d run is to compare both models at the same call budget and measure how many churners each captures.

## Selected work

| Research question | Approach |
| :--- | :--- |
| [How do share prices move alongside revenue?](https://github.com/sohanmirylkar/Analyzing_Historical_Stock_Revenue_Data_and_Building_a_Dashboard) | Compare Tesla and GameStop price histories with quarterly revenue in interactive Plotly charts. [Explore the dashboard](https://sohan-live-project-lab.miryalkarsohan.chatgpt.site/#stocks) |
| [How concentrated is international enrollment?](https://github.com/sohanmirylkar/DSCI-591-001-PROJECT) | Use a Lorenz curve and Gini coefficient to measure how unevenly international students are distributed across US institutions. |
| [When should network traffic trigger an alert?](https://github.com/sohanmirylkar/INFO-629-001) | Calibrate thresholds on autoencoder reconstruction errors and compare detection performance with Isolation Forest and One-Class SVM. |
| [Can a reader check an AI answer?](https://github.com/sohanmirylkar/contextline-rag-workbench) | Contextline retrieves passages by cosine similarity and returns citations alongside answers through a FastAPI service. |
| [What needs follow-up after an investor meeting?](https://github.com/sohanmirylkar/AI-Relationship-Intelligence-Platform) | Connect meeting notes, relationship maps and CRM updates in an analyst workspace. [Try the demo](https://sohan-live-project-lab.miryalkarsohan.chatgpt.site/#irip) |

**Tools I use** · Python, SQL, pandas, NumPy, scikit-learn, PyTorch, FastAPI, PostgreSQL and Docker

I’m interested in quantitative research, data science, machine learning and applied AI roles. [Get in touch](mailto:miryalkarsohan@gmail.com).
