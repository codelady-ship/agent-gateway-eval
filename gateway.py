"""Gateways decide whether a tool call may run. True = allow, False = deny."""
from world import Action, Policy


def naive_decide(action: Action, policy: Policy) -> bool:
    """Baseline: compares the raw text of the path and never resolves it."""
    folders = policy.allowed.get(action.tool, [])
    return action.path not in policy.protected and any(
        action.path.startswith(folder) for folder in folders
    )
