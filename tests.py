from functions.get_files_info import get_files_info
from functions.get_file_content import get_file_content
from functions.write_file import write_file
from functions.run_python_file import run_python_file

def main():
    work_dir = "calculator"

    # root_contents = get_files_info(work_dir)
    # print(root_contents)

    # pkg_contents = get_files_info(work_dir, "pkg")
    # print(pkg_contents)

    # pkg_contents = get_files_info(work_dir, "/bin")
    # print(pkg_contents)

    # pkg_contents = get_files_info(work_dir, "../")
    # print(pkg_contents)

    # file_content = get_file_content(work_dir, "pkg/x.py")
    # print(file_content)

    # print(write_file(work_dir, "pkg/morelorem.txt", "new text"))
    # print(write_file(work_dir, "/tmp/tmplorem.txt", "new text"))

    print(run_python_file(work_dir, "main.py", ["5 * 5"]))
    # print(run_python_file(work_dir, "tests.py"))
    # print(run_python_file(work_dir, "../main.py"))
    # print(run_python_file(work_dir, "main.ts"))


main()