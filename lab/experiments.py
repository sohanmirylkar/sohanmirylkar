"""Three reproducible experiments on synthetic data. Python 3.10+."""
from math import exp, sqrt
from random import Random
from statistics import mean, stdev, covariance, NormalDist


def option(seed=19, n=50000):
    """Discounted one-year European call, no dividends, paired spot bumps."""
    rng = Random(seed)
    rate, vol, strike = .03, .2, 100
    factors = [exp(rate - vol**2/2 + vol*rng.gauss(0, 1)) for _ in range(n)]

    def payoff(spot, f):
        return exp(-rate)*max(spot*f-strike, 0)

    samples = [payoff(100, f) for f in factors]
    delta = mean(payoff(100.5, f)-payoff(99.5, f) for f in factors)
    d1 = (rate + vol**2/2)/vol
    cdf = NormalDist().cdf
    exact = 100*cdf(d1)-strike*exp(-rate)*cdf(d1-vol)
    return mean(samples), 1.96*stdev(samples)/sqrt(n), exact, delta, cdf(d1)


def market(seed=31):
    rng = Random(seed)
    for day in range(756):
        common = rng.gauss(0, .006)
        drift = .001 if day//63 % 2 == 0 else -.0008
        yield drift + common + rng.gauss(0, .01), .0001 + common + rng.gauss(0, .005)


def growth(returns):
    wealth = 1
    for r in returns:
        wealth *= 1+r
    return wealth-1


def momentum(series, bps):
    """Observe through t-1, hold during t. Cash earns zero."""
    history, returns, position, trades = [], [], 0, 0
    for r in series:
        target = int(len(history) >= 20 and growth(history[-20:]) > 0)
        change = abs(target-position)
        returns.append((1-change*bps/10000)*(1+target*r)-1)
        trades += change
        position = target
        history.append(r)
    if position:
        returns.append(-bps/10000)
        trades += 1
    return growth(returns), trades


def min_variance(a, b):
    """Minimize variance of b + w*(a-b), constraining w to [0,1]."""
    diff = [x-y for x, y in zip(a, b)]
    variance = covariance(diff, diff)
    if variance == 0:
        return .5
    return min(1, max(0, -covariance(b, diff)/variance))


def risk(rows, weight):
    mixed = [weight*a+(1-weight)*b for a, b in rows]
    wealth = peak = 1
    drawdown = 0
    for r in mixed:
        wealth *= 1+r
        peak = max(peak, wealth)
        drawdown = min(drawdown, wealth/peak-1)
    return stdev(mixed)*sqrt(252), drawdown


if __name__ == '__main__':
    price, margin, exact, delta, reference = option()
    print(f'Call {price:.3f} ± {margin:.3f} vs {exact:.3f}. Delta {delta:.4f} vs {reference:.4f}')
    rows = list(market())
    first = [a for a, b in rows]
    for fee in (0, 5, 10, 20):
        net, trades = momentum(first, fee)
        print(f'{fee} bp: {net:.2%} over {trades} trades')
    print(f'Buy and hold, gross: {growth(first):.2%}')
    fit = min_variance(*zip(*rows[:504]))
    for w in (fit, .5):
        vol, dd = risk(rows[504:], w)
        print(f'A weight {w:.2%}, volatility {vol:.2%}, max drawdown {dd:.2%}')
