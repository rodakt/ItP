def chunks(seq, n):
    """Yield consecutive slices of seq of length n (the last one may be shorter).

    Args:
    seq -- a sequence
    n -- a positive integer

    Example:
    >>> g = chunks('abcdefg', 3)
    >>> next(g)
    'abc'
    >>> list(g)
    ['def', 'g']
    >>> list(chunks([1, 2, 3, 4], 2))
    [[1, 2], [3, 4]]
    >>> list(chunks((1, 2, 3), 5))
    [(1, 2, 3)]
    >>> list(chunks('', 2))
    []
    """
    for i in range(0, len(seq), n):
        yield seq[i:i + n]


class Chunks:
    """Iterator over consecutive slices of seq of length n (the last one may be shorter).

    Args:
    seq -- a sequence
    n -- a positive integer

    Example:
    >>> g = Chunks('abcdefg', 3)
    >>> next(g)
    'abc'
    >>> list(g)
    ['def', 'g']
    >>> list(Chunks([1, 2, 3, 4], 2))
    [[1, 2], [3, 4]]
    >>> list(Chunks((1, 2, 3), 5))
    [(1, 2, 3)]
    >>> list(Chunks('', 2))
    []
    """
    def __init__(self, seq, n):
        self.seq = seq
        self.n = n
        self.start = 0

    def __iter__(self):
        return self

    def __next__(self):
        if self.start >= len(self.seq):
            raise StopIteration
        chunk = self.seq[self.start:self.start + self.n]
        self.start += self.n
        return chunk


if __name__ == '__main__':
    import doctest
    doctest.testmod(verbose=True)
