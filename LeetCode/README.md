# LeetCode Solutions

Catalog of the LeetCode solutions in this repository. Each row is one implementation. The same problem can appear more than once when it has several versions.

[![LeetCode](https://img.shields.io/badge/LeetCode-FFA116?style=flat&logo=leetcode&logoColor=black)](https://leetcode.com/)
[![Python](https://img.shields.io/badge/Python_3-3776AB?style=flat&logo=python&logoColor=white)](https://www.python.org/)
[![C++](https://img.shields.io/badge/C++-00599C?style=flat&logo=cplusplus&logoColor=white)](https://isocpp.org/)
[![C#](https://img.shields.io/badge/C%23-512BD4?style=flat&logo=csharp&logoColor=white)](https://learn.microsoft.com/dotnet/csharp/)
[![Instagram](https://img.shields.io/badge/Instagram-E4405F?style=flat&logo=instagram&logoColor=white)](https://www.instagram.com/serrato.tech/)

Michael Serrato. ✍🏻

- GitHub: https://github.com/SerratoTech
- Instagram: https://www.instagram.com/serrato.tech/

## Statistics

Counts below come from the solution files in `LeetCode/`. Difficulty is the official LeetCode rating for that problem. `Extra-Space` excludes the required output and includes auxiliary memory, such as the recursion stack.

| | |
|---|---|
| Problems | 38 |
| Implementations | 69 |
| Languages | C++, C#, Python 3 |
| Easy | 19 |
| Medium | 18 |
| Hard | 1 |

## Solutions Index

A version marked `optimal` is a file whose name contains `OPTIMAL`, following the repository convention. `-` means the value is not present in the repository.

| ID | Problem | Difficulty | Approach | Version | Language | Time-Complexity | Extra-Space | Source Code | LeetCode Solution | Instagram Post |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | [Two Sum](https://leetcode.com/problems/two-sum/) | Easy | Hash map | - | C++ | `O(n)` | `O(n)` | [code](two-sum.cpp) | - | - |
| 2 | [Add Two Numbers](https://leetcode.com/problems/add-two-numbers/) | Medium | Digit sum | - | C++ | `O(n)` | `O(1)` | [code](add-two-numbers.cpp) | - | - |
| 9 | [Palindrome Number](https://leetcode.com/problems/palindrome-number/) | Easy | Digit reversal | - | C# | `O(log x)` | `O(1)` | [code](palindrome-number/palindrome-number.cs) | - | - |
| 13 | [Roman to Integer](https://leetcode.com/problems/roman-to-integer/) | Easy | Pair scan | - | C# | `O(n)` | `O(1)` | [code](13-roman-to-integer/13-roman-to-integer.cs) | - | - |
| 13 | [Roman to Integer](https://leetcode.com/problems/roman-to-integer/) | Easy | Pair scan and map lookup | - | C# | `O(n)` | `O(1)` | [code](13-roman-to-integer/RomanToIntProject/Solution.cs) | - | - |
| 14 | [Longest Common Prefix](https://leetcode.com/problems/longest-common-prefix/) | Easy | Vertical scan | - | C++ | `O(S)` | `O(1)` | [code](longest-common-prefix.cpp) | - | - |
| 19 | [Remove Nth Node From End of List](https://leetcode.com/problems/remove-nth-node-from-end-of-list/) | Medium | Recursion | - | C++ | `O(n)` | `O(n)` | [code](remove-nth-node-from-end-of-list.cpp) | - | - |
| 20 | [Valid Parentheses](https://leetcode.com/problems/valid-parentheses/) | Easy | Stack | - | Python 3 | `O(n)` | `O(n)` | [code](20-valid-parentheses/20-valid-parentheses.py) | - | - |
| 20 | [Valid Parentheses](https://leetcode.com/problems/valid-parentheses/) | Easy | Stack | - | C# | `O(n)` | `O(n)` | [code](20-valid-parentheses/ValidParentheses/Solution.cs) | - | - |
| 22 | [Generate Parentheses](https://leetcode.com/problems/generate-parentheses/) | Medium | Brute-force recursion | v1 | Python 3 | `O(4^n * n)` | `O(n)` | [code](22-generate-parentheses/22-generate-parentheses-v1.py) | - | - |
| 22 | [Generate Parentheses](https://leetcode.com/problems/generate-parentheses/) | Medium | Backtracking | v2 | Python 3 | `O(4^n / sqrt(n))` | `O(n)` | [code](22-generate-parentheses/22-generate-parentheses-v2.py) | - | - |
| 26 | [Remove Duplicates from Sorted Array](https://leetcode.com/problems/remove-duplicates-from-sorted-array/) | Easy | Two pointers | - | Python 3 | `O(n)` | `O(1)` | [code](26-remove-duplicates-from-sorted-array/remove-duplicates-from-sorted-array.py) | - | - |
| 27 | [Remove Element](https://leetcode.com/problems/remove-element/) | Easy | Two pointers | - | Python 3 | `O(n)` | `O(1)` | [code](27-remove-element/remove-element.py) | - | - |
| 28 | [Find the Index of the First Occurrence in a String](https://leetcode.com/problems/find-the-index-of-the-first-occurrence-in-a-string/) | Easy | Brute force | - | Python 3 | `O(n * m)` | `O(1)` | [code](28-find-the-index-of-the-first-occurrence-in-a-string/28-find-the-index-of-the-first-occurrence-in-a-string-BRUTEFORCE.py) | - | - |
| 28 | [Find the Index of the First Occurrence in a String](https://leetcode.com/problems/find-the-index-of-the-first-occurrence-in-a-string/) | Easy | KMP | optimal | Python 3 | `O(n + m)` | `O(m)` | [code](28-find-the-index-of-the-first-occurrence-in-a-string/28-find-the-index-of-the-first-occurrence-in-a-string-OPTIMAL.py) | - | - |
| 28 | [Find the Index of the First Occurrence in a String](https://leetcode.com/problems/find-the-index-of-the-first-occurrence-in-a-string/) | Easy | KMP | v2 optimal | Python 3 | `O(n + m)` | `O(n + m)` | [code](28-find-the-index-of-the-first-occurrence-in-a-string/28-find-the-index-of-the-first-occurrence-in-a-string-OPTIMAL-v2.py) | - | - |
| 35 | [Search Insert Position](https://leetcode.com/problems/search-insert-position/) | Easy | Lower bound | - | Python 3 | `O(log n)` | `O(1)` | [code](35-search-insert-position/35-search-insert-position.py) | - | - |
| 48 | [Rotate Image](https://leetcode.com/problems/rotate-image/) | Medium | In-place rotation | - | Python 3 | `O(n^2)` | `O(1)` | [code](48-rotate-image/48-rotate-image.py) | - | - |
| 54 | [Spiral Matrix](https://leetcode.com/problems/spiral-matrix/) | Medium | Layer traversal | - | Python 3 | `O(m * n)` | `O(1)` | [code](54-spiral-matrix/54-spiral-matrix.py) | - | - |
| 59 | [Spiral Matrix II](https://leetcode.com/problems/spiral-matrix-ii/) | Medium | Layer fill | - | Python 3 | `O(n^2)` | `O(1)` | [code](59-spiral-matrix-ii/59-spiral-matrix-ii.py) | - | - |
| 69 | [Sqrt(x)](https://leetcode.com/problems/sqrtx/) | Easy | Binary search | optimal | Python 3 | `O(log x)` | `O(1)` | [code](69-sqrt/69-sqrt-OPTIMAL.py) | - | - |
| 69 | [Sqrt(x)](https://leetcode.com/problems/sqrtx/) | Easy | Newton's method | v2 | Python 3 | `O(log x)` | `O(1)` | [code](69-sqrt/69-sqrt-v2.py) | - | - |
| 82 | [Remove Duplicates from Sorted List II](https://leetcode.com/problems/remove-duplicates-from-sorted-list-ii/) | Medium | One pass | - | C++ | `O(n)` | `O(1)` | [code](remove-duplicates-from-sorted-list-ii/remove-duplicates-from-sorted-list-ii.cpp) | - | - |
| 83 | [Remove Duplicates from Sorted List](https://leetcode.com/problems/remove-duplicates-from-sorted-list/) | Easy | One pass | - | C++ | `O(n)` | `O(1)` | [code](remove-duplicates-from-sorted-list.cpp) | - | - |
| 88 | [Merge Sorted Array](https://leetcode.com/problems/merge-sorted-array/) | Easy | Two-pointer merge | optimal | Python 3 | `O(m + n)` | `O(m + n)` | [code](88-merge-sorted-array/88-merge-sorted-array-OPTIMAL.py) | - | - |
| 88 | [Merge Sorted Array](https://leetcode.com/problems/merge-sorted-array/) | Easy | Two pointers and rotate | v2 | Python 3 | `O(m + n)` | `O(1)` | [code](88-merge-sorted-array/88-merge-sorted-array-v2.py) | - | - |
| 124 | [Binary Tree Maximum Path Sum](https://leetcode.com/problems/binary-tree-maximum-path-sum/) | Hard | DFS | - | C++ | `O(n)` | `O(h)` | [code](binary-tree-maximum-path-sum.cpp) | - | - |
| 128 | [Longest Consecutive Sequence](https://leetcode.com/problems/longest-consecutive-sequence/) | Medium | Sort | v1 | Python 3 | `O(n log n)` | `O(n)` | [code](128-longest-consecutive-sequence/128-longest-consecutive-sequence-v1-BRUTE-FORCE.py) | - | - |
| 128 | [Longest Consecutive Sequence](https://leetcode.com/problems/longest-consecutive-sequence/) | Medium | Union-find | v2 | Python 3 | `O(n α(n))` | `O(n)` | [code](128-longest-consecutive-sequence/128-longest-consecutive-sequence-v2-GRAPH-UF.py) | - | - |
| 128 | [Longest Consecutive Sequence](https://leetcode.com/problems/longest-consecutive-sequence/) | Medium | Hash set | v3 optimal | Python 3 | `O(n)` | `O(n)` | [code](128-longest-consecutive-sequence/128-longest-consecutive-sequence-v3-OPTIMAL.py) | - | - |
| 169 | [Majority Element](https://leetcode.com/problems/majority-element/) | Easy | Hash map | - | Python 3 | `O(n)` | `O(n)` | [code](169-majority-element/169-majority-element.py) | - | - |
| 169 | [Majority Element](https://leetcode.com/problems/majority-element/) | Easy | Boyer-Moore | v2 optimal | Python 3 | `O(n)` | `O(1)` | [code](169-majority-element/169-majority-element-OPTIMAL-v2.py) | - | - |
| 206 | [Reverse Linked List](https://leetcode.com/problems/reverse-linked-list/) | Easy | Iterative reversal | - | C++ | `O(n)` | `O(1)` | [code](reverse-linked-list.cpp) | - | - |
| 217 | [Contains Duplicate](https://leetcode.com/problems/contains-duplicate/) | Easy | Sort | v1 | Python 3 | `O(n log n)` | `O(n)` | [code](217-contains-duplicate/217-contains-duplicate-v1.py) | - | - |
| 217 | [Contains Duplicate](https://leetcode.com/problems/contains-duplicate/) | Easy | Sort | v2 | Python 3 | `O(n log n)` | `O(n)` | [code](217-contains-duplicate/217-contains-duplicate-v2.py) | - | - |
| 217 | [Contains Duplicate](https://leetcode.com/problems/contains-duplicate/) | Easy | Hash map | v3 | Python 3 | `O(n)` | `O(n)` | [code](217-contains-duplicate/217-contains-duplicate-v3.py) | - | - |
| 217 | [Contains Duplicate](https://leetcode.com/problems/contains-duplicate/) | Easy | Hash set | v4 optimal | Python 3 | `O(n)` | `O(n)` | [code](217-contains-duplicate/217-contains-duplicate-OPTIMAL-v4.py) | - | - |
| 454 | [4Sum II](https://leetcode.com/problems/4sum-ii/) | Medium | Hash map | - | Python 3 | `O(n^2)` | `O(n^2)` | [code](454-4sum-ii/454-4sum-ii.py) | - | - |
| 454 | [4Sum II](https://leetcode.com/problems/4sum-ii/) | Medium | Hash map | v2 optimal | Python 3 | `O(n^2)` | `O(n^2)` | [code](454-4sum-ii/454-4sum-ii-v2-OPTIMAL.py) | - | - |
| 498 | [Diagonal Traverse](https://leetcode.com/problems/diagonal-traverse/) | Medium | Simulation | v1 optimal | Python 3 | `O(m * n)` | `O(1)` | [code](498-diagonal-traverse/498-diagonal-traverse-v1-INTERVIEW-OPTIMAL.py) | - | - |
| 498 | [Diagonal Traverse](https://leetcode.com/problems/diagonal-traverse/) | Medium | Simulation | v2 | Python 3 | `O(m * n)` | `O(1)` | [code](498-diagonal-traverse/498-diagonal-traverse-v2.py) | - | - |
| 498 | [Diagonal Traverse](https://leetcode.com/problems/diagonal-traverse/) | Medium | Diagonal buckets | v3 optimal | Python 3 | `O(m * n)` | `O(m * n)` | [code](498-diagonal-traverse/498-diagonal-traverse-v3-OPTIMAL-SHORT.py) | - | - |
| 498 | [Diagonal Traverse](https://leetcode.com/problems/diagonal-traverse/) | Medium | Simulation | v4 optimal | Python 3 | `O(m * n)` | `O(1)` | [code](498-diagonal-traverse/498-diagonal-traverse-v4-OPTIMAL.py) | - | - |
| 566 | [Reshape the Matrix](https://leetcode.com/problems/reshape-the-matrix/) | Easy | Index mapping | - | Python 3 | `O(n * m)` | `O(1)` | [code](566-reshape-the-matrix/566-reshape-the-matrix.py) | - | - |
| 566 | [Reshape the Matrix](https://leetcode.com/problems/reshape-the-matrix/) | Easy | Index mapping | v2 optimal | Python 3 | `O(n * m)` | `O(1)` | [code](566-reshape-the-matrix/566-reshape-the-matrix-OPTIMAL-v2.py) | - | - |
| 566 | [Reshape the Matrix](https://leetcode.com/problems/reshape-the-matrix/) | Easy | Index mapping | v3 optimal | Python 3 | `O(n * m)` | `O(1)` | [code](566-reshape-the-matrix/566-reshape-the-matrix-OPTIMAL-v3.py) | - | - |
| 566 | [Reshape the Matrix](https://leetcode.com/problems/reshape-the-matrix/) | Easy | Flatten | v4 optimal | Python 3 | `O(n * m)` | `O(n * m)` | [code](566-reshape-the-matrix/566-reshape-the-matrix-OPTIMAL-v4.py) | - | - |
| 566 | [Reshape the Matrix](https://leetcode.com/problems/reshape-the-matrix/) | Easy | Flatten | v5 | Python 3 | `O(n * m)` | `O(n * m)` | [code](566-reshape-the-matrix/566-reshape-the-matrix-v5.py) | - | - |
| 566 | [Reshape the Matrix](https://leetcode.com/problems/reshape-the-matrix/) | Easy | NumPy reshape | v6 | Python 3 | `O(n * m)` | `O(n * m)` | [code](566-reshape-the-matrix/566-reshape-the-matrix-v6.py) | - | - |
| 766 | [Toeplitz Matrix](https://leetcode.com/problems/toeplitz-matrix/) | Easy | Diagonal groups | - | Python 3 | `O(n * m)` | `O(1)` | [code](766-toeplitz-matrix/766-toeplitz-matrix.py) | - | - |
| 766 | [Toeplitz Matrix](https://leetcode.com/problems/toeplitz-matrix/) | Easy | Neighbor check | v2 optimal | Python 3 | `O(n * m)` | `O(1)` | [code](766-toeplitz-matrix/766-toeplitz-matrix-OPTIMAL-v2.py) | - | - |
| 766 | [Toeplitz Matrix](https://leetcode.com/problems/toeplitz-matrix/) | Easy | Neighbor check | v3 | Python 3 | `O(n * m)` | `O(1)` | [code](766-toeplitz-matrix/766-toeplitz-matrix-v3.py) | - | - |
| 797 | [All Paths From Source to Target](https://leetcode.com/problems/all-paths-from-source-to-target/) | Medium | DFS | - | C++ | `O(2^n * n)` | `O(n)` | [code](all-paths-from-source-to-target.cpp) | - | - |
| 867 | [Transpose Matrix](https://leetcode.com/problems/transpose-matrix/) | Easy | Transpose | v1 optimal | Python 3 | `O(n * m)` | `O(1)` | [code](867-transpose-matrix/867-transpose-matrix-OPTIMAL-v1.py) | - | - |
| 867 | [Transpose Matrix](https://leetcode.com/problems/transpose-matrix/) | Easy | Transpose | v2 | Python 3 | `O(n * m)` | `O(1)` | [code](867-transpose-matrix/867-transpose-matrix-v2.py) | - | - |
| 923 | [3Sum With Multiplicity](https://leetcode.com/problems/3sum-with-multiplicity/) | Medium | Counting | v1 | Python 3 | `O(n^2)` | `O(n^2)` | [code](923-3sum-with-multiplicity/923-3sum-with-multiplicity-v1-INTERVIEW.py) | - | - |
| 923 | [3Sum With Multiplicity](https://leetcode.com/problems/3sum-with-multiplicity/) | Medium | Sort and binary search | v2 | Python 3 | `O(n^2 log n)` | `O(n)` | [code](923-3sum-with-multiplicity/923-3sum-with-multiplicity-v2.py) | - | - |
| 954 | [Array of Doubled Pairs](https://leetcode.com/problems/array-of-doubled-pairs/) | Medium | Sort and hash map | v1 | Python 3 | `O(n log n)` | `O(n)` | [code](954-array-of-doubled-pairs/954-array-of-doubled-pairs-v1.py) | - | - |
| 954 | [Array of Doubled Pairs](https://leetcode.com/problems/array-of-doubled-pairs/) | Medium | Greedy hash map | v2 optimal | Python 3 | `O(n log n)` | `O(n)` | [code](954-array-of-doubled-pairs/954-array-of-doubled-pairs-v2-INTERVIEW-OPTIMAL.py) | - | - |
| 954 | [Array of Doubled Pairs](https://leetcode.com/problems/array-of-doubled-pairs/) | Medium | Greedy hash map | v3 optimal | Python 3 | `O(n log n)` | `O(n)` | [code](954-array-of-doubled-pairs/954-array-of-doubled-pairs-v3-OPTIMAL.py) | - | - |
| 1038 | [Binary Search Tree to Greater Sum Tree](https://leetcode.com/problems/binary-search-tree-to-greater-sum-tree/) | Medium | Reverse inorder | - | C++ | `O(n)` | `O(h)` | [code](binary-search-tree-to-greater-sum-tree.cpp) | - | - |
| 1669 | [Merge In Between Linked Lists](https://leetcode.com/problems/merge-in-between-linked-lists/) | Medium | Splice | - | C++ | `O(n + m)` | `O(1)` | [code](merge-in-between-linked-lists.cpp) | - | - |
| 1721 | [Swapping Nodes in a Linked List](https://leetcode.com/problems/swapping-nodes-in-a-linked-list/) | Medium | Two pointers | - | C++ | `O(n)` | `O(1)` | [code](swapping-nodes-in-a-linked-list.cpp) | - | - |
| 1828 | [Queries on Number of Points Inside a Circle](https://leetcode.com/problems/queries-on-number-of-points-inside-a-circle/) | Medium | Brute force | - | C++ | `O(q * p)` | `O(1)` | [code](queries-on-number-of-points-inside-a-circle.cpp) | - | - |
| 1971 | [Find if Path Exists in Graph](https://leetcode.com/problems/find-if-path-exists-in-graph/) | Easy | BFS | v1 | Python 3 | `O(n + m)` | `O(n + m)` | [code](1971-find-if-path-exists-in-graph/1971-find-if-path-exists-in-graph-v1_BFS.py) | - | - |
| 1971 | [Find if Path Exists in Graph](https://leetcode.com/problems/find-if-path-exists-in-graph/) | Easy | DFS | v2 | Python 3 | `O(n + m)` | `O(n + m)` | [code](1971-find-if-path-exists-in-graph/1971-find-if-path-exists-in-graph-v2_DFS.py) | - | - |
| 1971 | [Find if Path Exists in Graph](https://leetcode.com/problems/find-if-path-exists-in-graph/) | Easy | DFS | v2-2 | Python 3 | `O(n + m)` | `O(n + m)` | [code](1971-find-if-path-exists-in-graph/1971-find-if-path-exists-in-graph-v2-2_DFS.py) | - | - |
| 1971 | [Find if Path Exists in Graph](https://leetcode.com/problems/find-if-path-exists-in-graph/) | Easy | Union-find | v3 optimal | Python 3 | `O((n + m) α(n))` | `O(n)` | [code](1971-find-if-path-exists-in-graph/1971-find-if-path-exists-in-graph-v3_OPTIMAL_UNION_FIND.py) | - | - |
| 2043 | [Simple Bank System](https://leetcode.com/problems/simple-bank-system/) | Medium | Simulation | - | Python 3 | `O(1)` | `O(n)` | [code](2043-simple-bank-system/2043-simple-bank-system.py) | - | - |
