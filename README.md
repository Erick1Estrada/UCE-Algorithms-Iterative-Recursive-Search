# UCE | Iterative and recursive sequential search

Python 3.12 or 3.13, standard library. Open the root containing main.py in VS Code.
Each member uses one prompt in docs/prompts. The base deliberately contains four unfinished functions. Individual work can start immediately. No Issues required.

| Member | Branch | Individual check |
|---|---|---|
| Erick Estrada | feature/cases-erick | python -m unittest tests.test_cases -v |
| Isabel Cisneros | feature/iterative-isabel | python -m unittest tests.test_iterative -v |
| Christian Castillo | feature/recursive-christian | python -m unittest tests.test_recursive -v |
| Jerico Andrade | feature/measure-jerico | python -m unittest tests.test_measure -v |

## Integration

Create develop from main and branch each feature from develop. Each author opens a PR to develop. Review the next person in table order, wrapping back to Erick. Use actual commits and test logs. Every member should be able to trace both algorithms.

Once integrated, run python -m unittest discover -v and python main.py on one machine. Jerico archives results/comparison.csv and the terminal log. All members interpret the same run. Erick combines the four sections into an English PDF. Review develop before merging to main. Submit the reviewed source, evidence, table and report in one ZIP before January 9, 2027 at 00:00 Ecuador time.

## Counting contract

Return (index, operations, comparisons). Count one key equality test per visited element and one advance per failed comparison, including the final advance on a miss. Operations = comparisons + advances. Exclude bounds, calls and instrumentation from logical counts. All implementations must preserve input. Use only the required N=10 for the official baseline.
