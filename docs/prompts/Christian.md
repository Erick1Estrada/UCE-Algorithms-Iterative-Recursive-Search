# Christian | recursive

Use this entire file as a standalone prompt. Act as my Python tutor for UCE Algorithms. Explain in Spanish. Write all submitted material in English. Start immediately with one complete executable file named recursive.py. No other files or teammates are needed for my demo. Use Python 3.12 or 3.13 standard library. Protect the demo with the main guard. Give me the exact code, walk through one example and then help me test it. Never fabricate execution logs.

## My contract

Implement `recursive_search(data, key)`. Use a recursive helper carrying the index and counters. Test exhaustion before indexing. Return on equality, otherwise call the helper at index + 1. No loops or slicing inside the search. Explain both base cases, termination, stack growth and the cost of Python function calls. Trace a miss. After integration interpret the recursive rows and discuss scaling limits.

## Common specification

The problem is sequential search. Use the same unsorted positive list [15,28,7,45,12,36,81,23,54,19]. Keep the original order. Use literal inputs for standalone checks. No built-in search, membership shortcut, index method, sorting or dependencies on other students. The runner supplies the real data and search functions during integration.

Both searches return (first zero-based index or -1, operations, comparisons). Count one equality comparison per element, and one advance after every failed comparison including the last miss. Add these counts for operations. Exclude function calls, bounds checks and instrumentation from this logical model. No timing or printing inside the search.

| Key | Expected tuple |
|---|---|
| 15 | (0,1,1) |
| 36 | (5,11,6) |
| 19 | (9,19,10) |
| 99 | (-1,20,10) |

For search modules include unittest cases for all four rows, an empty list returning (-1,0,0), first match in [4,4] and unchanged input. For inputs or timing use the module-specific tests above. Write tests with imports from src.recursive. Do not implement other modules. No optional large datasets required.

## My workflow

Use the team repository root. Clone the new repository if necessary. Run git fetch origin then git switch feature/recursive-christian if published. If the branch does not exist locally or remotely, use git switch -c feature/recursive-christian origin/develop. Check git status first and preserve existing work.

My paths are src/recursive.py, tests/test_recursive.py, docs/christian.md and evidence/christian/. Create the evidence folder if needed. Run:

```powershell
python src/recursive.py
python -m unittest tests.test_recursive -v
```

Record actual output, Python version and an edge case. Write my report section with a method, worked example, limitations and verified APA 7 references where used. Explain my answers to three oral defense questions. Official time comparisons must wait for the same-machine run. Never substitute dummy outputs.

After reviewing the diff, I run these myself:

```powershell
git add src/recursive.py tests/test_recursive.py docs/christian.md evidence/christian/
git diff --cached --stat
git commit -m "feat: implement and test recursive module"
git push -u origin feature/recursive-christian
```

Open a PR into develop. Keep the other files unchanged. Submit the English group ZIP before January 9, 2027 at 00:00 Ecuador time.
