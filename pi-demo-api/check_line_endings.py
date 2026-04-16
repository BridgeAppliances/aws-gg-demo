import os

def check_line_endings(file_path):
    with open(file_path, 'rb') as f:
        content = f.read()
    if b'\r\n' in content:
        return 'CRLF'
    elif b'\n' in content:
        return 'LF'
    return 'Unknown'

def convert_to_lf(file_path):
    with open(file_path, 'rb') as f:
        content = f.read()
    content = content.replace(b'\r\n', b'\n')
    with open(file_path, 'wb') as f:
        f.write(content)

# Define the source directory
source_dir = os.getcwd()  # Current working directory

# Process .sh files
for file_name in os.listdir(source_dir):
    if file_name.endswith('.sh'):
        file_path = os.path.join(source_dir, file_name)
        line_ending = check_line_endings(file_path)
        # print(f"{file_name}: {line_ending}")

        # Convert to LF if CRLF
        if line_ending == 'CRLF':
            convert_to_lf(file_path)
            print(f"Converted {file_name} to LF line endings")
