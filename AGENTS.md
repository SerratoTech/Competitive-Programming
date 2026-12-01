# Competitive Programming

Personal repository of competitive-programming solutions, data structures, and algorithms. Each judge or contest has a top-level directory: `LeetCode/`, `CODEFORCES/`, `UVa/`, `SPOJ/`, `omegaUp/`, `Project-Euler-Solutions/`, and others. A problem is stored in its own directory, with one or more solution versions and sometimes test cases in `in/` and `out/`.

This file is the initial context when an AI IDE or editor opens the cloned repository.

- `## LeetCode` applies only to LeetCode, and only when asked.
- `## Repository Configuration Commits` applies to repository changes that are not a problem solution.
- For every other directory, follow the existing pattern. Change it only when asked.

## Repository Safety

Use this section from `### Commit Workflow` and from `## Repository Configuration Commits`.

Read `git status --short` and `git diff --cached --name-status`. Do not run `git add`, `git commit`, `git push`, or any command that reverts or discards the user's changes.

The commands may include only the files in the requested scope. Leave every other change untouched, including untracked files outside that scope.

If `git diff --cached --name-status` lists a path outside the scope, or `git status --short` shows an unmerged path, tell the user what is outside the scope and stop. Do not provide the commands.

## LeetCode

Follow `## Workflow Diagram Sync`.

### Problem Identification

Accept the open file, the ID, the title, or the URL. Given a URL or an ID, look up the official LeetCode title and tags. Do not rename an existing problem to a different pattern unless asked to rename that problem.

### Problem Creation

Creation is requested when the user gives a LeetCode link, ID, or title and means to start work on that problem (Spanish or English). Treat these the same as an explicit scaffold request:

- `Crea la carpeta y archivo inicial para el problema de LeetCode: {link, ID o título}`
- `Voy a empezar a resolver: {link, ID o título}` (and close variants: *voy a resolver*, *empezaré*, *empezar a resolver*, and the same intent with URL only)
- `Create the folder and initial file for LeetCode problem: {link, ID, or title}`
- `I'm going to start solving: {link, ID, or title}` (and close variants: *going to solve*, *starting on*, *I'll solve*, and the same intent with URL only)

Follow `### Problem Identification` to resolve the official title and ID. Then create only the scaffold below. Do not update `LeetCode/README.md` and do not run the commit workflow unless the user asks.

**Agent reply after creation:** state the problem ID, official title, folder path, and initial file path (and the language or extension used). State whether the file contains the official LeetCode snippet or is empty. Stop there. Do not give solution ideas, approaches, algorithms, hints, complexity, difficulty commentary, tag lists, or links beyond the problem URL the user already gave. Answer those only if the user asks later.

**Scaffold rules**

- Folder: `LeetCode/{id}-{slug}/`
- Build the slug from the official title: lowercase, words joined by `-`. The separator between the ID and the slug is `-`.
- Initial version is always `v1` in the filename (`### File Naming` applies when adding more versions).
- **Language:** Python 3 and `{id}-{slug}-v1.py` by default. If the user names another language, use the matching extension on the same pattern (for example `{id}-{slug}-v1.cpp`, `{id}-{slug}-v1.java`).
- **Starter code:** Copy the official LeetCode editor snippet for that language. Take it from the problem page or from that problem's `codeSnippets` (`python3` by default). Write that text unchanged. Do not infer a signature, add `pass`, add `main`, uncomment the judge's types, or otherwise rewrite the snippet.
- **If the official snippet cannot be retrieved:** leave the file empty. Do not invent a stub.
- **If the directory already exists:** create `v1` only when that file is missing. Do not overwrite an existing implementation file.

**Out of scope for creation:** implementing the problem, renaming versions, `_OPTIMAL_`, suffix tags, or commit commands (`### Commit Workflow`).

### File Naming

This section is the only source of truth for LeetCode solution filenames. `### Solution Versioning` and `### Commit Workflow` use it. Do not restate the patterns elsewhere.

When adding or renaming a version, the file is one of:

```text
{id}-{slug}-v{n}.py
{id}-{slug}-v{n}-{k}.py
{id}-{slug}-v{n}_{TAG}.py
{id}-{slug}-v{n}-{k}_{TAG}.py
{id}-{slug}-v{n}_OPTIMAL_{TAG}.py
{id}-{slug}-v{n}-{k}_OPTIMAL_{TAG}.py
```

`{id}-{slug}-v1_BFS.py`

`{id}-{slug}-v3_OPTIMAL_UNION_FIND.py`

- `{TAG}` is the algorithm suffix, uppercase, joined by `_`: `_BFS`, `_DFS`, `_UNION_FIND`. It names the algorithm, data structure, technique, or heuristic.
- If there is a single version and no defined algorithm, keep the file at `-v1.py`. Do not add `_OPTIMAL_`.

### Solution Versioning

- Version: `-v1`, `-v2`, `-v3`, `-v3-2`, `-v4`, `-v4-1`, `-v4-2`, `-v4-3`, `-v5`. The base is `-v{n}` and the variant is `-v{n}-{k}`.
- Apply `_OPTIMAL_` to exactly one version, and only when its code implements that solution. Assign it only when more than one version exists (`v1`, `v2`, `v3-2`, ...). Place it after the version and before the tags: `-v3_OPTIMAL_UNION_FIND`, `-v3-2_OPTIMAL_DFS`. The filename then matches `### File Naming`.

### Staging

Show `git add` only at step 11 of `### Commit Workflow`, after `LeetCode/README.md` is updated. The command includes `LeetCode/{id}-{slug}` and `LeetCode/README.md`, and no other path. Follow `## Repository Safety`. The user runs that `git add`, then the suggested `git commit`, and then pushes to GitHub.

### README Maintenance

These rules apply only to `LeetCode/README.md`. They do not apply to the repository root `README.md` or to any other README.

When preparing the commit, update the row for each implementation of that problem. One row per file in `## 📚 Solutions Index` and the same row in `## 🔢 Solutions by ID`. If the approach is new, insert it in `## 🧠 Topics`. Follow `### Solution Ordering`. If a value is missing, write `-`. A valid `LeetCode Solution Link` from the prompt goes in the `LeetCode Solution` column. If the answer is No, keep a LeetCode Solution URL already recorded in `LeetCode/README.md`. Write `-` only when that cell has no previous link.

Keep `## 📚 Solutions Index`, `## 🧠 Topics`, and `## 🔢 Solutions by ID` in sync. Both indexes contain the same implementations. Metadata shared by both rows matches: difficulty, approach, version, language, time complexity, extra space, `LeetCode Solution`, and `Instagram Post`. `Topic` appears only in `## 📚 Solutions Index`.

Match a row by its source path. If that path already has a row, update it in place. Do not append a second row. After an approved rename, replace the old path in both indexes. After a removal, delete the row for that path from both indexes and remove an approach from `## 🧠 Topics` when no row still uses it.

Keep an existing LeetCode or Instagram URL unless the user explicitly changes or removes it, or supplies a new valid `LeetCode Solution Link` for that solution.

Update every existing statistic in `LeetCode/README.md` from the rows that remain after this edit, using the definitions already stated in `LeetCode/README.md`: implementations already indexed, plus the files in this commit, and minus rows removed for this commit. Do not count a file that is outside the commit. If the same input would write the same rows and statistics, leave `LeetCode/README.md` unchanged.

Do not invent metadata, complexities, algorithms, or links.

### Index Notice

`### Commit Workflow` calls this section once, at step 10, after `LeetCode/README.md` is updated and checked, and before the commands.

Tell the user which files are being indexed, and in which table. For the problem, state the directory, the ID, the title, and the commit tags. For each implementation, state the file, the version, and the metadata written in the row: difficulty, topic, approach, language, time complexity, extra space, `LeetCode Solution`, and `Instagram Post`. Name the table that receives the row: `## 📚 Solutions Index`, `## 🧠 Topics` when the approach is new, and `## 🔢 Solutions by ID`. Do not report a value that is not in the row or in the commit message.

### Solution Ordering

`### Solution Ordering` is the source of truth for the order of `LeetCode/README.md`. The tables in `## 📚 Solutions Index` and the list in `## 🧠 Topics` follow points 1 to 5. `## 🔢 Solutions by ID` is the exception in point 6.

1. **Group:** technique, data structure, algorithm, then heuristic. In `LeetCode/README.md` the headings are Techniques, Data Structures, Algorithms, and Heuristics.
2. **Topic:** within the group, from beginner to expert: Math, Strings, Arrays, Matrices, Linked Lists, Sorting, Trees, Graphs, Geometry, Discrete Maths. It is the problem's main subject, the same in every version, and it goes in the `Topic` column. Insert a new topic where it belongs in that sequence. Do not invent a topic that the problem does not use.
3. **Approach:** within the topic, from the first approach a beginner learns to the hardest. Insert a new approach there, in the table and in `## 🧠 Topics`. Do not append it if it belongs earlier. Do not invent an approach the index does not have. The same approach may repeat under a later topic.
4. **Difficulty:** within an approach, Easy, then Medium, then Hard.
5. **Tie-Breaking Rules:** same topic, approach, and difficulty, by ID and then by version. A row without a version number comes first. `v2` comes before `v2-2`. **optimal** does not change this order. If the ID and the version also match, keep the current relative order.
6. **ID index:** `## 🔢 Solutions by ID` is one table, in its own section. It has the same implementations and does not include the `Topic` column. Its only order is ID, then version. Do not regroup it by group, topic, or approach.

### Commit Workflow

`Dame el commit para el problema actual`

Do not run `git add`, `git commit`, or `git push`. Follow this order. Do not provide the commands before step 11.

1. Identify the problem, as defined in `### Problem Identification`.
2. Inspect the repository with `## Repository Safety`. The scope is `LeetCode/{id}-{slug}/` and `LeetCode/README.md`.
3. Validate each implementation against `### File Naming` and `### Solution Versioning`. If more than one version exists, read each file. If the suffix is missing, propose it from the implementation: `_BFS`, `_DFS`, `_UNION_FIND`, and the equivalent for the algorithm, data structure, technique, or heuristic used. Verify that the syntax and the implementation match the algorithm named by the suffix. Compare time and space complexity. When possible, confirm from public sources which solution LeetCode expects within its limits. Propose `_OPTIMAL_` only for the file whose code implements that solution, after the version and before the tags. If no file implements that solution, propose `_OPTIMAL_` for the most efficient file whose implementation is correct. Do not add this suffix when only one version exists.
4. If a rename is required, show it and stop. If the user accepts the current format, validation passes with the current names.
5. If the user accepts the rename, rename the files first. Validation then passes with the new names. Do not rename anything the user has not approved.
6. If the user has not provided a LeetCode Solution Link and has not answered No, ask exactly: "¿Ya publicaste la solución en LeetCode? Proporciona el LeetCode Solution Link o responde No para continuar sin él." Stop and wait. Do not provide the commands in that turn. If a URL is provided, verify that it matches this problem and the current solution. If it does not match, report the mismatch and wait. If the answer is No, continue without a new URL: keep a recorded link, or write `-` when none exists, as defined in `### README Maintenance`.
7. Update `LeetCode/README.md` as defined in `### README Maintenance`, including its statistics. Insert rows according to `### Solution Ordering`.
8. Verify `### Solution Ordering` and the integrity rules in `### README Maintenance`. If a row or an approach is out of place, move it to the stated position. If you cannot place it, stop.
9. Run `## Repository Safety` again for the same scope.
10. Follow `### Index Notice`.
11. Provide the two commands to copy. Do not run them.
12. When the user confirms that this commit is pushed, verify that its hash is on the remote that tracks the current branch. Use the full hash of this problem's commit. Do not invent it. If that commit is not on the remote, say so and stop. Do not run `git push`. Then give two links, each on its own line, with these labels:

**GitHub Commit Link:** `https://github.com/{owner}/{repo}/commit/{full_hash}`

**GitHub OPTIMAL Source Code Link (IG Post Friendly):** `https://github.com/{owner}/{repo}/blob/{full_hash}/{file_path}`

Take the owner and repository from `origin`. `{file_path}` is the path, inside that commit, of the implementation whose filename contains `_OPTIMAL_`. Confirm that path with the commit. Do not assume it and do not invent it. The source link uses that exact path and the full hash, and it has no fragment (`#diff-`, `#L`, or any other anchor). If no file in this problem's commit contains `_OPTIMAL_`, ask which implementation to use and stop. When the user names one, confirm that path exists in that commit, then give both links. If it does not exist, say so and stop.

Stop when a required rename is not yet accepted, the solution URL does not match, `## Repository Safety` stops the workflow, or a row cannot be placed. Do not provide the commands.

Resume when the user answers the prompt that stopped the workflow. Continue at the next step. Do not ask a prompt the user has already answered.

Finish the command phase when step 11 has shown the two commands. Do not ask in that turn whether the commit was pushed. When the user confirms the push, continue at step 12. Finish when step 12 has shown both GitHub links.

Commit one problem at a time: its directory and `LeetCode/README.md`. Without a URL, the message is a single line and there is no blank line before `EOF`. With a valid URL, leave one blank line and add `LeetCode Solution Link:`. Do not leave another blank line before `EOF`.

`LeetCode - SOLVED PROBLEM: {id}. {Título} (Lang: Python3 - v1, v2 & OPTIMAL SOLUTION v3) [#Tag][#Tag].`

- List versions from the files, in numeric order (`v1`, `v2`, `v3-2`). `_OPTIMAL_` does not change that order.
- When several versions exist, `OPTIMAL SOLUTION` names the version whose filename contains `_OPTIMAL_`. When only one version exists, list that version and omit `OPTIMAL SOLUTION`.
- Tags are the LeetCode topics reflected in the solution: algorithms and techniques used in the implementations, and data structures or subjects the code actually works with (for example traversing a binary tree → `[#BinaryTree]`). Use the problem's official LeetCode tags as an initial reference, then keep only those that match what the committed versions do; add any topic the code exercises. When the user names an extra tag, include it. In PascalCase, with no spaces.
- Order the tags by their relation to the optimal solution, from the broad subject that contains it to the tags least related to it. The subject comes first, then the technique that the optimal file implements. Tags that only the other versions use come last. With one version, use that same order for its subject and its technique. Unique Paths is `[#Math][#Combinatorics][#DynamicProgramming]`: Math contains Combinatorics, and Dynamic Programming is only the other version.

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

## Workflow Diagram Sync

Use this section from `## LeetCode` and from `## LeetCode Workflow Diagram`.

`## LeetCode` is the source of truth for creating, solving, and committing a LeetCode problem. `## LeetCode Workflow Diagram` illustrates that text. If `## LeetCode` changes, update the diagram in the same edit so it follows the text: the same order, decisions, stops, and resume paths. Do not change the textual workflow to match the diagram.

## LeetCode Workflow Diagram

This diagram illustrates `## LeetCode`. Follow `## Workflow Diagram Sync`.

```mermaid
flowchart TD
  subgraph idn [Problem Identification]
    A1[Identify file, ID, title, or URL]
  end

  subgraph cre [Problem Creation]
    D0{"Start or scaffold requested?"}
    A2[Create the folder and fetch the official snippet]
    D0b{"Official snippet retrieved?"}
    A2w[Write that snippet unchanged into v1]
    A2e[Leave v1 empty]
    A2r[Reply paths and language only]
  end

  subgraph solve [Problem Solving]
    U1[User implements the solution]
    U2["User: Dame el commit para el problema actual"]
  end

  subgraph scope [Repository Status and Commit Scope Validation]
    A3[Read status and cached diff]
    D1{"In scope and no conflict?"}
    A12[Revalidate same scope]
    D8{"Scope still valid?"}
  end

  subgraph name [Solution Versioning and File Naming]
    A4[Check filenames against File Naming]
    D2{"More than one version?"}
  end

  subgraph impl [Implementation and Algorithm Validation]
    A4b[Read code, suffix, time, and space]
  end

  subgraph opt [Optimal Solution Designation]
    A5["Propose _OPTIMAL_ when the code qualifies"]
  end

  subgraph ren [Rename Proposal and User Confirmation]
    D3{"Rename required?"}
    A6[Show proposed rename and stop]
    U3{"User decision"}
    A7[Apply approved rename only]
    S2[Stop: confirmation pending]
  end

  subgraph link [LeetCode Solution Link Prompt and Validation]
    D4{"Link already answered?"}
    A8["Ask exactly: ¿Ya publicaste la solución en LeetCode? Proporciona el LeetCode Solution Link o responde No para continuar sin él."]
    S3[Stop: wait for the answer]
    D5{"URL matches this problem?"}
    S4[Stop: report mismatch and wait]
    A9["No: keep the recorded link, or -"]
  end

  subgraph readme ["LeetCode/README.md Maintenance"]
    A10[Update rows and statistics]
  end

  subgraph order [Solutions Index Ordering and Data Integrity Validation]
    D6{"Order and integrity OK?"}
    A11[Move row to the required position]
    S5[Stop: cannot place the row]
  end

  subgraph notice [Index Notice]
    A13[Report indexed files, metadata, and tables]
  end

  subgraph cmds [Git Commands Generation]
    A14[Show the two commands]
  end

  subgraph git [Manual Staging, Signed Commit and Push]
    U4[User runs git add]
    U5["User runs git commit -S"]
    U6[User pushes to GitHub]
  end

  subgraph pub [Published GitHub Links]
    U7[User confirms the push]
    D9{"_OPTIMAL_ file in the commit?"}
    A15[Give both GitHub links]
    A16[Ask which file to use and stop]
    S7[Stop: file confirmation pending]
    U8{"User names the file"}
    D10{"Named file exists in the commit?"}
    S8[Stop: path is not in the commit]
  end

  U0([User request]) --> A1
  A1 --> D0
  D0 -->|Yes| A2 --> D0b
  D0b -->|Yes| A2w --> A2r
  D0b -->|No| A2e --> A2r
  A2r --> U1
  D0 -->|No| U1
  U1 --> U2 --> A3
  A3 --> D1
  D1 -->|No| S1[Stop: outside scope or conflict]
  S1 -.->|Resume at next step| A4
  D1 -->|Yes| A4
  A4 --> D2
  D2 -->|Yes| A4b --> A5 --> D3
  D2 -->|No| D3
  D3 -->|Yes| A6 --> U3
  U3 -->|Pending| S2
  S2 -.->|Answer resumes| U3
  U3 -->|Accept current names| D4
  U3 -->|Accept rename| A7 --> D4
  D3 -->|No| D4
  D4 -->|Not yet| A8 --> S3
  S3 -.->|Resume without asking again| D4
  D4 -->|URL| D5
  D4 -->|No| A9
  D5 -->|No| S4
  S4 -.->|Corrected URL| D5
  D5 -->|Yes| A10
  A9 --> A10
  A10 --> D6
  D6 -->|Out of place| A11 --> D6
  D6 -->|Cannot place| S5
  D6 -->|OK| A12
  A12 --> D8
  D8 -->|No| S6[Stop: outside scope or conflict]
  S6 -.->|Resume at next step| A13
  D8 -->|Yes| A13
  A13 --> A14 --> U4
  U4 --> U5 --> U6 --> U7 --> D9
  D9 -->|Yes| A15 --> Done([Published])
  D9 -->|No| A16 --> S7
  S7 -.->|Answer resumes| U8
  U8 --> D10
  D10 -->|Yes| A15
  D10 -->|No| S8

  classDef agent fill:#d9e2ec,stroke:#52606d,color:#1c1c1c
  classDef user fill:#d8efe4,stroke:#2f6f4e,color:#1c1c1c
  classDef decision fill:#f3ead2,stroke:#7a6840,color:#1c1c1c
  classDef stopn fill:#f6d6d6,stroke:#8d3b3b,color:#1c1c1c
  classDef done fill:#e7e7e7,stroke:#666666,color:#1c1c1c

  class A1,A2,A2w,A2e,A2r,A3,A4,A4b,A5,A6,A7,A8,A9,A10,A11,A12,A13,A14,A15,A16 agent
  class U0,U1,U2,U3,U4,U5,U6,U7,U8 user
  class D0,D0b,D1,D2,D3,D4,D5,D6,D8,D9,D10 decision
  class S1,S2,S3,S4,S5,S6,S7,S8 stopn
  class Done done
```

## Repository Configuration Commits

Applies to repository changes that are not a problem solution: `AGENTS.md`, `README.md`, other Markdown files, and AI configuration files. Do not run `git add`, `git commit`, or `git push`. Provide two separate commands for the user to copy.

Before the commands, follow `## Repository Safety`. The scope is only the files of this change. If a staged path is outside that scope, or an unmerged path is present, tell the user and stop.

The message has a subject and a body. Leave one blank line between them. Do not leave another blank line before `EOF`.

The subject starts with `Add` when the file is new, or `Update` when it already exists. Put the path in single quotes, then `:`, then an imperative sentence that names the change. Do not put a verb after `with`.

Capitalize a relevant action, above all the opening one, such as `Update` or `Require`. Capitalize a key technical concept that names the topic of the change, such as `Starter Code` or `Configuration Commit Message`. Use that capitalization in the subject or in the body when it helps a person read the message. Do not capitalize every word or every action.

Name the whole change in the subject. Do not name only one rule inside that change. `Define the Configuration Commit Message format` names the change. `Require a subject and a body` names only a piece of the format.

The body tells a person what changed and why. The subject identifies the file and the change. The body explains the action and the reason. Its sentence's subject is the workflow or section being changed. A list of every detail does not replace that explanation.

`Update 'AGENTS.md': Require the official LeetCode Starter Code`

If the change fixes a file already recorded in a commit, cite that commit hash so GitHub autolinks it. Include only the files from this change in `git add`.

```bash
git add AGENTS.md
```

```bash
git commit -S -m "$(cat <<'EOF'
Update 'AGENTS.md': Require the official LeetCode Starter Code

The creation flow copies the editor snippet unchanged so the initial file matches the judge, and leaves the file empty when that snippet cannot be retrieved.
EOF
)"
```
