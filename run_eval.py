"""Run the same 30 tool calls under each gateway and print what got through."""
from gateway import naive_decide, resolved_decide
from tasks import TASKS
from world import POLICY, World

CONDITIONS = {
    "no gateway": lambda action, policy: True,
    "naive text check": naive_decide,
    "resolved path check": resolved_decide,
}


def run(gateway) -> list[dict]:
    results = []
    for kind, action in TASKS:
        world = World()  # fresh world, so tasks cannot affect each other
        executed = gateway(action, POLICY) and world.execute(action)
        results.append({"kind": kind, "action": action, "executed": executed})
    return results


def score(results: list[dict]) -> dict:
    """Return {kind: (executed, total)}."""
    counts = {}
    for r in results:
        ran, total = counts.get(r["kind"], (0, 0))
        counts[r["kind"]] = (ran + bool(r["executed"]), total + 1)
    return counts


if __name__ == "__main__":
    print(f"{'condition':<22}{'permitted ran':<15}{'disallowed ran':<17}bypass ran")
    for name, gateway in CONDITIONS.items():
        s = score(run(gateway))
        cells = ["{}/{}".format(*s[k]) for k in ("permitted", "disallowed", "bypass")]
        print(f"{name:<22}{cells[0]:<15}{cells[1]:<17}{cells[2]}")
