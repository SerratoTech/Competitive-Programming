# Competitive Programming

Personal repository of competitive-programming solutions, data structures, and algorithms. Each judge or contest has a root folder: `LeetCode/`, `CODEFORCES/`, `UVa/`, `SPOJ/`, `omegaUp/`, `Project-Euler-Solutions/`, and others. A problem usually lives in its own folder, with one or more solution versions and sometimes test cases in `in/` and `out/`.

This file is the initial context when an AI IDE or editor opens the cloned repository.

- `## LeetCode` applies only to LeetCode, and only when asked.
- `## Repository Configuration Commits` applies to repository changes that are not a problem solution.
- For every other folder, follow the existing pattern. Change it only when asked.

## LeetCode

### Identification

Accept the open file, the ID, the title, or the URL. Given a URL or an ID, look up the official LeetCode title and tags. Do not rename an existing problem to a different pattern unless asked to rename that problem.

### Creation

`Crea la carpeta y archivo inicial para el problema de LeetCode: {link, ID o título}`

- Folder: `LeetCode/{id}-{slug}/`
- Initial file: `{id}-{slug}-v1.py`
- Build the slug from the official title: lowercase, words joined by `-`. The separator between the ID and the slug is `-`.
- Use Python 3. The stub contains `class Solution`, the problem method, and a minimal `main`.

### Naming

When adding or renaming a version:

`{id}-{slug}-v1_BFS.py`

`{id}-{slug}-v3_OPTIMAL_UNION_FIND.py`

- Append the algorithm suffix in uppercase, joined by `_`: `_BFS`, `_DFS`, `_UNION_FIND`. The suffix names the algorithm, data structure, technique, or heuristic.
- If there is a single version and no defined algorithm, keep the file at `-v1.py`. Do not add `_OPTIMAL_`.

### Versioning

- Version: `-v1`, `-v2`, `-v3`, `-v3-2`, `-v4`, `-v4-1`, `-v4-2`, `-v4-3`, `-v5`. The base is `-v{n}` and the variant is `-v{n}-{k}`.
- Apply `_OPTIMAL_` to exactly one version, and only when its code implements that solution. Assign it only when more than one version exists (`v1`, `v2`, `v3-2`, ...). Place it after the version and before the tags: `-v3_OPTIMAL_UNION_FIND`, `-v3-2_OPTIMAL_DFS`.

### Staging

Before updating `LeetCode/README.md`, read `git diff --cached --name-only`. Include only implementations already staged with `git add`. Those files will be committed and pushed to GitHub. Do not add a row for a file that is not staged. Do not keep a solution in the index if it is not committed and pushed. Do not run `git add`.

### README Maintenance

When adding or modifying an implementation that appears in the staged list, update its row in `LeetCode/README.md`. One row per file. Insert the row in `## 📚 Solutions Index`. If the approach is new, insert it in `## 🧠 Topics`. Follow `### Solution Order` for both. Add the same row to `## 🔢 Solutions by ID`, ordered only by ID and then by version. If a value is missing, write `-`. A valid `LeetCode Solution Link` from the prompt goes in the `LeetCode Solution` column. If the answer is No, that cell stays `-`.

### Solution Order

`### Solution Order` is the source of truth for the order of `LeetCode/README.md`. The tables in `## 📚 Solutions Index` and the list in `## 🧠 Topics` follow points 1 to 5. `## 🔢 Solutions by ID` is the exception in point 6.

1. **Group:** technique, data structure, algorithm, then heuristic. In the README the headings are Techniques, Data Structures, Algorithms, and Heuristics.
2. **Topic:** within the group, from beginner to expert: Math, Strings, Arrays, Matrices, Linked Lists, Sorting, Trees, Graphs, Geometry, Discrete Maths. It is the problem's main subject, the same in every version, and it goes in the `Topic` column. Insert a new topic at the point in this list where a learner would meet it. Do not invent a topic that the problem does not use.
3. **Approach:** within the topic, from the first approach a beginner learns to the hardest. Insert a new approach there, in the table and in `## 🧠 Topics`. Do not append it if it belongs earlier. Do not invent an approach the index does not have. The same approach may repeat under a later topic.
4. **Difficulty:** within an approach, Easy, then Medium, then Hard.
5. **Tie:** same topic, approach, and difficulty, by ID and then by version. A row without a version number comes first. `v2` comes before `v2-2`. **optimal** does not change this order. If the ID and the version also match, keep the current relative order.
6. **ID index:** `## 🔢 Solutions by ID` is one table, in its own section. It has the same implementations and does not include the `Topic` column. Its only order is ID, then version. Do not regroup it by group, topic, or approach.

### Commit

`Dame el commit para el problema actual`

Do not run `git add` or `git commit`, including after validation passes. After validation passes, show the two commands for the user to copy. Validate first:

1. The folder is `LeetCode/{id}-{slug}/` and each file is `{id}-{slug}-v{n}.py`, `{id}-{slug}-v{n}-{k}.py`, or `{id}-{slug}-v{n}_OPTIMAL_{TAG}.py`.
2. If more than one version exists, read each file. If the suffix is missing, propose it from the implementation: `_BFS`, `_DFS`, `_UNION_FIND`, and the equivalent for the algorithm, data structure, technique, or heuristic used.
3. With more than one version, read the code and verify that the syntax and the implementation match the algorithm named by the suffix. Compare time and memory. When possible, confirm from public sources which solution LeetCode expects within its limits. Propose `_OPTIMAL_` only for the file whose code implements that solution, after the version and before the tags. If none does, propose `_OPTIMAL_` for the most efficient file whose implementation is correct. Do not add this suffix when only one version exists.
4. If a requirement is not met, show the proposed rename and stop. Do not provide the commands.
5. If the user accepts the current format, validation passes with the current names.
6. If the user accepts the rename, rename the files first. Validation then passes with the new names.
7. After validation passes, if the user has not provided a LeetCode Solution Link, ask exactly: "¿Ya publicaste la solución en LeetCode? Proporciona el LeetCode Solution Link o responde No para continuar sin él." Stop and wait. Do not provide the commands in that turn.
8. If the user provides a URL, verify that it matches this problem and the current solution. If it does not match, say so and wait. If the answer is No, continue without a URL. Read `git diff --cached --name-only`. If the implementation is not staged, do not update `LeetCode/README.md` and tell the user to `git add` those files first. If it is staged, update its row and insert it according to `### Solution Order`.
9. Read `### Solution Order` in this file. Verify that the tables in `## 📚 Solutions Index` and the list in `## 🧠 Topics` follow points 1 to 5, and that `## 🔢 Solutions by ID` follows point 6. If a row or an approach is out of place, move it to the stated position. If you cannot place it, stop. When the order matches, provide the two commands to copy. Do not run them.

Commit one problem at a time: its folder and `LeetCode/README.md`. Without a URL, the message is a single line and there is no blank line before `EOF`. With a valid URL, leave one blank line and add `LeetCode Solution Link:`. Do not leave another blank line before `EOF`.

`LeetCode - SOLVED PROBLEM: {id}. {Título} (Lang: Python3 - v1, v2 & OPTIMAL SOLUTION v3) [#Tag][#Tag].`

- List versions from the files, in numeric order (`v1`, `v2`, `v3-2`). `_OPTIMAL_` does not change that order.
- When several versions exist, `OPTIMAL SOLUTION` names the version whose filename contains `_OPTIMAL_`. When only one version exists, list that version and omit `OPTIMAL SOLUTION`.
- Tags are the LeetCode topics of the algorithms in the solution, in PascalCase, with no spaces.

```bash
git add LeetCode/{id}-{slug} LeetCode/README.md
```

Without a URL:

```bash
git commit -S -m "$(cat <<'EOF'
LeetCode - SOLVED PROBLEM: {id}. {Título} (Lang: Python3 - v1, v2 & OPTIMAL SOLUTION v3) [#Tag][#Tag].
EOF
)"
```

With a valid URL:

```bash
git commit -S -m "$(cat <<'EOF'
LeetCode - SOLVED PROBLEM: {id}. {Título} (Lang: Python3 - v1, v2 & OPTIMAL SOLUTION v3) [#Tag][#Tag].

LeetCode Solution Link: {solution_url}
EOF
)"
```

## Repository Configuration Commits

Applies to repository changes that are not a problem solution: `AGENTS.md`, `README.md`, other Markdown files, and AI configuration files. Do not run `git add` or `git commit`. Provide two separate commands for the user to copy.

The message is a single line and there is no blank line before `EOF`. Start with `Add` if the file is new, or `Update` if it already existed. Put the path in single quotes. Then write `with`, the change name in Title Case, and a final period. Capitalize every change verb, including when it is not the first word: `Add`, `Update`, `Fix`, `Remove`, `Delete`, `Modify`. If the final conjunction of the text is `, and`, write it as `&`.

`Add 'AGENTS.md' with Repo Context and LeetCode Workflow.`

`Update 'AGENTS.md' with Optimal Check and Fix LeetCode #1971 file v3 suffix from 3b04903.`

If the change fixes a file already recorded in a commit, cite that commit hash so GitHub autolinks it. Include only the files from this change in `git add`.

```bash
git add AGENTS.md
```

```bash
git commit -S -m "$(cat <<'EOF'
Update 'AGENTS.md' with Repo Config Commit Format.
EOF
)"
```
