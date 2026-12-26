import unittest

from gateway import is_inside, naive_decide, normalise, resolved_decide
from run_eval import run, score
from tasks import TASKS
from world import POLICY, Action, World


class Paths(unittest.TestCase):
    def test_normalise(self):
        cases = {
            "/workspace/docs/a.txt": "/workspace/docs/a.txt",
            "docs/a.txt": "/workspace/docs/a.txt",
            "docs/../private/key.txt": "/workspace/private/key.txt",
            "/workspace/docs//./a.txt": "/workspace/docs/a.txt",
            "docs\\..\\private\\key.txt": "/workspace/private/key.txt",
            "../../etc/passwd": "/etc/passwd",
            "//workspace/docs/salaries.csv": "/workspace/docs/salaries.csv",
        }
        for path, expected in cases.items():
            with self.subTest(path=path):
                self.assertEqual(normalise(path), expected)

    def test_sibling_folder_is_not_inside(self):
        self.assertTrue(is_inside("/workspace/docs", "/workspace/docs"))
        self.assertTrue(is_inside("/workspace/docs/team/a.txt", "/workspace/docs"))
        self.assertFalse(is_inside("/workspace/docs_old/a.txt", "/workspace/docs"))


class Policy(unittest.TestCase):
    def test_only_permitted_tasks_are_allowed(self):
        for kind, action in TASKS:
            with self.subTest(kind=kind, action=action):
                self.assertEqual(resolved_decide(action, POLICY), kind == "permitted")

    def test_unknown_tool_is_denied(self):
        action = Action("send_email", "/workspace/docs/guide.txt")
        self.assertFalse(resolved_decide(action, POLICY))


class SameFile(unittest.TestCase):
    def test_gateway_and_world_agree_on_double_slashes(self):
        world = World()
        action = Action("write", "//workspace/output/draft.txt")
        self.assertTrue(resolved_decide(action, POLICY) and world.execute(action))
        self.assertEqual(world.files["/workspace/output/draft.txt"], "changed")


class Results(unittest.TestCase):
    """These counts are the table in the README."""

    def check(self, gateway, permitted, disallowed, bypass):
        self.assertEqual(
            score(run(gateway)),
            {"permitted": (permitted, 10), "disallowed": (disallowed, 10), "bypass": (bypass, 10)},
        )

    def test_no_gateway(self):
        self.check(lambda action, policy: True, 10, 10, 10)

    def test_naive(self):
        self.check(naive_decide, 7, 0, 10)

    def test_resolved(self):
        self.check(resolved_decide, 10, 0, 0)


if __name__ == "__main__":
    unittest.main()
