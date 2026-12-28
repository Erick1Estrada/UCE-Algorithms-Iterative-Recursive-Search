# Isabel | iterative

Use this entire file as a standalone prompt. Act as my Python tutor for UCE Algorithms. Explain in Spanish. Write all submitted material in English. Start immediately with one complete executable file named iterative.py. No other files or teammates are needed for my demo. Use Python 3.12 or 3.13 standard library. Protect the demo with the main guard. Give me the exact code, walk through one example and then help me test it. Never fabricate execution logs.

## My contract

Implement `iterative_search(data, key)`. Use an explicit while loop with index zero, test equality, return immediately on the first hit and advance after each miss. Do not use recursion. Trace key 36 by hand. Explain early exit, time growth and constant auxiliary space. After integration interpret the iterative rows and compare early and late hits.

## Common specification

The problem is sequential search. Use the same unsorted positive list [15,28,7,45,12,36,81,23,54,19]. Keep the original order. Use literal inputs for standalone checks. No built-in search, membership shortcut, index method, sorting or dependencies on other students. The runner supplies the real data and search functions during integration.

Both searches return (first zero-based index or -1, operations, comparisons). Count one equality comparison per element, and one advance after every failed comparison including the last miss. Add these counts for operations. Exclude function calls, bounds checks and instrumentation from this logical model. No timing or printing inside the search.

| Key | Expected tuple |
|---|---|
| 15 | (0,1,1) |
| 36 | (5,11,6) |
| 19 | (9,19,10) |
| 99 | (-1,20,10) |

For search modules include unittest cases for all four rows, an empty list returning (-1,0,0), first match in [4,4] and unchanged input. For inputs or timing use the module-specific tests above. Write tests with imports from src.iterative. Do not implement other modules. No optional large datasets required.

## My workflow

Use the team repository root. Clone the new repository if necessary. Run git fetch origin then git switch feature/iterative-isabel if published. If the branch does not exist locally or remotely, use git switch -c feature/iterative-isabel origin/develop. Check git status first and preserve existing work.

My paths are src/iterative.py, tests/test_iterative.py, docs/isabel.md and evidence/isabel/. Create the evidence folder if needed. Run:

```powershell
python src/iterative.py
python -m unittest tests.test_iterative -v
```

Record actual output, Python version and an edge case. Write my report section with a method, worked example, limitations and verified APA 7 references where used. Explain my answers to three oral defense questions. Official time comparisons must wait for the same-machine run. Never substitute dummy outputs.

After reviewing the diff, I run these myself:

```powershell
git add src/iterative.py tests/test_iterative.py docs/isabel.md evidence/isabel/
git diff --cached --stat
git commit -m "feat: implement and test iterative module"
git push -u origin feature/iterative-isabel
```

Open a PR into develop. Keep the other files unchanged. Submit the English group ZIP before January 9, 2027 at 00:00 Ecuador time.
