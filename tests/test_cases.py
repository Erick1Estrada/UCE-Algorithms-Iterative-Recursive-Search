import unittest
from src.cases import make_cases


class InputTests(unittest.TestCase):
    def test_positive_integers(self):
        data, _ = make_cases()
        self.assertEqual(len(data), 10)
        self.assertTrue(all(type(x) is int and x > 0 for x in data))

    def test_positions(self):
        data, cases = make_cases()
        self.assertEqual(cases, [('First', 15, 0), ('Middle', 36, 5),
                                 ('Last', 19, 9), ('Absent', 99, -1)])
        for _, key, index in cases[:3]:
            self.assertEqual(data[index], key)
            self.assertTrue(all(x != key for x in data[:index]))

    def test_absence(self):
        data, cases = make_cases()
        self.assertTrue(all(x != cases[-1][1] for x in data))

    def test_independent_inputs(self):
        data, cases = make_cases()
        data.clear()
        cases.clear()
        new_data, new_cases = make_cases()
        self.assertEqual((len(new_data), len(new_cases)), (10, 4))
