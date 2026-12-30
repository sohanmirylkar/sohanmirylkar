# Quant notebook

Run `python3 lab/experiments.py` from the repository root with Python 3.10+ and no dependencies. [Source](experiments.py) · [Checks](test_lab.py)

These experiments use simulated inputs. The market generator creates three years of daily returns with a common shock, independent noise and alternating 63-day drift in asset A. All market results describe one seeded path.

## Trading costs

A long-only rule buys A when its previous 20 daily returns compound to a gain. Otherwise it holds cash. The signal uses the preceding close and assumes immediate execution there. Cash earns zero. A proportional fee applies on entry and exit, including final liquidation.

| One-way fee | Cumulative return |
| ---: | ---: |
| 0 bp | −26.15% |
| 5 bp | −29.05% |
| 10 bp | −31.83% |
| 20 bp | −37.08% |

Across 80 trades, 10 bp each way cost 5.68 percentage points of compounded return. Even at zero cost the rule trailed buying and holding A (−11.23% gross). To isolate the effect of timing, a useful next control would match the fraction of days invested.

## Portfolio risk

For two assets, write portfolio return as B + w(A − B). Minimizing its sample variance gives w = −Cov(B, A − B) / Var(A − B), clipped to [0, 1]. Estimate w using 504 observations and freeze it for the remaining 252. The portfolios rebalance daily without fees.

| Allocation to A | Annualized volatility | Maximum drawdown |
| ---: | ---: | ---: |
| 21.01% fitted | 12.03% | −17.63% |
| 50% benchmark | 13.22% | −22.01% |

The fitted portfolio had lower realized volatility in the holdout year. Drawdown also improved, although the objective only minimized variance. A change in correlation could reverse that result.

## Option pricing

A one-year European call has spot and strike of 100, volatility of 20%, a continuously compounded rate of 3% and no dividends. Simulate 50,000 risk-neutral terminal prices under geometric Brownian motion. Discount each payoff and average. Reuse shocks at spots 99.5 and 100.5 for a central difference estimate of delta.

| Quantity | Monte Carlo | Black–Scholes |
| --- | ---: | ---: |
| Price | 9.288 | 9.413 |
| Delta | 0.5969 | 0.5987 |

The approximate 95% interval (sample mean ± 1.96 standard errors) spans 9.165 to 9.411. The closed-form value falls just above it. A single interval can miss even under the assumed model. Repeating the experiment across independent seeds would measure coverage.
