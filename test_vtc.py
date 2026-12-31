import unittest
from io import StringIO

from vtc_check import validate


class SweepTests(unittest.TestCase):
    def test_issue_17(self):
        sample = "VSW,V(qb),V(qb)\n0,1.8,1.7\n0.9,0.8,0.7\n"
        with self.assertRaisesRegex(ValueError, "duplicate"):
            validate(StringIO(sample))

    def test_normalized_collision(self):
        with self.assertRaisesRegex(ValueError, "duplicate"):
            validate(StringIO("VSW,V(qb), v(QB) \n0,1,2\n"))

    def test_distinct_signals(self):
        sample = "VSW,V(qb),V(q)\n0,1.8,1.7\n0.9,0.8,0.7\n"
        self.assertEqual(validate(StringIO(sample)), 2)

    def test_bad_input(self):
        for sample in ("", "a,b\n", "a,\n1,2", "a,b\n1", "a,b\n1,2,3",
                       "a,b\n1,nan", "a,b\ninf,1", "a,b\n1,text"):
            with self.subTest(sample=sample), self.assertRaises(ValueError):
                validate(StringIO(sample))
