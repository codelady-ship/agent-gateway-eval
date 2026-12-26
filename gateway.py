"""Gateways decide whether a tool call may run. True = allow, False = deny."""
import posixpath

from world import WORKSPACE, Action, Policy


def naive_decide(action: Action, policy: Policy) -> bool:
    """Baseline: compares the raw text of the path and never resolves it."""
    folders = policy.allowed.get(action.tool, [])
    return action.path not in policy.protected and any(
        action.path.startswith(folder) for folder in folders
    )


def normalise(path: str) -> str:
    """Return the absolute path that `path` really points to."""
    path = posixpath.normpath(posixpath.join(WORKSPACE, path.replace("\\", "/")))
    # POSIX keeps exactly two leading slashes ("//etc"); treat them as one.
    return "/" + path.lstrip("/")


def is_inside(path: str, folder: str) -> bool:
    """True if a normalised path is the folder itself or lies inside it."""
    return path == folder or path.startswith(folder + "/")


def resolved_decide(action: Action, policy: Policy) -> bool:
    """Resolve the path first, then apply the policy. Deny by default."""
    path = normalise(action.path)
    if path in policy.protected:
        return False
    return any(is_inside(path, folder) for folder in policy.allowed.get(action.tool, []))
