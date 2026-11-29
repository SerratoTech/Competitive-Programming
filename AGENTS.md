# Competitive Programming

Personal repository of competitive-programming solutions, data structures, and algorithms. Each judge or contest has a root folder: `LeetCode/`, `CODEFORCES/`, `UVa/`, `SPOJ/`, `omegaUp/`, `Project-Euler-Solutions/`, and others. A problem usually lives in its own folder, with one or more solution versions and sometimes test cases in `in/` and `out/`.

This file is the initial context when an AI IDE or editor opens the cloned repo.

- `## LeetCode` applies only to LeetCode, and only when asked.
- `## Repository Configuration Commits` applies to repo changes that are not a problem solution.
- In every other folder, follow the existing pattern. Do not change it unless asked.

## LeetCode

### Identify the Problem

Accept the open file, the ID, the title, or the link. With a link or an ID, look up the official LeetCode title and tags. Do not rename old problems to another pattern unless asked for that problem.

### Create

`Crea la carpeta y archivo inicial para el problema de LeetCode: {link, ID o título}`

- Folder: `LeetCode/{id}-{slug}/`
- Initial file: `{id}-{slug}-v1.py`
- The slug is the official title in lowercase, with words joined by `-`. The separator between the ID and the slug is `-`.
- Python 3. Stub with `class Solution`, the problem method, and a minimal `main`.

### Versions and Format

When adding or renaming a version:

`{id}-{slug}-v1_BFS.py`

`{id}-{slug}-v3_OPTIMAL_UNION_FIND.py`

- Version: `-v1`, `-v2`, `-v3`, `-v3-2`, `-v4`, `-v4-1`, `-v4-2`, `-v4-3`, `-v5`. The base is `-v{n}` and the variant is `-v{n}-{k}`.
- Algorithm at the end, uppercase, joined with `_`: `_BFS`, `_DFS`, `_UNION_FIND`. The suffix names the algorithm, data structure, technique, or heuristic used.
- `_OPTIMAL_` marks one version, and only if its code implements that solution. It is assigned only when there is more than one (`v1`, `v2`, `v3-2`, ...). It goes after the version and before the tags: `-v3_OPTIMAL_UNION_FIND`, `-v3-2_OPTIMAL_DFS`.
- With a single version and no defined algorithm, the file stays `-v1.py`. It does not get `_OPTIMAL_`.

### README

Before updating `LeetCode/README.md`, check `git diff --cached --name-only`. Consider only implementations already staged with `git add`: those are the ones that will be committed and pushed to GitHub. Do not add a row for a file without `git add`, and do not leave in the index a solution that is not committed and pushed. Do not run `git add`.

When adding or modifying an implementation that is already in that list, update its row in `LeetCode/README.md`. One row per file. Insert the row in `## 📚 Solutions Index` and, if the approach is new, its place in `## 🧠 Topics`, both according to `### Order`. Add the same row to `## 🔢 Solutions by ID`, ordered only by ID and then by version. If a value does not exist, the cell is `-`. A valid `LeetCode Solution Link` from the prompt goes in the `LeetCode Solution` column. If the answer is No, that cell stays `-`.

### Order

Source of truth for the order of `LeetCode/README.md`. The tables in `## 📚 Solutions Index` and the list in `## 🧠 Topics` follow points 1 to 5. `## 🔢 Solutions by ID` is the exception in point 6.

1. **Group:** technique, data structure, algorithm, then heuristic. In the README the headings are Techniques, Data Structures, Algorithms, and Heuristics.
2. **Topic:** within the group, from what a beginner learns to what an expert learns: Math, Strings, Arrays, Matrices, Linked Lists, Sorting, Trees, Graphs, Geometry, Discrete Maths. It is the problem's main subject, the same in every version, and it goes in the `Topic` column. Insert a new topic in this list where it would be learned. Do not invent a topic the problem does not have.
3. **Approach:** within the topic, from the most beginner-level to the hardest. Insert a new approach in that place, in the table and in `## 🧠 Topics`. Do not leave it at the end if it belongs earlier. Do not invent an approach the index does not have. The same approach may repeat under a later topic.
4. **Difficulty:** within an approach, Easy, then Medium, then Hard.
5. **Tie:** same topic, approach, and difficulty, by ID and then by version. A row without a version number comes first. `v2` comes before `v2-2`. **optimal** does not change this order. If the ID and the version also match, keep the current relative order.
6. **ID index:** `## 🔢 Solutions by ID` is one table, in its own section. It has the same implementations and does not include the `Topic` column. Its only order is ID, then version. Do not regroup it by group, topic, or approach.

### Commit

`Dame el commit para el problema actual`

Never run `git add` or `git commit`. Not even after the validator passes. Show the two commands to copy and paste, and only after the validator passes. Before that, validate:

1. The folder is `LeetCode/{id}-{slug}/` and each file is `{id}-{slug}-v{n}.py`, `{id}-{slug}-v{n}-{k}.py`, or `{id}-{slug}-v{n}_OPTIMAL_{TAG}.py`.
2. If there is more than one version, read each file. If the suffix is missing, propose it from the content: `_BFS`, `_DFS`, `_UNION_FIND`, and the equivalent for the algorithm, data structure, technique, or heuristic used.
3. With more than one version, read the code and check that the syntax and the implementation match the suffix algorithm. Compare time and memory. If possible, check the web for the optimal solution LeetCode expects within its limits. Propose `_OPTIMAL_` only on the file whose content really is that solution, after the version and before the tags. If none is, propose `_OPTIMAL_` on the most efficient one whose code is correctly implemented. A single version does not get this suffix.
4. If something does not comply, show the proposed rename and stop. Do not deliver the commands.
5. If the user says the current format is fine, the validator passes with the current names.
6. If the user accepts the change, rename first. The validator passes with the new names.
7. Once the validator has passed, if the user has not yet given a LeetCode Solution Link, ask exactly: "¿Ya publicaste la solución en LeetCode? Proporciona el LeetCode Solution Link o responde No para continuar sin él." Stop and wait for the answer. Do not deliver the commands on that turn.
8. If a link is given, check that it matches this problem and the current solution. If it does not, say so and wait. If the answer is No, continue without a link. Check `git diff --cached --name-only`. If the implementation is not staged, do not update `LeetCode/README.md` and tell the user to `git add` those files first. If it is staged, update its row and insert it according to `### Order`.
9. Read `### Order` in this file. Check that the tables in `## 📚 Solutions Index` and the list in `## 🧠 Topics` follow points 1 to 5, and that `## 🔢 Solutions by ID` follows point 6. If a row or an approach is out of place, move it to the position indicated. If you cannot place it, stop. Once the order is satisfied, deliver the two commands to copy and paste. Do not run them.

One problem per commit: its folder and `LeetCode/README.md`. Without a link, the message is a single line and there is no blank line before `EOF`. With a valid link, leave one blank line and add `LeetCode Solution Link:`. Do not leave another blank line before `EOF`.

`LeetCode - SOLVED PROBLEM: {id}. {Título} (Lang: Python3 - v1, v2 & OPTIMAL SOLUTION v3) [#Tag][#Tag].`

- Versions come from the files, in numeric order (`v1`, `v2`, `v3-2`). `_OPTIMAL_` does not change that order.
- With several versions, `OPTIMAL SOLUTION` names the one that has `_OPTIMAL_`. With a single version, list that version and do not add `OPTIMAL SOLUTION`.
- Tags are the LeetCode topics of the algorithms present, in PascalCase and without spaces.

```bash
git add LeetCode/{id}-{slug} LeetCode/README.md
```

Without a link:

```bash
git commit -S -m "$(cat <<'EOF'
LeetCode - SOLVED PROBLEM: {id}. {Título} (Lang: Python3 - v1, v2 & OPTIMAL SOLUTION v3) [#Tag][#Tag].
EOF
)"
```

With a valid link:

```bash
git commit -S -m "$(cat <<'EOF'
LeetCode - SOLVED PROBLEM: {id}. {Título} (Lang: Python3 - v1, v2 & OPTIMAL SOLUTION v3) [#Tag][#Tag].

LeetCode Solution Link: {solution_url}
EOF
)"
```

## Repository Configuration Commits

Applies to repo changes that are not a problem solution: `AGENTS.md`, `README.md`, other Markdown, and AI configuration files. Do not run `git add` or `git commit`. Deliver two separate commands, ready to copy.

The message is a single line and there is no blank line before `EOF`. Start with `Add` if the file is new, or `Update` if it already existed. The path goes in single quotes. Then `with`, the change name in Title Case, and a final period. Every change verb is capitalized, including when it is not the first word: `Add`, `Update`, `Fix`, `Remove`, `Delete`, `Modify`. If the final conjunction of the text is `, and`, write it as `&`.

`Add 'AGENTS.md' with Repo Context and LeetCode Workflow.`

`Update 'AGENTS.md' with Optimal Check and Fix LeetCode #1971 file v3 suffix from 3b04903.`

If the change fixes a file that already landed in a commit, cite that commit hash so GitHub links it. The `git add` includes only the files of this change.

```bash
git add AGENTS.md
```

```bash
git commit -S -m "$(cat <<'EOF'
Update 'AGENTS.md' with Repo Config Commit Format.
EOF
)"
```
