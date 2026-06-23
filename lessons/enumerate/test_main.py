from main import get_leaderboard_positions

run_cases = [
    (
        ["Arthur", "Lancelot", "Galahad"],
        ["1. Arthur", "2. Lancelot", "3. Galahad"],
    ),
    (
        ["Gandalf", "Gimli"],
        ["1. Gandalf", "2. Gimli"],
    ),
]

submit_cases = run_cases + [
    ([], []),
    (
        ["Frodo", "Sam", "Merry", "Pippin"],
        ["1. Frodo", "2. Sam", "3. Merry", "4. Pippin"],
    ),
    (
        ["SoloPlayer"],
        ["1. SoloPlayer"],
    ),
]


def test(input1, expected_output):
    print("-" * 40)
    print(f"Input:\n{input1}")
    print(f"Expected:\n{expected_output}")
    try:
        result = get_leaderboard_positions(input1)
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
