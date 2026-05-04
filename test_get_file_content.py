from functions.get_file_content import get_file_content


def test_lorem():
    print("Testing large file (lorem.txt)...")
    result = get_file_content("calculator", "lorem.txt")

    print("Length:", len(result))
    print("Truncated message present:", "truncated" in result)
    print()


def test_small_cases():
    tests = [
        ("calculator", "main.py"),
        ("calculator", "pkg/calculator.py"),
        ("calculator", "/bin/cat"),
        ("calculator", "pkg/does_not_exist.py"),
    ]

    for wd, path in tests:
        print(f'Result for "{path}":')
        result = get_file_content(wd, path)

        if result.startswith("Error:"):
            print(f"  {result}")
        else:
            print(result)
        print()


if __name__ == "__main__":
    test_lorem()
    test_small_cases()
