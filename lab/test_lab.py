import unittest
from experiments import momentum, risk, option, min_variance


class Experiments(unittest.TestCase):
    def test_lag_and_liquidation(self):
        self.assertEqual(momentum([.01]*20, 10), (0, 0))
        value, trades = momentum([.01]*20+[-.1], 10)
        self.assertEqual(trades, 2)
        self.assertAlmostEqual(value, .999**2*.9-1)

    def test_weights(self):
        self.assertEqual(min_variance([1, 2], [1, 2]), .5)
        self.assertEqual(min_variance([1, 2], [2, 1]), .5)
        self.assertEqual(min_variance([2, 4], [1, 2]), 0)

    def test_drawdown(self):
        self.assertAlmostEqual(risk([(0, .1), (0, -.2)], 0)[1], -.2)

    def test_call(self):
        price, margin, exact, delta, reference = option()
        self.assertAlmostEqual(exact, 9.4134, places=3)
        self.assertLess(abs(price-exact), 2*margin)
        self.assertLess(abs(delta-reference), .01)


if __name__ == '__main__':
    unittest.main()
