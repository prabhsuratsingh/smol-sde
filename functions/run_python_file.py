import os
import subprocess

def run_python_file(work_dir, file_path, args=[]):
    abs_working_dir = os.path.abspath(work_dir)
    abs_file_path = os.path.abspath(os.path.join(work_dir, file_path))

    if not abs_file_path.startswith(abs_working_dir):
        return f'Error: "{file_path}" is not in the working directory'
    
    if not os.path.isfile(abs_file_path):
        return f'Error: "{file_path}" is not a file'
    
    if not file_path.endswith(".py"):
        return f'Error: "{file_path}" is not a python file'
    
    try:
        final_args = ["python", file_path]
        final_args.extend(args)
        output = subprocess.run(
            final_args,
            cwd=abs_working_dir,
            timeout=30,
            capture_output=True
        )

        final_output = f"""
STDOUT: {output.stdout}
STDERR: {output.stderr}
"""

        if output.stderr == "" and output.stdout == "":
            final_output = "No output produced\n"
        if output.returncode != 0:
            final_output += f"Process excited with code {output.returncode}"

        return final_output

    except Exception as e:
        return f"Error executing Python file : {e}"