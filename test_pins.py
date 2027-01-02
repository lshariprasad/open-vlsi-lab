import unittest
from check_pins import pinned, references


class PinTests(unittest.TestCase):
    def test_commit(self):
        self.assertTrue(pinned("actions/checkout@" + "a" * 40))

    def test_mutable_or_incomplete(self):
        for ref in ("org/action@main", "org/action@v4", "org/action@abcdef0",
                    "org/action@" + "g" * 40, None, "docker://image:latest"):
            with self.subTest(ref=ref):
                self.assertFalse(pinned(ref))

    def test_digest(self):
        self.assertTrue(pinned("docker://image@sha256:" + "f" * 64))

    def test_local(self):
        self.assertTrue(pinned("./.github/actions/test"))

    def test_reusable_and_steps(self):
        jobs = {"build": {"uses": "org/repo/.github/workflows/build.yml@main"},
                "test": {"steps": [{"run": "true"}, {"uses": "org/action@v2"}]}}
        found = list(references({"jobs": jobs}))
        self.assertEqual([key for key, _ in found], ["build", "test step 2"])
        self.assertFalse(any(pinned(ref) for _, ref in found))
