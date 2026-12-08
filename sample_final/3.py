def compose(*funcs):
    """Return the composition of the one-parameter functions funcs.

    The rightmost function is applied first.

    Example:
    >>> inc = lambda x: x + 1
    >>> double = lambda x: 2 * x
    >>> compose(inc, double)(5)
    11
    >>> compose(double, inc)(5)
    12
    >>> compose(str, abs, double)(-4)
    '8'
    >>> compose(len)('abc')
    3
    >>> compose()(42)
    42
    >>> h = compose(inc, inc, inc)
    >>> [h(x) for x in range(3)]
    [3, 4, 5]
    """
    def h(x):
        for f in reversed(funcs):
            x = f(x)
        return x
    return h


if __name__ == '__main__':
    import doctest
    doctest.testmod(verbose=True)
