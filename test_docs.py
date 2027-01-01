import unittest
from check_docs import audit


class DocumentationTests(unittest.TestCase):
    def check(self, body):
        return audit({"lab/README.md", "A B.png"}, lambda _: body)

    def test_encoded_path(self):
        self.assertEqual(self.check("![layout](../A%20B.png)"), [])

    def test_case_sensitive(self):
        self.assertEqual(len(self.check("[layout](../a%20B.png)")), 1)

    def test_empty_alt(self):
        self.assertEqual(len(self.check('![](../A%20B.png) <img src="../A B.png">')), 2)

    def test_ignore_examples(self):
        self.assertEqual(self.check("```md\n[x](missing)\n```"), [])

    def test_external_and_fragment(self):
        self.assertEqual(self.check("[web](https://example.org) [top](#top)"), [])
