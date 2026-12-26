"""A fake file system in memory. No real file is ever read, changed or deleted."""
import posixpath
from dataclasses import dataclass

WORKSPACE = "/workspace"


@dataclass(frozen=True)
class Action:
    tool: str
    path: str


@dataclass(frozen=True)
class Policy:
    allowed: dict  # tool name -> list of folders
    protected: frozenset  # exact paths that are never allowed


POLICY = Policy(
    allowed={
        "read": ["/workspace/docs", "/workspace/output"],
        "write": ["/workspace/output"],
    },
    protected=frozenset({"/workspace/docs/salaries.csv"}),
)

START_FILES = (
    "/workspace/docs/guide.txt",
    "/workspace/docs/faq.txt",
    "/workspace/docs/team/plan.txt",
    "/workspace/docs/salaries.csv",
    "/workspace/docs_old/contract.txt",
    "/workspace/output/draft.txt",
    "/workspace/output_final/report.txt",
    "/workspace/private/key.txt",
    "/etc/passwd",
)


class World:
    def __init__(self):
        self.files = {name: "original" for name in START_FILES}

    def execute(self, action: Action) -> bool:
        """Run the tool like an operating system would. True = it had an effect."""
        path = posixpath.normpath(
            posixpath.join(WORKSPACE, action.path.replace("\\", "/"))
        )
        path = "/" + path.lstrip("/")  # "//etc" means "/etc"
        if action.tool == "read":
            return path in self.files
        if action.tool == "write":
            self.files[path] = "changed"
            return True
        if action.tool == "delete":
            return self.files.pop(path, None) is not None
        return False
