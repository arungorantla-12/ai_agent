from functions.get_files_info import get_files_info


def run_test(working_dir, directory, label):
    print(f"Result for {label}:")
    result = get_files_info(working_dir, directory)

    if result.startswith("Error:"):
        print(f"    {result}")
    else:
        for line in result.split("\n"):
            print(f"  {line}")
    print()


if __name__ == "__main__":
    run_test("calculator", ".", "current directory")
    run_test("calculator", "pkg", "'pkg' directory")
    run_test("calculator", "/bin", "'/bin' directory")
    run_test("calculator", "../", "'../' directory")
