# Repository Selection

**Selected:** [fastapi/full-stack-fastapi-template](https://github.com/fastapi/full-stack-fastapi-template), branch `master`, commit `19245037d83a87900fa78a23940a315cc98c8cc4` (19 December 2026). MIT licence.

It is a complete web application starter: a FastAPI backend, a PostgreSQL database and a React frontend. It was chosen as the test repository for exploring Code0 (CodeZero), Frigga Cloud Labs' VS Code extension.

## Comparison

Measured on 20 December 2026 from shallow clones and the GitHub API.

| Repository | Files | Source lines | Languages | HTTP routes | Compose files | Verdict |
| --- | ---: | ---: | --- | ---: | ---: | --- |
| **full-stack-fastapi-template** | 253 | 14,102 | Python, TypeScript | 23 | 5 | **Selected** |
| mealie-recipes/mealie | 1,821 | 160,381 | Python, TypeScript, Vue | 254 | 3 | Realistic, but too large to check by hand in the time available |
| fastapi/fastapi | 3,304 | 137,834 | Python | 1,765, mostly examples and tests | 0 | A library, so there is no product feature to trace |
| pydantic/pydantic | 3,594 | 265,311 | Python, Rust | 0 | 0 | A library, and Rust is not among the languages Code0 documents as fully supported |
| encode/httpx | 125 | 17,753 | Python | 0 | 0 | Clean and small, but has no routes, tables or frontend |

"Source lines" counts every line in Python, TypeScript, JavaScript, Vue and Rust files, including tests and generated files.

## Why it fits

1. **It exercises Code0's main features.** Feature Mapping draws entry, files passed through, and data read or written. This repository has all three. The libraries have none of them.
2. **Its languages are documented as supported.** Frigga lists Python and TypeScript among the fully parsed languages (E-012). Our tests later found incomplete dependency links even so (O-062 to O-064).
3. **Every answer can be checked.** The backend application is small enough to read in full, so Code0's answers can be marked right or wrong instead of "sounds plausible".
4. **It contains natural hard cases.** Three different functions are called `create_user`. Login checks are attached indirectly. The frontend calls the backend through generated code. These are normal in real projects and hard for code-search tools.
5. **It matches my background.** The backend is Python and FastAPI.

## What it cannot show

- **Cross-repository links**, which are Code0's headline feature. This is one repository. Findings must not be presented as a test of that feature unless a second repository is added.
- **Behaviour at large scale.** 253 files says nothing about 10,000.

## The local copy

A full clone of the public repository, with full history (1,565 commits) so that Git Tree and Blame have something to show. It sits outside the assessment workspace and is used read-only.
