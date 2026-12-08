def local_maxima(seq):
    """Return the list of indices of the local maxima of seq, in increasing order.

    Args:
    seq -- a sequence of comparable elements

    Example:
    >>> local_maxima([1, 3, 2, 5, 4])
    [1, 3]
    >>> local_maxima([5, 1, 2])
    [0, 2]
    >>> local_maxima([1, 2, 2, 1])
    []
    >>> local_maxima([7])
    [0]
    >>> local_maxima([])
    []
    >>> local_maxima('abcba')
    [2]
    """
    result = []
    for i in range(len(seq)):
        greater_than_left = i == 0 or seq[i] > seq[i - 1]
        greater_than_right = i == len(seq) - 1 or seq[i] > seq[i + 1]
        if greater_than_left and greater_than_right:
            result.append(i)
    return result


if __name__ == '__main__':
    import doctest
    doctest.testmod(verbose=True)
