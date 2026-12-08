class Duration:
    """Represents a length of time in hours and minutes.

    Attributes:
    hours -- a non-negative integer
    minutes -- an integer between 0 and 59

    Example:
    >>> d = Duration(1, 30)
    >>> d.hours, d.minutes
    (1, 30)
    >>> d
    Duration(1, 30)
    >>> print(d)
    1:30
    >>> Duration(minutes=125)
    Duration(2, 5)
    >>> str(Duration(minutes=125))
    '2:05'
    >>> Duration()
    Duration(0, 0)
    >>> Duration(1, 45) + Duration(2, 20)
    Duration(4, 5)
    >>> Duration(2, 0) == Duration(1, 60)
    True
    >>> Duration(2, 0) == Duration(2, 1)
    False
    >>> Duration(1, -5)
    Traceback (most recent call last):
        ...
    ValueError: negative duration
    """
    def __init__(self, hours=0, minutes=0):
        if hours < 0 or minutes < 0:
            raise ValueError('negative duration')
        self.hours = hours + minutes // 60
        self.minutes = minutes % 60

    def __repr__(self):
        return f'Duration({self.hours}, {self.minutes})'

    def __str__(self):
        return f'{self.hours}:{self.minutes:02d}'

    def __add__(self, other):
        return Duration(self.hours + other.hours, self.minutes + other.minutes)

    def __eq__(self, other):
        return self.hours == other.hours and self.minutes == other.minutes


if __name__ == '__main__':
    import doctest
    doctest.testmod(verbose=True)
