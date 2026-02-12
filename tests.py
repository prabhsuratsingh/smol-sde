from functions.get_files_info import get_files_info
from functions.get_file_content import get_file_content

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

    file_content = get_file_content(work_dir, "pkg/x.py")
    print(file_content)

main()