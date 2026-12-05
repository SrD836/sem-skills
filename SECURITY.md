# Security

## Reporting a problem

If you find a security problem in this repository, such as a skill that could make an assistant leak a secret, run something unsafe, or a script that behaves in an unexpected way, report it privately through the repository's Security tab ("Report a vulnerability") and not in a public issue. Include what you saw, the files involved and how to reproduce it. Please do not publish details until it is fixed. A wrong or outdated statement in a skill (a date, a version, an algorithm name) is not a security issue: open a normal issue.

## What the skills do and do not do

- The skills are text files that your own assistant reads. They contain no keys, tokens or credentials.
- They have no telemetry and make no network calls. Nothing is sent to us.
- The maintenance scripts in `scripts/` use only the Python standard library. `check_links.py` sends plain GET and HEAD requests to the links in the Markdown files; `run_eval.py` and `run_trigger.py` start the Claude Code CLI with no user settings and no connectors. None of them is part of an installed skill.
- They tell the assistant never to print keys, secrets or tokens found in your files. They report the type and the location only.
- The helper script `scan_crypto.py` is Python 3 with no dependencies. It reads files in the folder you give it, prints `file:line`, a type and the matched keyword, and never prints the line. It writes nothing and opens no connections.

## Your part

Read a skill before you install it, as you would any script. Keep real keys and passwords out of chat versions: they tell the assistant to ignore any private key you paste, and you should not paste one.
