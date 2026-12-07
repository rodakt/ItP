"""Tests for ring_queue."""
import random
import unittest

try:
    from ring_queue import Queue
except ImportError:
    raise SystemExit('Could not find ring_queue.py. Does it exist?')


class QueueTests(unittest.TestCase):
    """Tests for the class Queue."""

    def test_empty_queue(self):
        """A new queue is empty, and first() and dequeue() raise IndexError."""
        q = Queue(3)
        self.assertEqual(len(q), 0)
        self.assertFalse(q)
        self.assertEqual(repr(q), 'Queue(3, [])')
        for method in [q.first, q.dequeue]:
            with self.assertRaises(IndexError) as context:
                method()
            self.assertEqual(str(context.exception), 'queue is empty')

    def test_first_in_first_out(self):
        """Elements are removed in the order in which they were added."""
        q = Queue(5)
        for x in 'abcde':
            q.enqueue(x)
        self.assertEqual([q.dequeue() for _ in range(5)], list('abcde'))
        self.assertEqual(len(q), 0)

    def test_first_does_not_remove(self):
        """first() returns the front element and leaves it in the queue."""
        q = Queue(3, [10, 20])
        self.assertEqual(q.first(), 10)
        self.assertEqual(q.first(), 10)
        self.assertEqual(len(q), 2)
        self.assertEqual(q.dequeue(), 10)
        self.assertEqual(q.first(), 20)

    def test_full_queue(self):
        """enqueue() on a full queue raises IndexError and changes nothing."""
        q = Queue(2, ['a', 'b'])
        with self.assertRaises(IndexError) as context:
            q.enqueue('c')
        self.assertEqual(str(context.exception), 'queue is full')
        self.assertEqual(len(q), 2)
        self.assertEqual(repr(q), "Queue(2, ['a', 'b'])")

    def test_capacity_one(self):
        """A queue of capacity 1 holds one element at a time."""
        q = Queue(1)
        for x in range(5):
            q.enqueue(x)
            with self.assertRaises(IndexError):
                q.enqueue(x)
            self.assertEqual(q.dequeue(), x)
            self.assertEqual(len(q), 0)

    def test_init_with_items(self):
        """__init__() adds the elements of any iterable."""
        self.assertEqual(repr(Queue(3, [1, 2])), 'Queue(3, [1, 2])')
        self.assertEqual(repr(Queue(4, range(4))), 'Queue(4, [0, 1, 2, 3])')
        self.assertEqual(repr(Queue(3, 'ab')), "Queue(3, ['a', 'b'])")
        with self.assertRaises(IndexError):
            Queue(2, [1, 2, 3])

    def test_invalid_capacity(self):
        """A capacity smaller than 1 raises ValueError."""
        for capacity in [0, -1]:
            with self.assertRaises(ValueError):
                Queue(capacity)

    def test_capacity_is_read_only(self):
        """The property capacity cannot be assigned."""
        q = Queue(3, [1])
        self.assertEqual(q.capacity, 3)
        with self.assertRaises(AttributeError):
            q.capacity = 10
        self.assertEqual(q.capacity, 3)

    def test_repr_after_wrapping_around(self):
        """repr() lists the elements from the front to the back."""
        q = Queue(3, [10, 20, 30])
        q.dequeue()
        q.dequeue()
        q.enqueue(40)
        q.enqueue(50)
        self.assertEqual(repr(q), 'Queue(3, [30, 40, 50])')
        self.assertEqual(repr(eval(repr(q))), repr(q))

    def test_many_operations(self):
        """Random operations agree with a list used as a queue."""
        rng = random.Random(10)
        for capacity in [1, 2, 3, 7]:
            q = Queue(capacity)
            model = []
            for step in range(1000):
                if rng.random() < 0.5:
                    if len(model) < capacity:
                        q.enqueue(step)
                        model.append(step)
                    else:
                        with self.assertRaises(IndexError):
                            q.enqueue(step)
                else:
                    if model:
                        self.assertEqual(q.dequeue(), model.pop(0))
                    else:
                        with self.assertRaises(IndexError):
                            q.dequeue()
                self.assertEqual(len(q), len(model))
                self.assertEqual(repr(q), f'Queue({capacity}, {model})')
                if model:
                    self.assertEqual(q.first(), model[0])

    def test_removed_elements_are_released(self):
        """dequeue() sets the place of the removed element to None.

        The test looks at the non-public attribute _data, as the examples
        of the exercise do; code that uses the queue must not do it.
        """
        q = Queue(4, ['a', 'b', 'c'])
        q.dequeue()
        q.dequeue()
        q.enqueue('d')
        self.assertEqual(q._data.count(None), q.capacity - len(q))

    def test_queues_are_independent(self):
        """Two queues do not share their elements."""
        first = Queue(2)
        second = Queue(2)
        first.enqueue(1)
        self.assertEqual(len(second), 0)
        self.assertEqual(repr(second), 'Queue(2, [])')


if __name__ == "__main__":
    unittest.main()
