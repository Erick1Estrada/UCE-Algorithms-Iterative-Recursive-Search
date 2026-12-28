"""Inputs and independent expectations for the UCE search experiment."""


def make_cases():
    """Return fresh inputs. Middle is the right central position, index 5."""
    data = [15, 28, 7, 45, 12, 36, 81, 23, 54, 19]
    cases = [('First', 15, 0), ('Middle', 36, 5),
             ('Last', 19, 9), ('Absent', 99, -1)]
    return data, cases


if __name__ == '__main__':
    data, cases = make_cases()
    print('Input:', data)
    print('Case,Key,ExpectedIndex,ExpectedOperations,ExpectedComparisons')
    for label, key, index in cases:
        checks = len(data) if index == -1 else index + 1
        advances = len(data) if index == -1 else index
        print(f'{label},{key},{index},{checks + advances},{checks}')
