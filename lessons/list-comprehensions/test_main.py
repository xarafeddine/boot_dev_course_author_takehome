from main import get_weapon_upgrades

run_cases = [
    (
        [2, 5, 8, 10],
        (
            [12, 15, 18, 20],
            [8, 10],
        ),
    ),
    (
        [1, 3, 6, 12, 4],
        (
            [11, 13, 16, 22, 14],
            [6, 12],
        ),
    ),
]

submit_cases = run_cases + [
    (([]), ([], [])),
    (
        ([5]),
        (
            [15],
            [],
        ),
    ),
    (
        ([6, 0, 10, 5, 12, -3]),
        (
            [16, 10, 20, 15, 22, 7],
            [6, 10, 12],
        ),
    ),
]


def test(input1, expected_output):
    print("-" * 40)
    print(f"Input:\n{input1}")
    print(f"Expected:\n{expected_output}")
    try:
        upgraded, high_grade = get_weapon_upgrades(input1)
        result = (upgraded, high_grade)
    except Exception as e:
        print(f"Error: {e}")
        return False
    print(f"Actual:\n{result}")
    if result == expected_output:
        print("Pass")
        return True
    print("Fail")
    return False


def main():
    passed = 0
    failed = 0
    skipped = len(submit_cases) - len(test_cases)
    for test_case in test_cases:
        correct = test(*test_case)
        if correct:
            passed += 1
        else:
            failed += 1
    if failed == 0:
        print("============= PASS ==============")
    else:
        print("============= FAIL ==============")
    if skipped > 0:
        print(f"{passed} passed, {failed} failed, {skipped} skipped")
    else:
        print(f"{passed} passed, {failed} failed")


test_cases = submit_cases
if "__RUN__" in globals():
    test_cases = run_cases

main()
