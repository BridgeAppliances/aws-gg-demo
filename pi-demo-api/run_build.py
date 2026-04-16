import subprocess
import os
import shutil
# import platform 
import check_line_endings

# Check all .sh files have LF line endings not CRLF
check_line_endings


# Define the source and destination directories
source_dir = os.getcwd()  # Current working directory
build_dir = os.path.join(source_dir, 'build')

# Clear the build directory to make sure its not got old files we deleted
if os.path.exists(build_dir):
    shutil.rmtree(build_dir)
os.makedirs(build_dir, exist_ok=True)


current_script = os.path.basename(__file__)
for file_name in os.listdir(source_dir):
    is_included = (
        file_name.endswith('.py')
        or file_name == 'requirements.txt'
    )
    is_excluded = (
        file_name == current_script
        or file_name == 'check_line_endings.py'
    )
    if is_included and not is_excluded:
        shutil.copy2(os.path.join(source_dir, file_name), os.path.join(build_dir, file_name))

# Copy the wheelhouse folder if it exists
wheelhouse_src = os.path.join(source_dir, 'wheelhouse')
wheelhouse_dst = os.path.join(build_dir, 'wheelhouse')
if os.path.exists(wheelhouse_src) and os.path.isdir(wheelhouse_src):
    shutil.copytree(wheelhouse_src, wheelhouse_dst, dirs_exist_ok=True)

# Print confirmation messages
print(f"Copied files to {build_dir}")
shutil.make_archive(build_dir, 'zip', './build')