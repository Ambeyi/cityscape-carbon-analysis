import unittest
from io import StringIO
from groups import parse
from run import split


class VariationTests(unittest.TestCase):
    def test_raw_observations(self):
        # A: 1, 3; B: 4, 5, 6. Overall mean 3.8.
        detail, parts = split([('A', 2, 2, 2**.5), ('B', 3, 5, 1)])
        self.assertAlmostEqual(detail[0]['grand_mean'], 3.8)
        self.assertAlmostEqual(parts[0]['sum_squares'], 4)
        self.assertAlmostEqual(parts[1]['sum_squares'], 10.8)

    def test_equal_means(self):
        self.assertEqual(split([('A', 4, 2, 1), ('B', 3, 2, 1)])[1][1]['share'], 0)

    def test_constant_groups(self):
        self.assertEqual(split([('A', 2, 1, 0), ('B', 2, 2, 0)])[1][1]['share'], 1)

    def test_no_variation(self):
        self.assertIsNone(split([('A', 2, 1, 0), ('B', 2, 1, 0)])[1][0]['share'])

    def test_bad_rows(self):
        for row in ['A,2,1,1', 'B,1,1,0', 'B,2,nan,1', 'B,2,1,-1', 'B,2,1,inf']:
            with self.assertRaises(ValueError):
                parse(StringIO('transport_mode,n,mean,sd\nA,2,1,1\n'+row))

    def test_single_group(self):
        with self.assertRaises(ValueError):
            parse(StringIO('transport_mode,n,mean,sd\nA,2,1,1'))
