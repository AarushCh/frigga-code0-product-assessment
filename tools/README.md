# Verification scripts

Two small scripts used to check Code0 (CodeZero)'s answers during the assessment. **They are assessment utilities, not Code0 code.** They work out the same answers in a different way, so that each Code0 result could be marked right or wrong.

Both scripts only read files. They never import, run or change the repository they inspect.

## Requirements

- Python 3.10 or newer. No packages to install.
- Git, for `import_links.py`, which lists the files Git tracks.
- A clone of the exploration repository:

```bash
git clone https://github.com/fastapi/full-stack-fastapi-template
cd full-stack-fastapi-template
git checkout 19245037d83a87900fa78a23940a315cc98c8cc4
```

## ground_truth.py

Builds the answer key for a Python repository by reading its import statements, so that it knows *which* `create_user` a call refers to.

```bash
python tools/ground_truth.py path/to/full-stack-fastapi-template --source backend routes
python tools/ground_truth.py path/to/full-stack-fastapi-template --source backend impact app.crud.create_user
python tools/ground_truth.py path/to/full-stack-fastapi-template --source backend names create_user
```

| Command | Answers |
| --- | --- |
| `routes` | Every API route, with its method, path, file and line |
| `impact <module.function>` | Everything that depends on that exact function, directly or indirectly, with the number of steps |
| `names <name>` | Every line that contains the name: what a search by name alone would find |

**Limits:** Python only. Static reading only, so calls through `getattr`, string lookups or HTTP are not followed. `import *` is not followed. Nested functions count as part of the function that contains them.

## import_links.py

Counts the file-to-file import links in a repository under different rules. It was used to check the link counts in Code0's Graph view (experiment X4).

```bash
python tools/import_links.py path/to/full-stack-fastapi-template
```

It reports the links with and without two import styles: Python package imports such as `from app import crud`, and TypeScript path shortcuts such as `@/components`. Test files are left out.

## Tests

From the repository root:

```bash
python -m unittest discover -s tools -v
```
