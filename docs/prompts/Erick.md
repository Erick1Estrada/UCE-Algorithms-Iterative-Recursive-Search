# Erick | cases

Use this entire file as a standalone prompt. Act as my Python tutor for UCE Algorithms. Explain in Spanish. Write all submitted material in English. Start immediately with one complete executable file named cases.py. No other files or teammates are needed for my demo. Use Python 3.12 or 3.13 standard library. Protect the demo with the main guard. Give me the exact code, walk through one example and then help me test it. Never fabricate execution logs.

## My contract

Implement `make_cases()`. Return a fresh pair (data, cases) using lists, where cases is [('First',15,0), ('Middle',36,5), ('Last',19,9), ('Absent',99,-1)]. Print the expected counts in your own demo. Test positivity, positions, absence and independent copies. If the supplied implementation exists, review and explain it before proposing changes. Write the introduction, objectives and scenario design. After integration assemble the report and verify all eight rows.

## Common specification

The problem is sequential search. Use the same unsorted positive list [15,28,7,45,12,36,81,23,54,19]. Keep the original order. Use literal inputs for standalone checks. No built-in search, membership shortcut, index method, sorting or dependencies on other students. The runner supplies the real data and search functions during integration.

Both searches return (first zero-based index or -1, operations, comparisons). Count one equality comparison per element, and one advance after every failed comparison including the last miss. Add these counts for operations. Exclude function calls, bounds checks and instrumentation from this logical model. No timing or printing inside the search.

| Key | Expected tuple |
|---|---|
| 15 | (0,1,1) |
| 36 | (5,11,6) |
| 19 | (9,19,10) |
| 99 | (-1,20,10) |

For search modules include unittest cases for all four rows, an empty list returning (-1,0,0), first match in [4,4] and unchanged input. For inputs or timing use the module-specific tests above. Write tests with imports from src.cases. Do not implement other modules. No optional large datasets required.

## My workflow

Use the team repository root. Clone the new repository if necessary. Run git fetch origin then git switch feature/cases-erick if published. If the branch does not exist locally or remotely, use git switch -c feature/cases-erick origin/develop. Check git status first and preserve existing work.

My paths are src/cases.py, tests/test_cases.py, docs/erick.md and evidence/erick/. Create the evidence folder if needed. Run:

```powershell
python src/cases.py
python -m unittest tests.test_cases -v
```

Record actual output, Python version and an edge case. Write my report section with a method, worked example, limitations and verified APA 7 references where used. Explain my answers to three oral defense questions. Official time comparisons must wait for the same-machine run. Never substitute dummy outputs.

After reviewing the diff, I run these myself:

```powershell
git add src/cases.py tests/test_cases.py docs/erick.md evidence/erick/
git diff --cached --stat
git commit -m "feat: implement and test cases module"
git push -u origin feature/cases-erick
```

Open a PR into develop. Keep the other files unchanged. Submit the English group ZIP before January 9, 2027 at 00:00 Ecuador time.
