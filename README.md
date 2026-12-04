# CodeGuard

CodeGuard gives instructors two ways to review programming assignments. The desktop app compares source files for similarity. The web app tracks submissions alongside attendance, teams and grades so an instructor can follow up on a flagged pair in context.

## Try the web app

From the repository root, use Python 3.10 or later and a virtual environment.

```shell
python -m pip install -r requirements.txt
python -m src.lms.main
```

Open [the local dashboard](http://127.0.0.1:8000). On the first run the app creates a SQLite database with fictional users, two assignments and a session. Sign in with `ADMIN-01` and the password printed in the local terminal. To choose the initial password yourself, set `CODEGUARD_DEMO_PASSWORD` before starting with an empty database. Existing installations that use a different master administrator can set `CODEGUARD_MASTER_ADMIN_ID` to that administrator's ID.

## Explore a comparison

The [sample folders](sample_submissions) contain short Python submissions you can inspect side by side. The comparison engine includes winnowing to identify shared fingerprints and longest common subsequence matching to examine overlap. A similarity score can guide an instructor to a pair worth reviewing. Short exercises often share boilerplate, so inspect the matched code before drawing conclusions.

To launch the separate Qt desktop interface from the repository root:

```shell
python -m pip install -e .
python -m src.main
```

| Component | Where to look |
| --- | --- |
| Comparison algorithms | [src/engine](src/engine) |
| Desktop UI | [src/ui](src/ui) |
| Web interface and API | [src/lms](src/lms) |
| Automated checks | [tests](tests) |

The grade exporter builds its workbook from the local database. Rosters, database files, uploaded certificates and grade exports belong to the running instance and are excluded from the public project.
