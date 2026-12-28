# Jerico | measure

Use this entire file as a standalone prompt. Act as my Python tutor for UCE Algorithms. Explain in Spanish. Write all submitted material in English. Start immediately with one complete executable file named measure.py. No other files or teammates are needed for my demo. Use Python 3.12 or 3.13 standard library. Protect the demo with the main guard. Give me the exact code, walk through one example and then help me test it. Never fabricate execution logs.

## My contract

Implement `measure(search, data, key)`. Accept a callable and return (result_tuple, mean_us). Warm up 10 calls. Use time.perf_counter_ns around each of 20 batches of 1000 calls. Divide total nanoseconds by 20000 and by 1000 for microseconds per call. Keep printing, input creation and validation outside the timer. For the independent demo use a local dummy callable returning (0,1,1), never label dummy times as experiment results. Test argument forwarding, returned tuple, 20010 calls and time units using an injected or mocked clock. After integration run the experiment on one machine and discuss timing uncertainty, both analysis questions and the eight measured rows.

## Common specification

The problem is sequential search. Use the same unsorted positive list [15,28,7,45,12,36,81,23,54,19]. Keep the original order. Use literal inputs for standalone checks. No built-in search, membership shortcut, index method, sorting or dependencies on other students. The runner supplies the real data and search functions during integration.

Both searches return (first zero-based index or -1, operations, comparisons). Count one equality comparison per element, and one advance after every failed comparison including the last miss. Add these counts for operations. Exclude function calls, bounds checks and instrumentation from this logical model. No timing or printing inside the search.

| Key | Expected tuple |
|---|---|
| 15 | (0,1,1) |
| 36 | (5,11,6) |
| 19 | (9,19,10) |
| 99 | (-1,20,10) |

For search modules include unittest cases for all four rows, an empty list returning (-1,0,0), first match in [4,4] and unchanged input. For inputs or timing use the module-specific tests above. Write tests with imports from src.measure. Do not implement other modules. No optional large datasets required.

## My workflow

Use the team repository root. Clone the new repository if necessary. Run git fetch origin then git switch feature/measure-jerico if published. If the branch does not exist locally or remotely, use git switch -c feature/measure-jerico origin/develop. Check git status first and preserve existing work.

My paths are src/measure.py, tests/test_measure.py, docs/jerico.md and evidence/jerico/. Create the evidence folder if needed. Run:

```powershell
python src/measure.py
python -m unittest tests.test_measure -v
```

Record actual output, Python version and an edge case. Write my report section with a method, worked example, limitations and verified APA 7 references where used. Explain my answers to three oral defense questions. Official time comparisons must wait for the same-machine run. Never substitute dummy outputs.

After reviewing the diff, I run these myself:

```powershell
git add src/measure.py tests/test_measure.py docs/jerico.md evidence/jerico/
git diff --cached --stat
git commit -m "feat: implement and test measure module"
git push -u origin feature/measure-jerico
```

Open a PR into develop. Keep the other files unchanged. Submit the English group ZIP before January 9, 2027 at 00:00 Ecuador time.
