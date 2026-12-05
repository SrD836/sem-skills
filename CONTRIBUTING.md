# Contributing

## Start a new skill

```
python scripts/new_skill.py semname
```

This copies [`template/`](template) into `plugins/semname/`, `evals/semname/` and `chat/semname.md`. Edit every file and delete every sentence that explains the template. Then run `python scripts/sync_marketplace.py --add-new` and `python scripts/validate.py`.

## Naming

Every skill name starts with `sem`, followed by a short original name related to the topic (`semqcrypt`, `semdynamo`). Use lowercase letters, digits and hyphens, at most 64 characters. The folder name, the `name` in the `SKILL.md` header and the plugin name must be identical. A command must never have the same name as its skill; name it after the job (`/semcicero:plan-audience`).

## Structure

```
plugins/<skill>/
  .claude-plugin/plugin.json
  README.md
  EVIDENCE.md                   every claim, number and rule, next to its source
  LICENSE
  skills/<skill>/SKILL.md
  skills/<skill>/references/    (optional)
  skills/<skill>/scripts/       (optional, standard library only, with a test)
chat/<skill>.md                 paste-in version for chat assistants
evals/<skill>/                  cases, criteria, answers, grades, trigger_eval.json, results.json, run.md
examples/<skill>/README.md      one real case with and without the skill (optional)
```

## Descriptions

The description is what the assistant reads on every session to decide whether to load the skill. Keep it at 700 characters or fewer: one sentence on what the skill does, then "Use when" with three or four phrases a user would really say, then a short "Do not use for". The "Use when" clause must start within the first 40% of the text, and the method does not belong in it.

Write the description once, in `plugins/<skill>/.claude-plugin/plugin.json`, and copy the same text into the `SKILL.md` header. Then run `python scripts/sync_marketplace.py`, which copies the description and version into `.claude-plugin/marketplace.json`. `validate.py` fails if they differ.

The `SKILL.md` header allows only `name`, `description` (1024 characters at most), `license`, `allowed-tools`, `metadata` and `compatibility`. Keep `SKILL.md` under about 250 lines and put detail in `references/`. Write everything in US English, except `i18n/README.es.md`. Links inside a plugin README to `evals/`, `assets/` or `chat/` use the absolute GitHub URL, so they still work in an installed copy.

## Versions

There are two kinds, and they move separately:

- Plugin version: `version` in `plugins/<skill>/.claude-plugin/plugin.json`. Raise the minor number when the method changes and the patch number when only text changes.
- Repository version: the newest heading in `CHANGELOG.md`. `metadata.version` in `marketplace.json` follows it. Raise it when a release is cut, and tag the commit (`v1.7.0`) so people can pin it.

## Inspired by

Technical skills start from two or three good tools or skills, credited under "Inspired by" in the plugin README with name, link and license. Take ideas and structure, not text or code. If you adapt something, say what you took from it. Never copy a file.

## Before you open a pull request

1. Run `python scripts/validate.py`. It checks headers, JSON files, versions, source paths, description rules and every relative link in the Markdown files. It must print `OK`.
2. Run `python scripts/sync_marketplace.py --check`, `python scripts/build_readme_table.py --check` and `python -m unittest discover -s scripts -p "test_*.py"`. A script you add needs a test next to the others.
3. If you changed a skill, run its cases (`evals/<skill>/run.md`) with and without it, and the trigger test (`python scripts/run_trigger.py <skill>`). Record the result in `evals/<skill>/results.json` and say in its README whether the round is independent. One run per case is fine if you say so.
4. Run `python scripts/check_links.py`. A 403, 405 or 429 is tolerated; a 404 is not.
5. Keep secrets, personal data, local paths and telemetry out of every file. Skills must never print keys they find.
6. Add a line to `CHANGELOG.md`.
