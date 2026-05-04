from functions.run_python_file import run_python_file


def test_python_file(working_directory, file_path, args=None):
    result = run_python_file(working_directory, file_path, args)
    print(result)


if __name__ == "__main__":
    test_python_file("calculator", "main.py")
    test_python_file("calculator", "main.py", ["3 + 5"])
    test_python_file("calculator", "tests.py")
    test_python_file("calculator", "../main.py")
    test_python_file("calculator", "nonexistent.py")
    test_python_file("calculator", "lorem.txt")
