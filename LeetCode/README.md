# LeetCode Solutions

[![LeetCode](https://img.shields.io/badge/LeetCode-Solutions-FFA116?style=flat&logo=leetcode&logoColor=white)](https://leetcode.com/) [![Python3](https://img.shields.io/badge/Language-Python3-3776AB?style=flat&logo=python&logoColor=white)](https://www.python.org/) [![C++](https://img.shields.io/badge/Language-C++-00599C?style=flat&logo=cplusplus&logoColor=white)](https://isocpp.org/) [![C#](https://img.shields.io/badge/Language-C%23-512BD4?style=flat&logo=csharp&logoColor=white)](https://learn.microsoft.com/dotnet/csharp/)  
[![GitHub](https://img.shields.io/badge/GitHub-SerratoTech-181717?style=flat&logo=github&logoColor=white)](https://github.com/SerratoTech) [![Instagram](https://img.shields.io/badge/Instagram-@serrato.tech-E4405F?style=flat&logo=instagram&logoColor=white)](https://www.instagram.com/serrato.tech/)

A collection of LeetCode solutions focused on Data Structures and Algorithms (DSA), algorithmic optimization, computational complexity, competitive programming, and technical interview preparation.

*Author: **Michael Serrato.** ✍🏻*

**GitHub:** [@SerratoTech](https://github.com/SerratoTech)

**LeetCode:** [@SerratoTech](https://leetcode.com/u/SerratoTech/)

**IG:** [@serrato.tech](https://www.instagram.com/serrato.tech/)

---

## 📊 Repository Statistics

Counts come from the LeetCode solutions already committed and pushed to GitHub. Each implementation is one row. A problem with several versions, or with the same solution in more than one language, is still one problem. Difficulty is the official LeetCode rating. `Extra-Space` excludes the required output and includes auxiliary memory, such as the recursion stack. A version marked **optimal** is a file whose name contains `OPTIMAL`. `-` means the value is not present in the repository.

| Metric | Count |
|---|---:|
| Problems Solved | 56 |
| Implementations | 111 |
| Programming Languages | 3 |
| Easy | 31 |
| Medium | 24 |
| Hard | 1 |
| Published LeetCode Solutions | 3 |
| Published Instagram Posts | 5 |

---

## 📚 Solutions Index

Rows follow `### Orden` in `AGENTS.md`. The `Topic` column is the main subject of the problem.

### Techniques

| ID | Problem | Difficulty | Topic | Approach | Version | Language | Time-Complexity | Extra-Space | Source Code | LeetCode Solution | Instagram Post |
|---:|---|---|---|---|---|---|---|---|---|---|---|
| 9 | [Palindrome Number](https://leetcode.com/problems/palindrome-number/) | Easy | Math | Digit reversal | - | C# | `O(log x)` | `O(1)` | [code](palindrome-number/palindrome-number.cs) | - | - |
| 13 | [Roman to Integer](https://leetcode.com/problems/roman-to-integer/) | Easy | Math | Pair scan | - | C# | `O(n)` | `O(1)` | [code](13-roman-to-integer/13-roman-to-integer.cs) | - | - |
| 13 | [Roman to Integer](https://leetcode.com/problems/roman-to-integer/) | Easy | Math | Pair scan and map lookup | - | C# | `O(n)` | `O(1)` | [code](13-roman-to-integer/RomanToIntProject/Solution.cs) | - | - |
| 62 | [Unique Paths](https://leetcode.com/problems/unique-paths/) | Medium | Math | Combinatorics | v2 **optimal** | Python3 | `O(min(K, N - K))`<br>`N = m + n - 2`<br>`K = m - 1` | `O(1)` | [code](62-unique-paths/62-unique-paths-v2_OPTIMAL_COMBINATORICS.py) | - | - |
| 28 | [Find the Index of the First Occurrence in a String](https://leetcode.com/problems/find-the-index-of-the-first-occurrence-in-a-string/) | Easy | Strings | Brute force | - | Python3 | `O(n * m)` | `O(1)` | [code](28-find-the-index-of-the-first-occurrence-in-a-string/28-find-the-index-of-the-first-occurrence-in-a-string-BRUTEFORCE.py) | - | - |
| 242 | [Valid Anagram](https://leetcode.com/problems/valid-anagram/) | Easy | Strings | Counting | v1 | Python3 | `O(n)` | `O(1)` | [code](242-valid-anagram/242-valid-anagram-v1_COUNTING.py) | - | - |
| 242 | [Valid Anagram](https://leetcode.com/problems/valid-anagram/) | Easy | Strings | Counting | v1-2 **optimal** | Python3 | `O(n)` | `O(1)` | [code](242-valid-anagram/242-valid-anagram-v1-2_OPTIMAL_COUNTING.py) | - | - |
| 58 | [Length of Last Word](https://leetcode.com/problems/length-of-last-word/) | Easy | Strings | Split | v1 | Python3 | `O(n)` | `O(n)` | [code](58-length-of-last-word/58-length-of-last-word-v1.py) | - | - |
| 125 | [Valid Palindrome](https://leetcode.com/problems/valid-palindrome/) | Easy | Strings | Reverse | v2 **optimal** | Python3 | `O(n)` | `O(n)` | [code](125-valid-palindrome/125-valid-palindrome-v2_OPTIMAL_REVERSE.py) | - | - |
| 14 | [Longest Common Prefix](https://leetcode.com/problems/longest-common-prefix/) | Easy | Strings | Vertical scan | - | C++ | `O(S)` | `O(1)` | [code](longest-common-prefix.cpp) | - | - |
| 125 | [Valid Palindrome](https://leetcode.com/problems/valid-palindrome/) | Easy | Strings | Two pointers | v1 | Python3 | `O(n)` | `O(n)` | [code](125-valid-palindrome/125-valid-palindrome-v1_TWO_POINTERS.py) | - | - |
| 125 | [Valid Palindrome](https://leetcode.com/problems/valid-palindrome/) | Easy | Strings | Two pointers | v1-2 | Python3 | `O(n)` | `O(n)` | [code](125-valid-palindrome/125-valid-palindrome-v1-2_TWO_POINTERS.py) | - | - |
| 125 | [Valid Palindrome](https://leetcode.com/problems/valid-palindrome/) | Easy | Strings | Two pointers | v1-3 | Python3 | `O(n)` | `O(n)` | [code](125-valid-palindrome/125-valid-palindrome-v1-3_TWO_POINTERS.py) | - | - |
| 22 | [Generate Parentheses](https://leetcode.com/problems/generate-parentheses/) | Medium | Strings | Brute-force recursion | v1 | Python3 | `O(4^n * n)` | `O(n)` | [code](22-generate-parentheses/22-generate-parentheses-v1.py) | - | - |
| 27 | [Remove Element](https://leetcode.com/problems/remove-element/) | Easy | Arrays | Two pointers | - | Python3 | `O(n)` | `O(1)` | [code](27-remove-element/remove-element.py) | - | - |
| 121 | [Best Time to Buy and Sell Stock](https://leetcode.com/problems/best-time-to-buy-and-sell-stock/) | Easy | Arrays | One pass | v3 | Python3 | `O(n)` | `O(1)` | [code](121-best-time-to-buy-and-sell-stock/121-best-time-to-buy-and-sell-stock-v3_ONE_PASS.py) | - | - |
| 121 | [Best Time to Buy and Sell Stock](https://leetcode.com/problems/best-time-to-buy-and-sell-stock/) | Easy | Arrays | Buy-sell state | v2 **optimal** | Python3 | `O(n)` | `O(1)` | [code](121-best-time-to-buy-and-sell-stock/121-best-time-to-buy-and-sell-stock-v2_OPTIMAL_GREEDY.py) | - | - |
| 121 | [Best Time to Buy and Sell Stock](https://leetcode.com/problems/best-time-to-buy-and-sell-stock/) | Easy | Arrays | Reverse scan | v1-2 | Python3 | `O(n)` | `O(1)` | [code](121-best-time-to-buy-and-sell-stock/121-best-time-to-buy-and-sell-stock-v1-2_REVERSE_SCAN.py) | - | - |
| 66 | [Plus One](https://leetcode.com/problems/plus-one/) | Easy | Arrays | Digit sum | v1 | Python3 | `O(n)` | `O(1)` | [code](66-plus-one/66-plus-one-v1.py) | - | - |
| 348 | [Design Tic-Tac-Toe](https://leetcode.com/problems/design-tic-tac-toe/) | Medium | Matrices | Simulation | v1 | Python3 | `O(n^2)` | `O(n^2)` | [code](348-design-tic-tac-toe/348-design-tic-tac-toe-v1_SIMULATION.py) | - | - |
| 498 | [Diagonal Traverse](https://leetcode.com/problems/diagonal-traverse/) | Medium | Matrices | Simulation | v1 **optimal** | Python3 | `O(m * n)` | `O(1)` | [code](498-diagonal-traverse/498-diagonal-traverse-v1-INTERVIEW-OPTIMAL.py) | - | - |
| 498 | [Diagonal Traverse](https://leetcode.com/problems/diagonal-traverse/) | Medium | Matrices | Simulation | v2 | Python3 | `O(m * n)` | `O(1)` | [code](498-diagonal-traverse/498-diagonal-traverse-v2.py) | - | - |
| 498 | [Diagonal Traverse](https://leetcode.com/problems/diagonal-traverse/) | Medium | Matrices | Simulation | v4 **optimal** | Python3 | `O(m * n)` | `O(1)` | [code](498-diagonal-traverse/498-diagonal-traverse-v4-OPTIMAL.py) | - | - |
| 348 | [Design Tic-Tac-Toe](https://leetcode.com/problems/design-tic-tac-toe/) | Medium | Matrices | Counting | v2 **optimal** | Python3 | `O(1)` | `O(n)` | [code](348-design-tic-tac-toe/348-design-tic-tac-toe-v2_OPTIMAL_COUNTING.py) | - | - |
| 766 | [Toeplitz Matrix](https://leetcode.com/problems/toeplitz-matrix/) | Easy | Matrices | Neighbor check | v2 **optimal** | Python3 | `O(n * m)` | `O(1)` | [code](766-toeplitz-matrix/766-toeplitz-matrix-OPTIMAL-v2.py) | - | - |
| 766 | [Toeplitz Matrix](https://leetcode.com/problems/toeplitz-matrix/) | Easy | Matrices | Neighbor check | v3 | Python3 | `O(n * m)` | `O(1)` | [code](766-toeplitz-matrix/766-toeplitz-matrix-v3.py) | - | - |
| 867 | [Transpose Matrix](https://leetcode.com/problems/transpose-matrix/) | Easy | Matrices | Transpose | v1 **optimal** | Python3 | `O(n * m)` | `O(1)` | [code](867-transpose-matrix/867-transpose-matrix-OPTIMAL-v1.py) | - | - |
| 867 | [Transpose Matrix](https://leetcode.com/problems/transpose-matrix/) | Easy | Matrices | Transpose | v2 | Python3 | `O(n * m)` | `O(1)` | [code](867-transpose-matrix/867-transpose-matrix-v2.py) | - | - |
| 566 | [Reshape the Matrix](https://leetcode.com/problems/reshape-the-matrix/) | Easy | Matrices | Index mapping | - | Python3 | `O(n * m)` | `O(1)` | [code](566-reshape-the-matrix/566-reshape-the-matrix.py) | - | - |
| 566 | [Reshape the Matrix](https://leetcode.com/problems/reshape-the-matrix/) | Easy | Matrices | Index mapping | v2 **optimal** | Python3 | `O(n * m)` | `O(1)` | [code](566-reshape-the-matrix/566-reshape-the-matrix-OPTIMAL-v2.py) | - | - |
| 566 | [Reshape the Matrix](https://leetcode.com/problems/reshape-the-matrix/) | Easy | Matrices | Index mapping | v3 **optimal** | Python3 | `O(n * m)` | `O(1)` | [code](566-reshape-the-matrix/566-reshape-the-matrix-OPTIMAL-v3.py) | - | - |
| 566 | [Reshape the Matrix](https://leetcode.com/problems/reshape-the-matrix/) | Easy | Matrices | Flatten | v4 **optimal** | Python3 | `O(n * m)` | `O(n * m)` | [code](566-reshape-the-matrix/566-reshape-the-matrix-OPTIMAL-v4.py) | - | - |
| 566 | [Reshape the Matrix](https://leetcode.com/problems/reshape-the-matrix/) | Easy | Matrices | Flatten | v5 | Python3 | `O(n * m)` | `O(n * m)` | [code](566-reshape-the-matrix/566-reshape-the-matrix-v5.py) | - | - |
| 566 | [Reshape the Matrix](https://leetcode.com/problems/reshape-the-matrix/) | Easy | Matrices | NumPy reshape | v6 | Python3 | `O(n * m)` | `O(n * m)` | [code](566-reshape-the-matrix/566-reshape-the-matrix-v6.py) | - | - |
| 766 | [Toeplitz Matrix](https://leetcode.com/problems/toeplitz-matrix/) | Easy | Matrices | Diagonal groups | - | Python3 | `O(n * m)` | `O(1)` | [code](766-toeplitz-matrix/766-toeplitz-matrix.py) | - | - |
| 498 | [Diagonal Traverse](https://leetcode.com/problems/diagonal-traverse/) | Medium | Matrices | Diagonal buckets | v3 **optimal** | Python3 | `O(m * n)` | `O(m * n)` | [code](498-diagonal-traverse/498-diagonal-traverse-v3-OPTIMAL-SHORT.py) | - | - |
| 54 | [Spiral Matrix](https://leetcode.com/problems/spiral-matrix/) | Medium | Matrices | Layer traversal | - | Python3 | `O(m * n)` | `O(1)` | [code](54-spiral-matrix/54-spiral-matrix.py) | - | - |
| 59 | [Spiral Matrix II](https://leetcode.com/problems/spiral-matrix-ii/) | Medium | Matrices | Layer fill | - | Python3 | `O(n^2)` | `O(1)` | [code](59-spiral-matrix-ii/59-spiral-matrix-ii.py) | - | - |
| 48 | [Rotate Image](https://leetcode.com/problems/rotate-image/) | Medium | Matrices | In-place rotation | - | Python3 | `O(n^2)` | `O(1)` | [code](48-rotate-image/48-rotate-image.py) | - | - |
| 83 | [Remove Duplicates from Sorted List](https://leetcode.com/problems/remove-duplicates-from-sorted-list/) | Easy | Linked Lists | One pass | - | C++ | `O(n)` | `O(1)` | [code](remove-duplicates-from-sorted-list.cpp) | - | - |
| 82 | [Remove Duplicates from Sorted List II](https://leetcode.com/problems/remove-duplicates-from-sorted-list-ii/) | Medium | Linked Lists | One pass | - | C++ | `O(n)` | `O(1)` | [code](remove-duplicates-from-sorted-list-ii/remove-duplicates-from-sorted-list-ii.cpp) | - | - |
| 1721 | [Swapping Nodes in a Linked List](https://leetcode.com/problems/swapping-nodes-in-a-linked-list/) | Medium | Linked Lists | Two pointers | - | C++ | `O(n)` | `O(1)` | [code](swapping-nodes-in-a-linked-list.cpp) | - | - |
| 2 | [Add Two Numbers](https://leetcode.com/problems/add-two-numbers/) | Medium | Linked Lists | Digit sum | - | C++ | `O(n)` | `O(1)` | [code](add-two-numbers.cpp) | - | - |
| 206 | [Reverse Linked List](https://leetcode.com/problems/reverse-linked-list/) | Easy | Linked Lists | Iterative reversal | - | C++ | `O(n)` | `O(1)` | [code](reverse-linked-list.cpp) | - | - |
| 1669 | [Merge In Between Linked Lists](https://leetcode.com/problems/merge-in-between-linked-lists/) | Medium | Linked Lists | Splice | - | C++ | `O(n + m)` | `O(1)` | [code](merge-in-between-linked-lists.cpp) | - | - |
| 138 | [Copy List with Random Pointer](https://leetcode.com/problems/copy-list-with-random-pointer/) | Medium | Linked Lists | Interweave | v3 **optimal** | Python3 | `O(n)` | `O(1)` | [code](138-copy-list-with-random-pointer/138-copy-list-with-random-pointer-v3_OPTIMAL_INTERWEAVE.py) | - | - |
| 19 | [Remove Nth Node From End of List](https://leetcode.com/problems/remove-nth-node-from-end-of-list/) | Medium | Linked Lists | Recursion | - | C++ | `O(n)` | `O(n)` | [code](remove-nth-node-from-end-of-list.cpp) | - | - |
| 26 | [Remove Duplicates from Sorted Array](https://leetcode.com/problems/remove-duplicates-from-sorted-array/) | Easy | Sorting | Two pointers | - | Python3 | `O(n)` | `O(1)` | [code](26-remove-duplicates-from-sorted-array/remove-duplicates-from-sorted-array.py) | - | - |
| 88 | [Merge Sorted Array](https://leetcode.com/problems/merge-sorted-array/) | Easy | Sorting | Two-pointer merge | **optimal** | Python3 | `O(m + n)` | `O(m + n)` | [code](88-merge-sorted-array/88-merge-sorted-array-OPTIMAL.py) | - | - |
| 88 | [Merge Sorted Array](https://leetcode.com/problems/merge-sorted-array/) | Easy | Sorting | Two pointers and rotate | v2 | Python3 | `O(m + n)` | `O(1)` | [code](88-merge-sorted-array/88-merge-sorted-array-v2.py) | - | - |
| 252 | [Meeting Rooms](https://leetcode.com/problems/meeting-rooms/) | Easy | Sorting | Sort and scan | v1 | Python3 | `O(n log n)` | `O(n)` | [code](252-meeting-rooms/252-meeting-rooms-v1.py) | - | - |
| 1828 | [Queries on Number of Points Inside a Circle](https://leetcode.com/problems/queries-on-number-of-points-inside-a-circle/) | Medium | Geometry | Brute force | - | C++ | `O(q * p)` | `O(1)` | [code](queries-on-number-of-points-inside-a-circle.cpp) | - | - |
### Data Structures

| ID | Problem | Difficulty | Topic | Approach | Version | Language | Time-Complexity | Extra-Space | Source Code | LeetCode Solution | Instagram Post |
|---:|---|---|---|---|---|---|---|---|---|---|---|
| 20 | [Valid Parentheses](https://leetcode.com/problems/valid-parentheses/) | Easy | Strings | Stack | - | Python3 | `O(n)` | `O(n)` | [code](20-valid-parentheses/20-valid-parentheses.py) | - | [post](https://www.instagram.com/p/DLuUbhSAso6/) |
| 20 | [Valid Parentheses](https://leetcode.com/problems/valid-parentheses/) | Easy | Strings | Stack | - | C# | `O(n)` | `O(n)` | [code](20-valid-parentheses/ValidParentheses/Solution.cs) | - | - |
| 1 | [Two Sum](https://leetcode.com/problems/two-sum/) | Easy | Arrays | Hash map | - | C++ | `O(n)` | `O(n)` | [code](two-sum.cpp) | - | - |
| 169 | [Majority Element](https://leetcode.com/problems/majority-element/) | Easy | Arrays | Hash map | - | Python3 | `O(n)` | `O(n)` | [code](169-majority-element/169-majority-element.py) | - | - |
| 217 | [Contains Duplicate](https://leetcode.com/problems/contains-duplicate/) | Easy | Arrays | Hash map | v3 | Python3 | `O(n)` | `O(n)` | [code](217-contains-duplicate/217-contains-duplicate-v3.py) | - | - |
| 1603 | [Design Parking System](https://leetcode.com/problems/design-parking-system/) | Easy | Arrays | Hash map | v1 | Python3 | `O(1)` | `O(1)` | [code](1603-design-parking-system/1603-design-parking-system-v1.py) | - | - |
| 49 | [Group Anagrams](https://leetcode.com/problems/group-anagrams/) | Medium | Strings | Hash map | v1 | Python3 | `O(n * k log k)` | `O(n * k)` | [code](49-group-anagrams/49-group-anagrams-v1_SORT.py) | - | - |
| 49 | [Group Anagrams](https://leetcode.com/problems/group-anagrams/) | Medium | Strings | Hash map | v2 **optimal** | Python3 | `O(n * k log k)` | `O(n * k)` | [code](49-group-anagrams/49-group-anagrams-v2_OPTIMAL_SORT.py) | - | - |
| 138 | [Copy List with Random Pointer](https://leetcode.com/problems/copy-list-with-random-pointer/) | Medium | Linked Lists | Hash map | v1 | Python3 | `O(n)` | `O(n)` | [code](138-copy-list-with-random-pointer/138-copy-list-with-random-pointer-v1_ID_HASH_MAP.py) | - | - |
| 138 | [Copy List with Random Pointer](https://leetcode.com/problems/copy-list-with-random-pointer/) | Medium | Linked Lists | Hash map | v2 | Python3 | `O(n)` | `O(n)` | [code](138-copy-list-with-random-pointer/138-copy-list-with-random-pointer-v2_NODE_HASH_MAP.py) | - | - |
| 454 | [4Sum II](https://leetcode.com/problems/4sum-ii/) | Medium | Arrays | Hash map | - | Python3 | `O(n^2)` | `O(n^2)` | [code](454-4sum-ii/454-4sum-ii.py) | - | - |
| 454 | [4Sum II](https://leetcode.com/problems/4sum-ii/) | Medium | Arrays | Hash map | v2 **optimal** | Python3 | `O(n^2)` | `O(n^2)` | [code](454-4sum-ii/454-4sum-ii-v2-OPTIMAL.py) | - | - |
| 217 | [Contains Duplicate](https://leetcode.com/problems/contains-duplicate/) | Easy | Arrays | Hash set | v4 **optimal** | Python3 | `O(n)` | `O(n)` | [code](217-contains-duplicate/217-contains-duplicate-OPTIMAL-v4.py) | - | - |
| 2357 | [Make Array Zero by Subtracting Equal Amounts](https://leetcode.com/problems/make-array-zero-by-subtracting-equal-amounts/) | Easy | Arrays | Hash set | v1 | Python3 | `O(n)` | `O(n)` | [code](2357-make-array-zero-by-subtracting-equal-amounts/2357-make-array-zero-by-subtracting-equal-amounts-v1.py) | - | - |
| 121 | [Best Time to Buy and Sell Stock](https://leetcode.com/problems/best-time-to-buy-and-sell-stock/) | Easy | Arrays | Heap | v1 | Python3 | `O(n log n)` | `O(n)` | [code](121-best-time-to-buy-and-sell-stock/121-best-time-to-buy-and-sell-stock-v1_HEAP.py) | - | - |
| 1710 | [Maximum Units on a Truck](https://leetcode.com/problems/maximum-units-on-a-truck/) | Easy | Arrays | Heap | v1 | Python3 | `O(n log n)` | `O(n)` | [code](1710-maximum-units-on-a-truck/1710-maximum-units-on-a-truck-v1_HEAP.py) | - | - |
| 253 | [Meeting Rooms II](https://leetcode.com/problems/meeting-rooms-ii/) | Medium | Sorting | Heap | v1 | Python3 | `O(n log n)` | `O(n)` | [code](253-meeting-rooms-ii/253-meeting-rooms-ii-v1_HEAP.py) | - | - |
| 253 | [Meeting Rooms II](https://leetcode.com/problems/meeting-rooms-ii/) | Medium | Sorting | Heap | v1-2 | Python3 | `O(n log n)` | `O(n)` | [code](253-meeting-rooms-ii/253-meeting-rooms-ii-v1-2_HEAP.py) | - | - |
| 253 | [Meeting Rooms II](https://leetcode.com/problems/meeting-rooms-ii/) | Medium | Sorting | Heap | v1-3 **optimal** | Python3 | `O(n log n)` | `O(n)` | [code](253-meeting-rooms-ii/253-meeting-rooms-ii-v1-3_OPTIMAL_HEAP.py) | - | - |
| 128 | [Longest Consecutive Sequence](https://leetcode.com/problems/longest-consecutive-sequence/) | Medium | Arrays | Hash set | v3 **optimal** | Python3 | `O(n)` | `O(n)` | [code](128-longest-consecutive-sequence/128-longest-consecutive-sequence-v3-OPTIMAL.py) | - | - |
| 128 | [Longest Consecutive Sequence](https://leetcode.com/problems/longest-consecutive-sequence/) | Medium | Arrays | Union-find | v2 | Python3 | `O(n α(n))` | `O(n)` | [code](128-longest-consecutive-sequence/128-longest-consecutive-sequence-v2-GRAPH-UF.py) | - | - |
| 1971 | [Find if Path Exists in Graph](https://leetcode.com/problems/find-if-path-exists-in-graph/) | Easy | Graphs | Union-find | v3 **optimal** | Python3 | `O((n + m) α(n))` | `O(n)` | [code](1971-find-if-path-exists-in-graph/1971-find-if-path-exists-in-graph-v3_OPTIMAL_UNION_FIND.py) | [solution](https://leetcode.com/problems/find-if-path-exists-in-graph/solutions/8628495/solution-unionfind-disjoint-set-union-ap-zgvi/) | [post](https://www.instagram.com/p/DgUbYgOgRxZ/) |
| 200 | [Number of Islands](https://leetcode.com/problems/number-of-islands/) | Medium | Graphs | Union-find | v2 | Python3 | `O(m * n)` | `O(m * n)` | [code](200-number-of-islands/200-number-of-islands-v2.py) | - | - |

### Algorithms

| ID | Problem | Difficulty | Topic | Approach | Version | Language | Time-Complexity | Extra-Space | Source Code | LeetCode Solution | Instagram Post |
|---:|---|---|---|---|---|---|---|---|---|---|---|
| 69 | [Sqrt(x)](https://leetcode.com/problems/sqrtx/) | Easy | Math | Binary search | **optimal** | Python3 | `O(log x)` | `O(1)` | [code](69-sqrt/69-sqrt-OPTIMAL.py) | - | [post](https://www.instagram.com/p/DLwswn8gKZt/) |
| 70 | [Climbing Stairs](https://leetcode.com/problems/climbing-stairs/) | Easy | Math | Dynamic programming | v1 | Python3 | `O(n)` | `O(1)` | [code](70-climbing-stairs/70-climbing-stairs-v1.py) | - | - |
| 62 | [Unique Paths](https://leetcode.com/problems/unique-paths/) | Medium | Math | Dynamic programming | v1 | Python3 | `O(m * n)` | `O(m * n)` | [code](62-unique-paths/62-unique-paths-v1_DP.py) | - | - |
| 22 | [Generate Parentheses](https://leetcode.com/problems/generate-parentheses/) | Medium | Strings | Backtracking | v2 | Python3 | `O(4^n / sqrt(n))` | `O(n)` | [code](22-generate-parentheses/22-generate-parentheses-v2.py) | - | - |
| 28 | [Find the Index of the First Occurrence in a String](https://leetcode.com/problems/find-the-index-of-the-first-occurrence-in-a-string/) | Easy | Strings | KMP | **optimal** | Python3 | `O(n + m)` | `O(m)` | [code](28-find-the-index-of-the-first-occurrence-in-a-string/28-find-the-index-of-the-first-occurrence-in-a-string-OPTIMAL.py) | - | [post](https://www.instagram.com/p/DLuHjLqAYqQ/) |
| 28 | [Find the Index of the First Occurrence in a String](https://leetcode.com/problems/find-the-index-of-the-first-occurrence-in-a-string/) | Easy | Strings | KMP | v2 **optimal** | Python3 | `O(n + m)` | `O(n + m)` | [code](28-find-the-index-of-the-first-occurrence-in-a-string/28-find-the-index-of-the-first-occurrence-in-a-string-OPTIMAL-v2.py) | - | - |
| 217 | [Contains Duplicate](https://leetcode.com/problems/contains-duplicate/) | Easy | Arrays | Sort | v1 | Python3 | `O(n log n)` | `O(n)` | [code](217-contains-duplicate/217-contains-duplicate-v1.py) | - | - |
| 217 | [Contains Duplicate](https://leetcode.com/problems/contains-duplicate/) | Easy | Arrays | Sort | v2 | Python3 | `O(n log n)` | `O(n)` | [code](217-contains-duplicate/217-contains-duplicate-v2.py) | - | - |
| 1710 | [Maximum Units on a Truck](https://leetcode.com/problems/maximum-units-on-a-truck/) | Easy | Arrays | Sort | v2 **optimal** | Python3 | `O(n log n)` | `O(1)` | [code](1710-maximum-units-on-a-truck/1710-maximum-units-on-a-truck-v2_OPTIMAL_SORT.py) | - | - |
| 128 | [Longest Consecutive Sequence](https://leetcode.com/problems/longest-consecutive-sequence/) | Medium | Arrays | Sort | v1 | Python3 | `O(n log n)` | `O(n)` | [code](128-longest-consecutive-sequence/128-longest-consecutive-sequence-v1-BRUTE-FORCE.py) | - | - |
| 35 | [Search Insert Position](https://leetcode.com/problems/search-insert-position/) | Easy | Arrays | Lower bound | - | Python3 | `O(log n)` | `O(1)` | [code](35-search-insert-position/35-search-insert-position.py) | - | - |
| 954 | [Array of Doubled Pairs](https://leetcode.com/problems/array-of-doubled-pairs/) | Medium | Arrays | Sort and hash map | v1 | Python3 | `O(n log n)` | `O(n)` | [code](954-array-of-doubled-pairs/954-array-of-doubled-pairs-v1.py) | - | - |
| 954 | [Array of Doubled Pairs](https://leetcode.com/problems/array-of-doubled-pairs/) | Medium | Arrays | Greedy hash map | v2 **optimal** | Python3 | `O(n log n)` | `O(n)` | [code](954-array-of-doubled-pairs/954-array-of-doubled-pairs-v2-INTERVIEW-OPTIMAL.py) | - | - |
| 954 | [Array of Doubled Pairs](https://leetcode.com/problems/array-of-doubled-pairs/) | Medium | Arrays | Greedy hash map | v3 **optimal** | Python3 | `O(n log n)` | `O(n)` | [code](954-array-of-doubled-pairs/954-array-of-doubled-pairs-v3-OPTIMAL.py) | - | - |
| 100 | [Same Tree](https://leetcode.com/problems/same-tree/) | Easy | Trees | DFS | v1 | Python3 | `O(n)` | `O(h)` | [code](100-same-tree/100-same-tree-v1.py) | - | - |
| 104 | [Maximum Depth of Binary Tree](https://leetcode.com/problems/maximum-depth-of-binary-tree/) | Easy | Trees | DFS | v1 | Python3 | `O(n)` | `O(h)` | [code](104-maximum-depth-of-binary-tree/104-maximum-depth-of-binary-tree-v1_DFS.py) | - | - |
| 104 | [Maximum Depth of Binary Tree](https://leetcode.com/problems/maximum-depth-of-binary-tree/) | Easy | Trees | DFS | v2 | Python3 | `O(n)` | `O(h)` | [code](104-maximum-depth-of-binary-tree/104-maximum-depth-of-binary-tree-v2_DFS.py) | - | - |
| 104 | [Maximum Depth of Binary Tree](https://leetcode.com/problems/maximum-depth-of-binary-tree/) | Easy | Trees | BFS | v3 **optimal** | Python3 | `O(n)` | `O(n)` | [code](104-maximum-depth-of-binary-tree/104-maximum-depth-of-binary-tree-v3_OPTIMAL_BFS.py) | [solution](https://leetcode.com/problems/maximum-depth-of-binary-tree/solutions/8629874/optimal-solution-bfs-breadth-first-searc-ofmk/) | [post](https://www.instagram.com/p/DgYwLRjgWpj/) |
| 124 | [Binary Tree Maximum Path Sum](https://leetcode.com/problems/binary-tree-maximum-path-sum/) | Hard | Trees | DFS | - | C++ | `O(n)` | `O(h)` | [code](binary-tree-maximum-path-sum.cpp) | - | - |
| 1038 | [Binary Search Tree to Greater Sum Tree](https://leetcode.com/problems/binary-search-tree-to-greater-sum-tree/) | Medium | Trees | Reverse inorder | - | C++ | `O(n)` | `O(h)` | [code](binary-search-tree-to-greater-sum-tree.cpp) | - | - |
| 1971 | [Find if Path Exists in Graph](https://leetcode.com/problems/find-if-path-exists-in-graph/) | Easy | Graphs | BFS | v1 | Python3 | `O(n + m)` | `O(n + m)` | [code](1971-find-if-path-exists-in-graph/1971-find-if-path-exists-in-graph-v1_BFS.py) | [solution](https://leetcode.com/problems/find-if-path-exists-in-graph/solutions/6931634/solution-bfs-bread-first-search-approach-tufb/) | - |
| 200 | [Number of Islands](https://leetcode.com/problems/number-of-islands/) | Medium | Graphs | BFS | v1 | Python3 | `O(m * n)` | `O(m * n)` | [code](200-number-of-islands/200-number-of-islands-v1.py) | - | - |
| 1971 | [Find if Path Exists in Graph](https://leetcode.com/problems/find-if-path-exists-in-graph/) | Easy | Graphs | DFS | v2 | Python3 | `O(n + m)` | `O(n + m)` | [code](1971-find-if-path-exists-in-graph/1971-find-if-path-exists-in-graph-v2_DFS.py) | - | - |
| 1971 | [Find if Path Exists in Graph](https://leetcode.com/problems/find-if-path-exists-in-graph/) | Easy | Graphs | DFS | v2-2 | Python3 | `O(n + m)` | `O(n + m)` | [code](1971-find-if-path-exists-in-graph/1971-find-if-path-exists-in-graph-v2-2_DFS.py) | - | - |
| 200 | [Number of Islands](https://leetcode.com/problems/number-of-islands/) | Medium | Graphs | DFS | v3 | Python3 | `O(m * n)` | `O(m * n)` | [code](200-number-of-islands/200-number-of-islands-v3.py) | - | - |
| 200 | [Number of Islands](https://leetcode.com/problems/number-of-islands/) | Medium | Graphs | DFS | v4 **optimal** | Python3 | `O(m * n)` | `O(m * n)` | [code](200-number-of-islands/200-number-of-islands-v4_OPTIMAL_CODE_DFS.py) | - | - |
| 200 | [Number of Islands](https://leetcode.com/problems/number-of-islands/) | Medium | Graphs | DFS | v5 **optimal** | Python3 | `O(m * n)` | `O(m * n)` | [code](200-number-of-islands/200-number-of-islands-v5_OPTIMAL_EXECUTION_TIME_DFS.py) | - | - |
| 207 | [Course Schedule](https://leetcode.com/problems/course-schedule/) | Medium | Graphs | DFS | v1 | Python3 | `O(n + m)` | `O(n + m)` | [code](207-course-schedule/207-course-schedule-v1_DFS.py) | - | - |
| 207 | [Course Schedule](https://leetcode.com/problems/course-schedule/) | Medium | Graphs | DFS | v2 | Python3 | `O(n + m)` | `O(n + m)` | [code](207-course-schedule/207-course-schedule-v2_DFS.py) | - | - |
| 797 | [All Paths From Source to Target](https://leetcode.com/problems/all-paths-from-source-to-target/) | Medium | Graphs | DFS | - | C++ | `O(2^n * n)` | `O(n)` | [code](all-paths-from-source-to-target.cpp) | - | - |
| 3481 | [Apply Substitutions](https://leetcode.com/problems/apply-substitutions/) | Medium | Graphs | DFS | v2 **optimal** | Python3 | `O(S)`<br>`S = substituted length` | `O(n + S)` | [code](3481-apply-substitutions/3481-apply-substitutions-v2_OPTIMAL_DFS.py) | - | - |
| 207 | [Course Schedule](https://leetcode.com/problems/course-schedule/) | Medium | Graphs | Kahn | v3 **optimal** | Python3 | `O(n + m)` | `O(n + m)` | [code](207-course-schedule/207-course-schedule-v3_OPTIMAL_KAHN.py) | - | - |
| 3481 | [Apply Substitutions](https://leetcode.com/problems/apply-substitutions/) | Medium | Graphs | Kahn | v1 | Python3 | `O(n * S)`<br>`S = substituted length` | `O(n + S)` | [code](3481-apply-substitutions/3481-apply-substitutions-v1_KAHN.py) | - | - |
| 3481 | [Apply Substitutions](https://leetcode.com/problems/apply-substitutions/) | Medium | Graphs | Kahn | v1-2 | Python3 | `O(n * S)`<br>`S = substituted length` | `O(n + S)` | [code](3481-apply-substitutions/3481-apply-substitutions-v1-2_KAHN.py) | - | - |
### Heuristics

| ID | Problem | Difficulty | Topic | Approach | Version | Language | Time-Complexity | Extra-Space | Source Code | LeetCode Solution | Instagram Post |
|---:|---|---|---|---|---|---|---|---|---|---|---|
| 69 | [Sqrt(x)](https://leetcode.com/problems/sqrtx/) | Easy | Math | Newton's method | v2 | Python3 | `O(log x)` | `O(1)` | [code](69-sqrt/69-sqrt-v2.py) | - | - |
| 169 | [Majority Element](https://leetcode.com/problems/majority-element/) | Easy | Arrays | Boyer-Moore | v2 **optimal** | Python3 | `O(n)` | `O(1)` | [code](169-majority-element/169-majority-element-OPTIMAL-v2.py) | - | - |

---

## 🧠 Topics

Approaches that appear in the index, in the order defined by `### Orden` in `AGENTS.md`.

### Techniques

Brute force, simulation, counting, split, one pass, buy-sell state, reverse scan, digit reversal, reverse, vertical scan, pair scan, pair scan and map lookup, combinatorics, neighbor check, transpose, index mapping, flatten, NumPy reshape, diagonal groups, diagonal buckets, two pointers, two-pointer merge, digit sum, iterative reversal, two pointers and rotate, sort and scan, layer traversal, layer fill, in-place rotation, splice, interweave, recursion, brute-force recursion.

### Data Structures

Stack, hash map, hash set, heap, union-find.

### Algorithms

Sort, binary search, dynamic programming, lower bound, BFS, DFS, Kahn, reverse inorder, sort and hash map, greedy hash map, backtracking, KMP.

### Heuristics

Boyer-Moore, Newton's method.

---

## 🔢 Solutions by ID

The same implementations, in one table, ordered only by problem ID and then by version.

| ID | Problem | Difficulty | Approach | Version | Language | Time-Complexity | Extra-Space | Source Code | LeetCode Solution | Instagram Post |
|---:|---|---|---|---|---|---|---|---|---|---|
| 1 | [Two Sum](https://leetcode.com/problems/two-sum/) | Easy | Hash map | - | C++ | `O(n)` | `O(n)` | [code](two-sum.cpp) | - | - |
| 2 | [Add Two Numbers](https://leetcode.com/problems/add-two-numbers/) | Medium | Digit sum | - | C++ | `O(n)` | `O(1)` | [code](add-two-numbers.cpp) | - | - |
| 9 | [Palindrome Number](https://leetcode.com/problems/palindrome-number/) | Easy | Digit reversal | - | C# | `O(log x)` | `O(1)` | [code](palindrome-number/palindrome-number.cs) | - | - |
| 13 | [Roman to Integer](https://leetcode.com/problems/roman-to-integer/) | Easy | Pair scan | - | C# | `O(n)` | `O(1)` | [code](13-roman-to-integer/13-roman-to-integer.cs) | - | - |
| 13 | [Roman to Integer](https://leetcode.com/problems/roman-to-integer/) | Easy | Pair scan and map lookup | - | C# | `O(n)` | `O(1)` | [code](13-roman-to-integer/RomanToIntProject/Solution.cs) | - | - |
| 14 | [Longest Common Prefix](https://leetcode.com/problems/longest-common-prefix/) | Easy | Vertical scan | - | C++ | `O(S)` | `O(1)` | [code](longest-common-prefix.cpp) | - | - |
| 19 | [Remove Nth Node From End of List](https://leetcode.com/problems/remove-nth-node-from-end-of-list/) | Medium | Recursion | - | C++ | `O(n)` | `O(n)` | [code](remove-nth-node-from-end-of-list.cpp) | - | - |
| 20 | [Valid Parentheses](https://leetcode.com/problems/valid-parentheses/) | Easy | Stack | - | Python3 | `O(n)` | `O(n)` | [code](20-valid-parentheses/20-valid-parentheses.py) | - | [post](https://www.instagram.com/p/DLuUbhSAso6/) |
| 20 | [Valid Parentheses](https://leetcode.com/problems/valid-parentheses/) | Easy | Stack | - | C# | `O(n)` | `O(n)` | [code](20-valid-parentheses/ValidParentheses/Solution.cs) | - | - |
| 22 | [Generate Parentheses](https://leetcode.com/problems/generate-parentheses/) | Medium | Brute-force recursion | v1 | Python3 | `O(4^n * n)` | `O(n)` | [code](22-generate-parentheses/22-generate-parentheses-v1.py) | - | - |
| 22 | [Generate Parentheses](https://leetcode.com/problems/generate-parentheses/) | Medium | Backtracking | v2 | Python3 | `O(4^n / sqrt(n))` | `O(n)` | [code](22-generate-parentheses/22-generate-parentheses-v2.py) | - | - |
| 26 | [Remove Duplicates from Sorted Array](https://leetcode.com/problems/remove-duplicates-from-sorted-array/) | Easy | Two pointers | - | Python3 | `O(n)` | `O(1)` | [code](26-remove-duplicates-from-sorted-array/remove-duplicates-from-sorted-array.py) | - | - |
| 27 | [Remove Element](https://leetcode.com/problems/remove-element/) | Easy | Two pointers | - | Python3 | `O(n)` | `O(1)` | [code](27-remove-element/remove-element.py) | - | - |
| 28 | [Find the Index of the First Occurrence in a String](https://leetcode.com/problems/find-the-index-of-the-first-occurrence-in-a-string/) | Easy | Brute force | - | Python3 | `O(n * m)` | `O(1)` | [code](28-find-the-index-of-the-first-occurrence-in-a-string/28-find-the-index-of-the-first-occurrence-in-a-string-BRUTEFORCE.py) | - | - |
| 28 | [Find the Index of the First Occurrence in a String](https://leetcode.com/problems/find-the-index-of-the-first-occurrence-in-a-string/) | Easy | KMP | **optimal** | Python3 | `O(n + m)` | `O(m)` | [code](28-find-the-index-of-the-first-occurrence-in-a-string/28-find-the-index-of-the-first-occurrence-in-a-string-OPTIMAL.py) | - | [post](https://www.instagram.com/p/DLuHjLqAYqQ/) |
| 28 | [Find the Index of the First Occurrence in a String](https://leetcode.com/problems/find-the-index-of-the-first-occurrence-in-a-string/) | Easy | KMP | v2 **optimal** | Python3 | `O(n + m)` | `O(n + m)` | [code](28-find-the-index-of-the-first-occurrence-in-a-string/28-find-the-index-of-the-first-occurrence-in-a-string-OPTIMAL-v2.py) | - | - |
| 35 | [Search Insert Position](https://leetcode.com/problems/search-insert-position/) | Easy | Lower bound | - | Python3 | `O(log n)` | `O(1)` | [code](35-search-insert-position/35-search-insert-position.py) | - | - |
| 48 | [Rotate Image](https://leetcode.com/problems/rotate-image/) | Medium | In-place rotation | - | Python3 | `O(n^2)` | `O(1)` | [code](48-rotate-image/48-rotate-image.py) | - | - |
| 49 | [Group Anagrams](https://leetcode.com/problems/group-anagrams/) | Medium | Hash map | v1 | Python3 | `O(n * k log k)` | `O(n * k)` | [code](49-group-anagrams/49-group-anagrams-v1_SORT.py) | - | - |
| 49 | [Group Anagrams](https://leetcode.com/problems/group-anagrams/) | Medium | Hash map | v2 **optimal** | Python3 | `O(n * k log k)` | `O(n * k)` | [code](49-group-anagrams/49-group-anagrams-v2_OPTIMAL_SORT.py) | - | - |
| 54 | [Spiral Matrix](https://leetcode.com/problems/spiral-matrix/) | Medium | Layer traversal | - | Python3 | `O(m * n)` | `O(1)` | [code](54-spiral-matrix/54-spiral-matrix.py) | - | - |
| 58 | [Length of Last Word](https://leetcode.com/problems/length-of-last-word/) | Easy | Split | v1 | Python3 | `O(n)` | `O(n)` | [code](58-length-of-last-word/58-length-of-last-word-v1.py) | - | - |
| 59 | [Spiral Matrix II](https://leetcode.com/problems/spiral-matrix-ii/) | Medium | Layer fill | - | Python3 | `O(n^2)` | `O(1)` | [code](59-spiral-matrix-ii/59-spiral-matrix-ii.py) | - | - |
| 62 | [Unique Paths](https://leetcode.com/problems/unique-paths/) | Medium | Dynamic programming | v1 | Python3 | `O(m * n)` | `O(m * n)` | [code](62-unique-paths/62-unique-paths-v1_DP.py) | - | - |
| 62 | [Unique Paths](https://leetcode.com/problems/unique-paths/) | Medium | Combinatorics | v2 **optimal** | Python3 | `O(min(K, N - K))`<br>`N = m + n - 2`<br>`K = m - 1` | `O(1)` | [code](62-unique-paths/62-unique-paths-v2_OPTIMAL_COMBINATORICS.py) | - | - |
| 66 | [Plus One](https://leetcode.com/problems/plus-one/) | Easy | Digit sum | v1 | Python3 | `O(n)` | `O(1)` | [code](66-plus-one/66-plus-one-v1.py) | - | - |
| 69 | [Sqrt(x)](https://leetcode.com/problems/sqrtx/) | Easy | Binary search | **optimal** | Python3 | `O(log x)` | `O(1)` | [code](69-sqrt/69-sqrt-OPTIMAL.py) | - | [post](https://www.instagram.com/p/DLwswn8gKZt/) |
| 69 | [Sqrt(x)](https://leetcode.com/problems/sqrtx/) | Easy | Newton's method | v2 | Python3 | `O(log x)` | `O(1)` | [code](69-sqrt/69-sqrt-v2.py) | - | - |
| 70 | [Climbing Stairs](https://leetcode.com/problems/climbing-stairs/) | Easy | Dynamic programming | v1 | Python3 | `O(n)` | `O(1)` | [code](70-climbing-stairs/70-climbing-stairs-v1.py) | - | - |
| 82 | [Remove Duplicates from Sorted List II](https://leetcode.com/problems/remove-duplicates-from-sorted-list-ii/) | Medium | One pass | - | C++ | `O(n)` | `O(1)` | [code](remove-duplicates-from-sorted-list-ii/remove-duplicates-from-sorted-list-ii.cpp) | - | - |
| 83 | [Remove Duplicates from Sorted List](https://leetcode.com/problems/remove-duplicates-from-sorted-list/) | Easy | One pass | - | C++ | `O(n)` | `O(1)` | [code](remove-duplicates-from-sorted-list.cpp) | - | - |
| 88 | [Merge Sorted Array](https://leetcode.com/problems/merge-sorted-array/) | Easy | Two-pointer merge | **optimal** | Python3 | `O(m + n)` | `O(m + n)` | [code](88-merge-sorted-array/88-merge-sorted-array-OPTIMAL.py) | - | - |
| 88 | [Merge Sorted Array](https://leetcode.com/problems/merge-sorted-array/) | Easy | Two pointers and rotate | v2 | Python3 | `O(m + n)` | `O(1)` | [code](88-merge-sorted-array/88-merge-sorted-array-v2.py) | - | - |
| 100 | [Same Tree](https://leetcode.com/problems/same-tree/) | Easy | DFS | v1 | Python3 | `O(n)` | `O(h)` | [code](100-same-tree/100-same-tree-v1.py) | - | - |
| 104 | [Maximum Depth of Binary Tree](https://leetcode.com/problems/maximum-depth-of-binary-tree/) | Easy | DFS | v1 | Python3 | `O(n)` | `O(h)` | [code](104-maximum-depth-of-binary-tree/104-maximum-depth-of-binary-tree-v1_DFS.py) | - | - |
| 104 | [Maximum Depth of Binary Tree](https://leetcode.com/problems/maximum-depth-of-binary-tree/) | Easy | DFS | v2 | Python3 | `O(n)` | `O(h)` | [code](104-maximum-depth-of-binary-tree/104-maximum-depth-of-binary-tree-v2_DFS.py) | - | - |
| 104 | [Maximum Depth of Binary Tree](https://leetcode.com/problems/maximum-depth-of-binary-tree/) | Easy | BFS | v3 **optimal** | Python3 | `O(n)` | `O(n)` | [code](104-maximum-depth-of-binary-tree/104-maximum-depth-of-binary-tree-v3_OPTIMAL_BFS.py) | [solution](https://leetcode.com/problems/maximum-depth-of-binary-tree/solutions/8629874/optimal-solution-bfs-breadth-first-searc-ofmk/) | [post](https://www.instagram.com/p/DgYwLRjgWpj/) |
| 121 | [Best Time to Buy and Sell Stock](https://leetcode.com/problems/best-time-to-buy-and-sell-stock/) | Easy | Heap | v1 | Python3 | `O(n log n)` | `O(n)` | [code](121-best-time-to-buy-and-sell-stock/121-best-time-to-buy-and-sell-stock-v1_HEAP.py) | - | - |
| 121 | [Best Time to Buy and Sell Stock](https://leetcode.com/problems/best-time-to-buy-and-sell-stock/) | Easy | Reverse scan | v1-2 | Python3 | `O(n)` | `O(1)` | [code](121-best-time-to-buy-and-sell-stock/121-best-time-to-buy-and-sell-stock-v1-2_REVERSE_SCAN.py) | - | - |
| 121 | [Best Time to Buy and Sell Stock](https://leetcode.com/problems/best-time-to-buy-and-sell-stock/) | Easy | Buy-sell state | v2 **optimal** | Python3 | `O(n)` | `O(1)` | [code](121-best-time-to-buy-and-sell-stock/121-best-time-to-buy-and-sell-stock-v2_OPTIMAL_GREEDY.py) | - | - |
| 121 | [Best Time to Buy and Sell Stock](https://leetcode.com/problems/best-time-to-buy-and-sell-stock/) | Easy | One pass | v3 | Python3 | `O(n)` | `O(1)` | [code](121-best-time-to-buy-and-sell-stock/121-best-time-to-buy-and-sell-stock-v3_ONE_PASS.py) | - | - |
| 124 | [Binary Tree Maximum Path Sum](https://leetcode.com/problems/binary-tree-maximum-path-sum/) | Hard | DFS | - | C++ | `O(n)` | `O(h)` | [code](binary-tree-maximum-path-sum.cpp) | - | - |
| 125 | [Valid Palindrome](https://leetcode.com/problems/valid-palindrome/) | Easy | Two pointers | v1 | Python3 | `O(n)` | `O(n)` | [code](125-valid-palindrome/125-valid-palindrome-v1_TWO_POINTERS.py) | - | - |
| 125 | [Valid Palindrome](https://leetcode.com/problems/valid-palindrome/) | Easy | Two pointers | v1-2 | Python3 | `O(n)` | `O(n)` | [code](125-valid-palindrome/125-valid-palindrome-v1-2_TWO_POINTERS.py) | - | - |
| 125 | [Valid Palindrome](https://leetcode.com/problems/valid-palindrome/) | Easy | Two pointers | v1-3 | Python3 | `O(n)` | `O(n)` | [code](125-valid-palindrome/125-valid-palindrome-v1-3_TWO_POINTERS.py) | - | - |
| 125 | [Valid Palindrome](https://leetcode.com/problems/valid-palindrome/) | Easy | Reverse | v2 **optimal** | Python3 | `O(n)` | `O(n)` | [code](125-valid-palindrome/125-valid-palindrome-v2_OPTIMAL_REVERSE.py) | - | - |
| 128 | [Longest Consecutive Sequence](https://leetcode.com/problems/longest-consecutive-sequence/) | Medium | Sort | v1 | Python3 | `O(n log n)` | `O(n)` | [code](128-longest-consecutive-sequence/128-longest-consecutive-sequence-v1-BRUTE-FORCE.py) | - | - |
| 128 | [Longest Consecutive Sequence](https://leetcode.com/problems/longest-consecutive-sequence/) | Medium | Union-find | v2 | Python3 | `O(n α(n))` | `O(n)` | [code](128-longest-consecutive-sequence/128-longest-consecutive-sequence-v2-GRAPH-UF.py) | - | - |
| 128 | [Longest Consecutive Sequence](https://leetcode.com/problems/longest-consecutive-sequence/) | Medium | Hash set | v3 **optimal** | Python3 | `O(n)` | `O(n)` | [code](128-longest-consecutive-sequence/128-longest-consecutive-sequence-v3-OPTIMAL.py) | - | - |
| 138 | [Copy List with Random Pointer](https://leetcode.com/problems/copy-list-with-random-pointer/) | Medium | Hash map | v1 | Python3 | `O(n)` | `O(n)` | [code](138-copy-list-with-random-pointer/138-copy-list-with-random-pointer-v1_ID_HASH_MAP.py) | - | - |
| 138 | [Copy List with Random Pointer](https://leetcode.com/problems/copy-list-with-random-pointer/) | Medium | Hash map | v2 | Python3 | `O(n)` | `O(n)` | [code](138-copy-list-with-random-pointer/138-copy-list-with-random-pointer-v2_NODE_HASH_MAP.py) | - | - |
| 138 | [Copy List with Random Pointer](https://leetcode.com/problems/copy-list-with-random-pointer/) | Medium | Interweave | v3 **optimal** | Python3 | `O(n)` | `O(1)` | [code](138-copy-list-with-random-pointer/138-copy-list-with-random-pointer-v3_OPTIMAL_INTERWEAVE.py) | - | - |
| 169 | [Majority Element](https://leetcode.com/problems/majority-element/) | Easy | Hash map | - | Python3 | `O(n)` | `O(n)` | [code](169-majority-element/169-majority-element.py) | - | - |
| 169 | [Majority Element](https://leetcode.com/problems/majority-element/) | Easy | Boyer-Moore | v2 **optimal** | Python3 | `O(n)` | `O(1)` | [code](169-majority-element/169-majority-element-OPTIMAL-v2.py) | - | - |
| 200 | [Number of Islands](https://leetcode.com/problems/number-of-islands/) | Medium | BFS | v1 | Python3 | `O(m * n)` | `O(m * n)` | [code](200-number-of-islands/200-number-of-islands-v1.py) | - | - |
| 200 | [Number of Islands](https://leetcode.com/problems/number-of-islands/) | Medium | Union-find | v2 | Python3 | `O(m * n)` | `O(m * n)` | [code](200-number-of-islands/200-number-of-islands-v2.py) | - | - |
| 200 | [Number of Islands](https://leetcode.com/problems/number-of-islands/) | Medium | DFS | v3 | Python3 | `O(m * n)` | `O(m * n)` | [code](200-number-of-islands/200-number-of-islands-v3.py) | - | - |
| 200 | [Number of Islands](https://leetcode.com/problems/number-of-islands/) | Medium | DFS | v4 **optimal** | Python3 | `O(m * n)` | `O(m * n)` | [code](200-number-of-islands/200-number-of-islands-v4_OPTIMAL_CODE_DFS.py) | - | - |
| 200 | [Number of Islands](https://leetcode.com/problems/number-of-islands/) | Medium | DFS | v5 **optimal** | Python3 | `O(m * n)` | `O(m * n)` | [code](200-number-of-islands/200-number-of-islands-v5_OPTIMAL_EXECUTION_TIME_DFS.py) | - | - |
| 206 | [Reverse Linked List](https://leetcode.com/problems/reverse-linked-list/) | Easy | Iterative reversal | - | C++ | `O(n)` | `O(1)` | [code](reverse-linked-list.cpp) | - | - |
| 207 | [Course Schedule](https://leetcode.com/problems/course-schedule/) | Medium | DFS | v1 | Python3 | `O(n + m)` | `O(n + m)` | [code](207-course-schedule/207-course-schedule-v1_DFS.py) | - | - |
| 207 | [Course Schedule](https://leetcode.com/problems/course-schedule/) | Medium | DFS | v2 | Python3 | `O(n + m)` | `O(n + m)` | [code](207-course-schedule/207-course-schedule-v2_DFS.py) | - | - |
| 207 | [Course Schedule](https://leetcode.com/problems/course-schedule/) | Medium | Kahn | v3 **optimal** | Python3 | `O(n + m)` | `O(n + m)` | [code](207-course-schedule/207-course-schedule-v3_OPTIMAL_KAHN.py) | - | - |
| 217 | [Contains Duplicate](https://leetcode.com/problems/contains-duplicate/) | Easy | Sort | v1 | Python3 | `O(n log n)` | `O(n)` | [code](217-contains-duplicate/217-contains-duplicate-v1.py) | - | - |
| 217 | [Contains Duplicate](https://leetcode.com/problems/contains-duplicate/) | Easy | Sort | v2 | Python3 | `O(n log n)` | `O(n)` | [code](217-contains-duplicate/217-contains-duplicate-v2.py) | - | - |
| 217 | [Contains Duplicate](https://leetcode.com/problems/contains-duplicate/) | Easy | Hash map | v3 | Python3 | `O(n)` | `O(n)` | [code](217-contains-duplicate/217-contains-duplicate-v3.py) | - | - |
| 217 | [Contains Duplicate](https://leetcode.com/problems/contains-duplicate/) | Easy | Hash set | v4 **optimal** | Python3 | `O(n)` | `O(n)` | [code](217-contains-duplicate/217-contains-duplicate-OPTIMAL-v4.py) | - | - |
| 242 | [Valid Anagram](https://leetcode.com/problems/valid-anagram/) | Easy | Counting | v1 | Python3 | `O(n)` | `O(1)` | [code](242-valid-anagram/242-valid-anagram-v1_COUNTING.py) | - | - |
| 242 | [Valid Anagram](https://leetcode.com/problems/valid-anagram/) | Easy | Counting | v1-2 **optimal** | Python3 | `O(n)` | `O(1)` | [code](242-valid-anagram/242-valid-anagram-v1-2_OPTIMAL_COUNTING.py) | - | - |
| 252 | [Meeting Rooms](https://leetcode.com/problems/meeting-rooms/) | Easy | Sort and scan | v1 | Python3 | `O(n log n)` | `O(n)` | [code](252-meeting-rooms/252-meeting-rooms-v1.py) | - | - |
| 253 | [Meeting Rooms II](https://leetcode.com/problems/meeting-rooms-ii/) | Medium | Heap | v1 | Python3 | `O(n log n)` | `O(n)` | [code](253-meeting-rooms-ii/253-meeting-rooms-ii-v1_HEAP.py) | - | - |
| 253 | [Meeting Rooms II](https://leetcode.com/problems/meeting-rooms-ii/) | Medium | Heap | v1-2 | Python3 | `O(n log n)` | `O(n)` | [code](253-meeting-rooms-ii/253-meeting-rooms-ii-v1-2_HEAP.py) | - | - |
| 253 | [Meeting Rooms II](https://leetcode.com/problems/meeting-rooms-ii/) | Medium | Heap | v1-3 **optimal** | Python3 | `O(n log n)` | `O(n)` | [code](253-meeting-rooms-ii/253-meeting-rooms-ii-v1-3_OPTIMAL_HEAP.py) | - | - |
| 348 | [Design Tic-Tac-Toe](https://leetcode.com/problems/design-tic-tac-toe/) | Medium | Simulation | v1 | Python3 | `O(n^2)` | `O(n^2)` | [code](348-design-tic-tac-toe/348-design-tic-tac-toe-v1_SIMULATION.py) | - | - |
| 348 | [Design Tic-Tac-Toe](https://leetcode.com/problems/design-tic-tac-toe/) | Medium | Counting | v2 **optimal** | Python3 | `O(1)` | `O(n)` | [code](348-design-tic-tac-toe/348-design-tic-tac-toe-v2_OPTIMAL_COUNTING.py) | - | - |
| 454 | [4Sum II](https://leetcode.com/problems/4sum-ii/) | Medium | Hash map | - | Python3 | `O(n^2)` | `O(n^2)` | [code](454-4sum-ii/454-4sum-ii.py) | - | - |
| 454 | [4Sum II](https://leetcode.com/problems/4sum-ii/) | Medium | Hash map | v2 **optimal** | Python3 | `O(n^2)` | `O(n^2)` | [code](454-4sum-ii/454-4sum-ii-v2-OPTIMAL.py) | - | - |
| 498 | [Diagonal Traverse](https://leetcode.com/problems/diagonal-traverse/) | Medium | Simulation | v1 **optimal** | Python3 | `O(m * n)` | `O(1)` | [code](498-diagonal-traverse/498-diagonal-traverse-v1-INTERVIEW-OPTIMAL.py) | - | - |
| 498 | [Diagonal Traverse](https://leetcode.com/problems/diagonal-traverse/) | Medium | Simulation | v2 | Python3 | `O(m * n)` | `O(1)` | [code](498-diagonal-traverse/498-diagonal-traverse-v2.py) | - | - |
| 498 | [Diagonal Traverse](https://leetcode.com/problems/diagonal-traverse/) | Medium | Diagonal buckets | v3 **optimal** | Python3 | `O(m * n)` | `O(m * n)` | [code](498-diagonal-traverse/498-diagonal-traverse-v3-OPTIMAL-SHORT.py) | - | - |
| 498 | [Diagonal Traverse](https://leetcode.com/problems/diagonal-traverse/) | Medium | Simulation | v4 **optimal** | Python3 | `O(m * n)` | `O(1)` | [code](498-diagonal-traverse/498-diagonal-traverse-v4-OPTIMAL.py) | - | - |
| 566 | [Reshape the Matrix](https://leetcode.com/problems/reshape-the-matrix/) | Easy | Index mapping | - | Python3 | `O(n * m)` | `O(1)` | [code](566-reshape-the-matrix/566-reshape-the-matrix.py) | - | - |
| 566 | [Reshape the Matrix](https://leetcode.com/problems/reshape-the-matrix/) | Easy | Index mapping | v2 **optimal** | Python3 | `O(n * m)` | `O(1)` | [code](566-reshape-the-matrix/566-reshape-the-matrix-OPTIMAL-v2.py) | - | - |
| 566 | [Reshape the Matrix](https://leetcode.com/problems/reshape-the-matrix/) | Easy | Index mapping | v3 **optimal** | Python3 | `O(n * m)` | `O(1)` | [code](566-reshape-the-matrix/566-reshape-the-matrix-OPTIMAL-v3.py) | - | - |
| 566 | [Reshape the Matrix](https://leetcode.com/problems/reshape-the-matrix/) | Easy | Flatten | v4 **optimal** | Python3 | `O(n * m)` | `O(n * m)` | [code](566-reshape-the-matrix/566-reshape-the-matrix-OPTIMAL-v4.py) | - | - |
| 566 | [Reshape the Matrix](https://leetcode.com/problems/reshape-the-matrix/) | Easy | Flatten | v5 | Python3 | `O(n * m)` | `O(n * m)` | [code](566-reshape-the-matrix/566-reshape-the-matrix-v5.py) | - | - |
| 566 | [Reshape the Matrix](https://leetcode.com/problems/reshape-the-matrix/) | Easy | NumPy reshape | v6 | Python3 | `O(n * m)` | `O(n * m)` | [code](566-reshape-the-matrix/566-reshape-the-matrix-v6.py) | - | - |
| 766 | [Toeplitz Matrix](https://leetcode.com/problems/toeplitz-matrix/) | Easy | Diagonal groups | - | Python3 | `O(n * m)` | `O(1)` | [code](766-toeplitz-matrix/766-toeplitz-matrix.py) | - | - |
| 766 | [Toeplitz Matrix](https://leetcode.com/problems/toeplitz-matrix/) | Easy | Neighbor check | v2 **optimal** | Python3 | `O(n * m)` | `O(1)` | [code](766-toeplitz-matrix/766-toeplitz-matrix-OPTIMAL-v2.py) | - | - |
| 766 | [Toeplitz Matrix](https://leetcode.com/problems/toeplitz-matrix/) | Easy | Neighbor check | v3 | Python3 | `O(n * m)` | `O(1)` | [code](766-toeplitz-matrix/766-toeplitz-matrix-v3.py) | - | - |
| 797 | [All Paths From Source to Target](https://leetcode.com/problems/all-paths-from-source-to-target/) | Medium | DFS | - | C++ | `O(2^n * n)` | `O(n)` | [code](all-paths-from-source-to-target.cpp) | - | - |
| 867 | [Transpose Matrix](https://leetcode.com/problems/transpose-matrix/) | Easy | Transpose | v1 **optimal** | Python3 | `O(n * m)` | `O(1)` | [code](867-transpose-matrix/867-transpose-matrix-OPTIMAL-v1.py) | - | - |
| 867 | [Transpose Matrix](https://leetcode.com/problems/transpose-matrix/) | Easy | Transpose | v2 | Python3 | `O(n * m)` | `O(1)` | [code](867-transpose-matrix/867-transpose-matrix-v2.py) | - | - |
| 954 | [Array of Doubled Pairs](https://leetcode.com/problems/array-of-doubled-pairs/) | Medium | Sort and hash map | v1 | Python3 | `O(n log n)` | `O(n)` | [code](954-array-of-doubled-pairs/954-array-of-doubled-pairs-v1.py) | - | - |
| 954 | [Array of Doubled Pairs](https://leetcode.com/problems/array-of-doubled-pairs/) | Medium | Greedy hash map | v2 **optimal** | Python3 | `O(n log n)` | `O(n)` | [code](954-array-of-doubled-pairs/954-array-of-doubled-pairs-v2-INTERVIEW-OPTIMAL.py) | - | - |
| 954 | [Array of Doubled Pairs](https://leetcode.com/problems/array-of-doubled-pairs/) | Medium | Greedy hash map | v3 **optimal** | Python3 | `O(n log n)` | `O(n)` | [code](954-array-of-doubled-pairs/954-array-of-doubled-pairs-v3-OPTIMAL.py) | - | - |
| 1038 | [Binary Search Tree to Greater Sum Tree](https://leetcode.com/problems/binary-search-tree-to-greater-sum-tree/) | Medium | Reverse inorder | - | C++ | `O(n)` | `O(h)` | [code](binary-search-tree-to-greater-sum-tree.cpp) | - | - |
| 1603 | [Design Parking System](https://leetcode.com/problems/design-parking-system/) | Easy | Hash map | v1 | Python3 | `O(1)` | `O(1)` | [code](1603-design-parking-system/1603-design-parking-system-v1.py) | - | - |
| 1710 | [Maximum Units on a Truck](https://leetcode.com/problems/maximum-units-on-a-truck/) | Easy | Heap | v1 | Python3 | `O(n log n)` | `O(n)` | [code](1710-maximum-units-on-a-truck/1710-maximum-units-on-a-truck-v1_HEAP.py) | - | - |
| 1710 | [Maximum Units on a Truck](https://leetcode.com/problems/maximum-units-on-a-truck/) | Easy | Sort | v2 **optimal** | Python3 | `O(n log n)` | `O(1)` | [code](1710-maximum-units-on-a-truck/1710-maximum-units-on-a-truck-v2_OPTIMAL_SORT.py) | - | - |
| 1669 | [Merge In Between Linked Lists](https://leetcode.com/problems/merge-in-between-linked-lists/) | Medium | Splice | - | C++ | `O(n + m)` | `O(1)` | [code](merge-in-between-linked-lists.cpp) | - | - |
| 1721 | [Swapping Nodes in a Linked List](https://leetcode.com/problems/swapping-nodes-in-a-linked-list/) | Medium | Two pointers | - | C++ | `O(n)` | `O(1)` | [code](swapping-nodes-in-a-linked-list.cpp) | - | - |
| 1828 | [Queries on Number of Points Inside a Circle](https://leetcode.com/problems/queries-on-number-of-points-inside-a-circle/) | Medium | Brute force | - | C++ | `O(q * p)` | `O(1)` | [code](queries-on-number-of-points-inside-a-circle.cpp) | - | - |
| 1971 | [Find if Path Exists in Graph](https://leetcode.com/problems/find-if-path-exists-in-graph/) | Easy | BFS | v1 | Python3 | `O(n + m)` | `O(n + m)` | [code](1971-find-if-path-exists-in-graph/1971-find-if-path-exists-in-graph-v1_BFS.py) | [solution](https://leetcode.com/problems/find-if-path-exists-in-graph/solutions/6931634/solution-bfs-bread-first-search-approach-tufb/) | - |
| 1971 | [Find if Path Exists in Graph](https://leetcode.com/problems/find-if-path-exists-in-graph/) | Easy | DFS | v2 | Python3 | `O(n + m)` | `O(n + m)` | [code](1971-find-if-path-exists-in-graph/1971-find-if-path-exists-in-graph-v2_DFS.py) | - | - |
| 1971 | [Find if Path Exists in Graph](https://leetcode.com/problems/find-if-path-exists-in-graph/) | Easy | DFS | v2-2 | Python3 | `O(n + m)` | `O(n + m)` | [code](1971-find-if-path-exists-in-graph/1971-find-if-path-exists-in-graph-v2-2_DFS.py) | - | - |
| 1971 | [Find if Path Exists in Graph](https://leetcode.com/problems/find-if-path-exists-in-graph/) | Easy | Union-find | v3 **optimal** | Python3 | `O((n + m) α(n))` | `O(n)` | [code](1971-find-if-path-exists-in-graph/1971-find-if-path-exists-in-graph-v3_OPTIMAL_UNION_FIND.py) | [solution](https://leetcode.com/problems/find-if-path-exists-in-graph/solutions/8628495/solution-unionfind-disjoint-set-union-ap-zgvi/) | [post](https://www.instagram.com/p/DgUbYgOgRxZ/) |
| 2357 | [Make Array Zero by Subtracting Equal Amounts](https://leetcode.com/problems/make-array-zero-by-subtracting-equal-amounts/) | Easy | Hash set | v1 | Python3 | `O(n)` | `O(n)` | [code](2357-make-array-zero-by-subtracting-equal-amounts/2357-make-array-zero-by-subtracting-equal-amounts-v1.py) | - | - |
| 3481 | [Apply Substitutions](https://leetcode.com/problems/apply-substitutions/) | Medium | Kahn | v1 | Python3 | `O(n * S)`<br>`S = substituted length` | `O(n + S)` | [code](3481-apply-substitutions/3481-apply-substitutions-v1_KAHN.py) | - | - |
| 3481 | [Apply Substitutions](https://leetcode.com/problems/apply-substitutions/) | Medium | Kahn | v1-2 | Python3 | `O(n * S)`<br>`S = substituted length` | `O(n + S)` | [code](3481-apply-substitutions/3481-apply-substitutions-v1-2_KAHN.py) | - | - |
| 3481 | [Apply Substitutions](https://leetcode.com/problems/apply-substitutions/) | Medium | DFS | v2 **optimal** | Python3 | `O(S)`<br>`S = substituted length` | `O(n + S)` | [code](3481-apply-substitutions/3481-apply-substitutions-v2_OPTIMAL_DFS.py) | - | - |
---

## ⭐ Support

If you find these implementations useful, consider starring the repository and following the publications on LeetCode and Instagram.

---

## 📄 License

[GNU General Public License v3.0](../LICENSE)
