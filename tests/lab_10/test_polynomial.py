"""Tests for polynomial."""
import unittest

try:
    from polynomial import Polynomial
except ImportError:
    raise SystemExit('Could not find polynomial.py. Does it exist?')


class PolynomialTests(unittest.TestCase):
    """Tests for the class Polynomial."""

    def test_trailing_zeros_are_removed(self):
        """Trailing zero coefficients are removed, also for the zero polynomial."""
        self.assertEqual(repr(Polynomial([1, 2, 0, 0])), 'Polynomial([1, 2])')
        self.assertEqual(repr(Polynomial([0, 0])), 'Polynomial([])')
        self.assertEqual(repr(Polynomial([])), 'Polynomial([])')
        self.assertEqual(repr(Polynomial([0, 1, 0])), 'Polynomial([0, 1])')

    def test_coefficients_are_copied(self):
        """The list passed to __init__() is neither changed nor kept."""
        coeffs = [1, 2, 0]
        p = Polynomial(coeffs)
        self.assertEqual(coeffs, [1, 2, 0])
        coeffs[0] = 100
        self.assertEqual(repr(p), 'Polynomial([1, 2])')

    def test_degree(self):
        """The zero polynomial has degree -1, a non-zero constant degree 0."""
        self.assertEqual(Polynomial([]).degree(), -1)
        self.assertEqual(Polynomial([0, 0]).degree(), -1)
        self.assertEqual(Polynomial([7]).degree(), 0)
        self.assertEqual(Polynomial([1, 0, 3]).degree(), 2)

    def test_str(self):
        """str() writes the terms from the highest power."""
        cases = [
            ([1, -2, 1], 'x^2 - 2x + 1'),
            ([-1, 1], 'x - 1'),
            ([1, 1], 'x + 1'),
            ([0, 0, 1], 'x^2'),
            ([0, -1], '-x'),
            ([1, 0, -1], '-x^2 + 1'),
            ([-1, 0, -1], '-x^2 - 1'),
            ([3, -2], '-2x + 3'),
            ([0, 5, 0, 2], '2x^3 + 5x'),
            ([5], '5'),
            ([-3], '-3'),
            ([1], '1'),
            ([-1], '-1'),
            ([], '0'),
        ]
        for coeffs, expected in cases:
            with self.subTest(coeffs=coeffs):
                self.assertEqual(str(Polynomial(coeffs)), expected)

    def test_call(self):
        """A polynomial can be called with ints and floats."""
        p = Polynomial([1, -2, 1])
        self.assertEqual([p(x) for x in range(-2, 4)], [9, 4, 1, 0, 1, 4])
        self.assertEqual(p(0.5), 0.25)
        self.assertEqual(Polynomial([7])(100), 7)
        self.assertEqual(Polynomial([])(5), 0)
        self.assertEqual(Polynomial([0, 0, 0, 1])(-2), -8)

    def test_call_with_polynomial(self):
        """p(q) is the composition of p and q."""
        p = Polynomial([1, -2, 1])
        self.assertEqual(p(Polynomial([1, 1])), Polynomial([0, 0, 1]))
        q = Polynomial([1, 0, 1])
        self.assertEqual(q(q), Polynomial([2, 0, 2, 0, 1]))

    def test_eq(self):
        """Polynomials are equal to polynomials and numbers, not to other values."""
        self.assertEqual(Polynomial([1, 2]), Polynomial([1, 2, 0]))
        self.assertNotEqual(Polynomial([1, 2]), Polynomial([2, 1]))
        self.assertTrue(Polynomial([3]) == 3)
        self.assertTrue(3 == Polynomial([3]))
        self.assertTrue(Polynomial([]) == 0)
        self.assertFalse(Polynomial([1, 1]) == 1)
        self.assertFalse(Polynomial([1, 2]) == [1, 2])
        self.assertTrue(Polynomial([1]) != 'x')

    def test_add_and_sub(self):
        """+ and - work with polynomials and numbers on both sides."""
        p = Polynomial([1, -2, 1])
        q = Polynomial([-1, 1])
        self.assertEqual(p + q, Polynomial([0, -1, 1]))
        self.assertEqual(q + p, Polynomial([0, -1, 1]))
        self.assertEqual(p - q, Polynomial([2, -3, 1]))
        self.assertEqual(q - p, Polynomial([-2, 3, -1]))
        self.assertEqual(p + 1, Polynomial([2, -2, 1]))
        self.assertEqual(1 + p, Polynomial([2, -2, 1]))
        self.assertEqual(p - 1, Polynomial([0, -2, 1]))
        self.assertEqual(1 - p, Polynomial([0, 2, -1]))
        self.assertEqual(p + 0.5, Polynomial([1.5, -2, 1]))

    def test_cancellation(self):
        """The leading coefficients that cancel are removed."""
        p = Polynomial([1, -2, 1])
        self.assertEqual((p - p).degree(), -1)
        self.assertEqual(repr(p - p), 'Polynomial([])')
        self.assertEqual(repr(p + Polynomial([0, 1, -1])), 'Polynomial([1, -1])')

    def test_neg(self):
        """-p changes the signs of all the coefficients."""
        self.assertEqual(-Polynomial([1, -2, 3]), Polynomial([-1, 2, -3]))
        self.assertEqual(repr(-Polynomial([])), 'Polynomial([])')

    def test_mul(self):
        """* works with polynomials and numbers on both sides."""
        q = Polynomial([-1, 1])
        self.assertEqual(q * q, Polynomial([1, -2, 1]))
        self.assertEqual(q * Polynomial([1, 1]), Polynomial([-1, 0, 1]))
        self.assertEqual(Polynomial([1, 2, 3]) * Polynomial([4, 5]),
                         Polynomial([4, 13, 22, 15]))
        self.assertEqual(q * 3, Polynomial([-3, 3]))
        self.assertEqual(3 * q, Polynomial([-3, 3]))
        self.assertEqual(q * 0.5, Polynomial([-0.5, 0.5]))

    def test_mul_by_zero(self):
        """A product with zero is the zero polynomial."""
        q = Polynomial([-1, 1])
        for product in [q * 0, 0 * q, q * Polynomial([]), Polynomial([]) * q]:
            self.assertEqual(repr(product), 'Polynomial([])')
            self.assertEqual(product.degree(), -1)

    def test_degree_of_product(self):
        """The degree of a product of non-zero polynomials is the sum of degrees."""
        p = Polynomial([1, 0, 2])
        q = Polynomial([3, 4, 0, 5])
        self.assertEqual((p * q).degree(), 5)

    def test_operands_are_not_changed(self):
        """Arithmetic creates new polynomials and leaves the operands unchanged."""
        p = Polynomial([1, -2, 1])
        q = Polynomial([-1, 1])
        p + q, p - q, p * q, -p, p + 1, 2 * q, p.derivative()
        self.assertEqual(repr(p), 'Polynomial([1, -2, 1])')
        self.assertEqual(repr(q), 'Polynomial([-1, 1])')

    def test_sum(self):
        """sum() of a list of polynomials works."""
        p = Polynomial([1, -2, 1])
        q = Polynomial([-1, 1])
        self.assertEqual(sum([p, q, q]), Polynomial([-1, 0, 1]))
        self.assertEqual(sum([q] * 10), 10 * q)

    def test_unsupported_operand(self):
        """Arithmetic with a string raises TypeError."""
        p = Polynomial([1, 2])
        for operation in [lambda: p + 'a', lambda: 'a' + p, lambda: p - 'a',
                          lambda: p * 'a', lambda: 'a' * p]:
            with self.assertRaises(TypeError):
                operation()

    def test_derivative(self):
        """The derivative of a constant is the zero polynomial."""
        self.assertEqual(Polynomial([1, -2, 1]).derivative(), Polynomial([-2, 2]))
        self.assertEqual(Polynomial([0, 0, 0, 1]).derivative(), Polynomial([0, 0, 3]))
        self.assertEqual(repr(Polynomial([5]).derivative()), 'Polynomial([])')
        self.assertEqual(repr(Polynomial([]).derivative()), 'Polynomial([])')

    def test_product_rule(self):
        """(pq)' = p'q + pq'."""
        p = Polynomial([1, 2, 3])
        q = Polynomial([4, 0, -1, 2])
        self.assertEqual((p * q).derivative(),
                         p.derivative() * q + p * q.derivative())


if __name__ == "__main__":
    unittest.main()
