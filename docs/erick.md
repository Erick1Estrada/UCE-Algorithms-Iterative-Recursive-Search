# Input design • Erick Estrada

## Introduction and objectives

A loop and a recursive function can visit the same elements in the same order while incurring different costs. Our objective is to isolate that difference by fixing the input, key and stopping condition. We compare mean runtime, key comparisons and logical operations.

## Experimental design

We adopted the ten positive integers in the UCE assignment. The original order is preserved. The array has two central positions, so the team chose the right one at zero-based index 5. All keys are unique. The absent key is positive and larger than every stored value.

| Case | Key | Expected index | Comparisons | Advances | Operations |
|---|---:|---:|---:|---:|---:|
| First | 15 | 0 | 1 | 0 | 1 |
| Middle | 36 | 5 | 6 | 5 | 11 |
| Last | 19 | 9 | 10 | 9 | 19 |
| Absent | 99 | -1 | 10 | 10 | 20 |

These are predictions for both algorithms. An operation is one key equality test or a move to the next index after failure. The missing key requires one final advance to index 10. Bounds checks, bookkeeping and call overhead are excluded from the logical count. Their cost still contributes to elapsed time. Identical counts need not produce identical timings.

## Validation

Run python src/cases.py and python -m unittest tests.test_cases -v from the project root. The tests check positivity, positions, absence and independence. Actual timings belong in the integrated report.
