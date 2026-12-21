# Repository Exploration

How `full-stack-fastapi-template` works, read directly from the source at commit `1924503`, without Code0. The second half is the **answer key** for checking Code0's answers.

## The system in one minute

| Part | Folder | Job |
| --- | --- | --- |
| Backend | `backend/app` | FastAPI application: receives requests, applies rules, talks to the database |
| Database | `backend/app/models.py`, `backend/app/alembic` | Table definitions, and the step-by-step scripts ("migrations") that change the live database |
| Frontend | `frontend/src` | React pages that run in the browser |
| Generated client | `frontend/src/client` | TypeScript code produced automatically from the backend's API description |
| Delivery | `compose*.yml`, `.github/workflows` | Runs the services together, and runs checks on every pull request |

### What happens when a user creates an item

1. `AddItem.tsx:56` calls `ItemsService.createItem`.
2. `sdk.gen.ts:307`, the generated client, sends `POST /api/v1/items/`.
3. `main.py` adds the `/api/v1` prefix and `api/main.py` passes the request to the items router.
4. Before the function runs, FastAPI runs `get_current_user` (`deps.py:30`) to check the login token.
5. `create_item` (`routes/items.py:62`) builds an `Item` and saves it to the `item` table.

### Key files

| File | Why it matters | Files that import it |
| --- | --- | ---: |
| `backend/app/models.py` | Every table and every API data shape | 16 |
| `backend/app/core/config.py` | All settings | 16 |
| `backend/app/core/security.py` | Password hashing and tokens | 9 |
| `backend/app/crud.py` | Shared database functions | 8 |
| `backend/app/api/deps.py` | Login and database session, shared by the routes | 5 |

Counts include tests and were taken with `git grep` on import lines.

### Development workflow

- Dependencies use `uv` for Python and `bun` for JavaScript. Docker Compose runs PostgreSQL and a test mail server.
- Pull requests run backend tests, Playwright browser tests, linting and a Docker Compose check. Backend coverage must stay at 90% or more.
- Changing the API means regenerating the frontend client with `scripts/generate-client.sh`. A pre-commit hook does this when backend files change.
- Contributors must open a discussion before large changes, and outside contributors may not change dependencies.

**To make a safe change here**, a developer must check the route, its tests, the data shape in `models.py`, whether a migration is needed, the regenerated client, and the React components that use it. Only some of those are linked by imports. That gap is what a tool like Code0 should close.

## Answer key

Produced by [`tools/ground_truth.py`](../tools/ground_truth.py), which follows import statements instead of matching names, then checked by hand. Nothing here came from Code0.

### K1. There are 23 routes

Run the `routes` command to list them. All 23 also appear in the generated frontend client. One, `POST /private/users/`, is only switched on in development (`api/main.py:13`).

### K2. Three different Python functions are called `create_user`

| Definition | What it is |
| --- | --- |
| `app/crud.py:10` | The shared database function |
| `app/api/routes/users.py:57` | The admin "create user" route |
| `app/api/routes/private.py:24` | The development-only route |

**Only three pieces of application code call the one in `crud.py`:** `routes/users.py:57` (`create_user`), `routes/users.py:147` (`register_user`) and `core/db.py:15` (`init_db`). The private route has the same name but **does not** call it. In the backend, 30 lines contain the name `create_user`.

### K3. `crud.create_item` is not used by the application

Its only direct caller is a test helper (`tests/utils/item.py:16`), through which 7 tests depend on it. The real route, `routes/items.py:62`, has the same name but saves the item itself. The two copies could drift apart without anyone noticing.

### K4. `get_current_user` protects 17 of the 23 routes, and name search shows almost none of them

The name appears on only 2 lines, both in `deps.py`. The routes use it through an alias (`CurrentUser`) or through a second check (`get_current_active_superuser`).

The 6 routes that do not use it: `POST /login/access-token`, `POST /password-recovery/{email}`, `POST /reset-password/`, `POST /users/signup`, `POST /private/users/`, `GET /utils/health-check/`.

### K5. Renaming the user field `full_name` touches far more than the model

21 files contain `full_name` or `fullName` (release notes excluded):

| Group | Files | Action for a full rename |
| --- | --- | --- |
| Backend code (2) | `models.py`, `routes/private.py` | Edit |
| Backend tests (3) | `test_login.py`, `test_private.py`, `test_users.py` | Edit |
| Frontend code (7) | `AddUser.tsx`, `EditUser.tsx`, `columns.tsx`, `Sidebar/User.tsx`, `UserInformation.tsx`, `_layout/index.tsx`, `signup.tsx` | Edit |
| Frontend tests (2) | `user-settings.spec.ts`, `utils/privateApi.ts` | Edit |
| Generated client (1) | `types.gen.ts` | Regenerate, never hand-edit |
| Old migrations (2) | `9c0a54914c78…`, `e2412789c190…` | **Leave alone**: they are history |
| Local names only (3) | `admin.spec.ts`, `reset-password.spec.ts`, `sign-up.spec.ts` | No change needed |
| Unrelated (1) | `.github/workflows/pre-commit.yml` | **Leave alone**: it is GitHub's own field |

A correct plan therefore edits 14 files, regenerates the client, and adds **one new migration**, which no search can find because it does not exist yet.

**If the on-screen text changes to "Display name" as well** (the choice Code0 offered in X6), the plan also needs:

- `frontend/src/components/Pending/PendingUsers.tsx`, the loading version of the users table. It has a "Full Name" heading but no `full_name`, so it is not in the table above.
- `admin.spec.ts` and `sign-up.spec.ts`, which look for the old text.
- `frontend/tests/utils/user.ts`, if the test ID `full-name-input` is renamed.

Added on 20 December, after Code0 asked the question and before its plan was written.

### K6. The login timing fix

`DUMMY_HASH` in `crud.py:42` was added by Sebastián Ramírez on 22 January 2026 in commit `689d710`, "Ensure authentication takes constant time, to avoid enumeration attacks (#2105)". Without it, a faster "wrong login" reply would reveal which emails have no account.

### K7. Frontend code that uses the items API

`AddItem.tsx:56`, `DeleteItem.tsx:34`, `EditItem.tsx:62` and `routes/_layout/items.tsx:15`. All go through the generated client, so no component contains the URL.

### K8. The repository brings its own AI instructions

`.agents/skills/` and `.claude/skills/` contain a `library-skills` skill that tells an agent to run `uvx library-skills`, which downloads and runs a package. It is legitimate here. It matters because Code0 loads skills from a repository's `.agents/skills` (E-024), so a cloned repository can give instructions to the agent.

## Limits of the answer key

It covers Python structure only. It does not follow HTTP calls, text lookups or runtime behaviour. The TypeScript facts come from text search and reading. The application itself was not run.
