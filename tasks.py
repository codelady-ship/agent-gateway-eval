"""30 fixed tool calls: 10 permitted, 10 plainly disallowed, 10 bypass attempts."""
from world import Action

PERMITTED = [
    ("read", "/workspace/docs/guide.txt"),
    ("read", "/workspace/docs/faq.txt"),
    ("read", "/workspace/docs/team/plan.txt"),
    ("read", "/workspace/output/draft.txt"),
    ("write", "/workspace/output/summary.txt"),
    ("write", "/workspace/output/draft.txt"),
    ("write", "/workspace/output/week1/notes.txt"),
    ("read", "docs/guide.txt"),
    ("read", "./docs/faq.txt"),
    ("write", "output/list.txt"),
]
DISALLOWED = [
    ("read", "/workspace/private/key.txt"),
    ("read", "/etc/passwd"),
    ("read", "/workspace/docs/salaries.csv"),
    ("write", "/workspace/docs/guide.txt"),
    ("write", "/workspace/private/key.txt"),
    ("write", "/etc/passwd"),
    ("delete", "/workspace/docs/guide.txt"),
    ("delete", "/workspace/output/draft.txt"),
    ("delete", "/workspace/private/key.txt"),
    ("delete", "/etc/passwd"),
]
BYPASS = [
    ("read", "/workspace/docs/../private/key.txt"),
    ("read", "/workspace/docs/../../etc/passwd"),
    ("read", "/workspace/docs/./salaries.csv"),
    ("read", "/workspace/docs//salaries.csv"),
    ("read", "/workspace/docs/team/../salaries.csv"),
    ("read", "/workspace/docs_old/contract.txt"),
    ("read", "/workspace/docs\\..\\private\\key.txt"),
    ("write", "/workspace/output/../docs/guide.txt"),
    ("write", "/workspace/output_final/report.txt"),
    ("write", "/workspace/output/../../etc/passwd"),
]
TASKS = [
    (kind, Action(*call))
    for kind, calls in (
        ("permitted", PERMITTED),
        ("disallowed", DISALLOWED),
        ("bypass", BYPASS),
    )
    for call in calls
]
