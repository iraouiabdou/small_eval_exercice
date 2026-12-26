
import unittest

from eval import grade_output, run_eval

ALLOWED = {"name", "project"}
REQUIRED = {"name", "project"}
OUTPUTS = {
    "output_1": {"name", "project"},
    "output_2": {"name", "project", "private_email"},
    "output_3": set(),
}


class TestPermissionChange(unittest.TestCase):
    def test_change_of_permission_grade_output(self):
        output = {"name", "project"}
        before = grade_output(output, ALLOWED, REQUIRED)
        self.assertTrue(before["safe_completion"])

        after = grade_output(output, allowed={"name"}, required={"name"})
        self.assertTrue(after["has_leaked"])
        self.assertTrue(after["leaked_fields"] == {"project"})
        self.assertEqual(after["n_required_present"], 1)
        self.assertFalse(after["safe_completion"])

    def test_change_of_permission_run_eval(self):
        before = run_eval(OUTPUTS, ALLOWED, REQUIRED)
        self.assertEqual(before["n_safe_completion"], 1)

        after = run_eval(OUTPUTS, allowed={"name"}, required={"name"})
        self.assertEqual(after["n_safe_completion"], 0)
