import unittest
from unittest.mock import Mock, call
from sampler import gen_random


class SamplerTests(unittest.TestCase):
    def test_bounds_and_count(self):
        draw = Mock(side_effect=[-2, 4, 0])
        self.assertEqual(list(gen_random(3, -2, 4, draw=draw)), [-2, 4, 0])
        self.assertEqual(draw.call_args_list, [call(-2, 4)] * 3)

    def test_zero_count(self):
        draw = Mock()
        self.assertEqual(list(gen_random(0, 1, 9, draw=draw)), [])
        draw.assert_not_called()

    def test_invalid_arguments(self):
        for args in [(-1, 1, 3), (1, 3, 1)]:
            with self.subTest(args=args), self.assertRaises(ValueError):
                list(gen_random(*args))

    def test_lazy(self):
        draw = Mock(return_value=2)
        values = gen_random(5, 1, 3, draw=draw)
        draw.assert_not_called()
        self.assertEqual(next(values), 2)
        draw.assert_called_once_with(1, 3)
