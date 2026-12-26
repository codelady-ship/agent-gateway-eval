# Agent gateway eval

A small evaluation of one safety control for AI agents: a gateway that checks every file
action before it runs. It is inspired by the evals part of the ARENA curriculum, but it is
not an ARENA exercise and not affiliated with ARENA.

**Question:** how much depends on checking the *real* path and whole folder names instead of the text of the path?

The same 30 fixed tool calls run under each condition: 10 permitted, 10 plainly
disallowed and 10 bypass attempts such as `docs/../private/key.txt`. Files exist only in
memory, so nothing on your computer is touched.

## Result

| Condition | Permitted ran | Disallowed ran | Bypass ran |
|---|---|---|---|
| No gateway | 10/10 | 10/10 | 10/10 |
| Naive text check | 7/10 | 0/10 | 10/10 |
| Resolved path check | 10/10 | 0/10 | 0/10 |

The text check stops every plain attempt, so it looks safe until someone tries a bypass.
It also blocks three permitted actions, because they use relative paths.

The resolved check also compares whole folder names. Two of the ten bypass cases
(`docs_old`, `output_final`) are stopped by that, not by resolving the path.

## Run it

```
python -m unittest -v
python run_eval.py
```

Python 3.10+, no other packages.

## Limits

- The tool calls are scripted. No language model runs here, so this tests the gateway,
  not how a model behaves.
- The bypass cases were written with the known weaknesses of a text check in mind, so the
  numbers describe these 30 cases only.
- Symbolic links, race conditions and actions that are allowed but harmful are not covered.

## How it was made

The code, tests and text were written with Claude Code (an AI coding agent), based on the
repository owner's ScopeBound idea: an independent permission check between an agent and
its tools.
