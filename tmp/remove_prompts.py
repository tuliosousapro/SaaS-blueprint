import os
import re

root_dir = r"c:\Users\Túlio\Documents\GitHub\SaaS-blueprint\BRAINIAC"

def process_file(file_path):
    with open(file_path, 'r', encoding='utf-8') as f:
        content = f.read()

    # Pattern to match the "Vibe Coding Prompts" section
    # Matches: optional emoji + "Vibe Coding Prompts" 
    # until the next ## header or end of file
    
    pattern = re.compile(r'##\s*(?:[\U00010000-\U0010ffff]\s*)?Vibe Coding Prompts.*?(?=\n##|\Z)', re.DOTALL | re.IGNORECASE)
    
    new_content = pattern.sub('', content)
    
    # Clean up potentially leftover double newlines
    new_content = re.sub(r'\n{3,}', '\n\n', new_content)
    
    if new_content != content:
        with open(file_path, 'w', encoding='utf-8') as f:
            f.write(new_content)
        print(f"Updated: {file_path}")
    else:
        print(f"No match in: {file_path}")

for root, dirs, files in os.walk(root_dir):
    for file in files:
        if file == "PLAYBOOK.md":
            process_file(os.path.join(root, file))

# Also check PLAYBOOK_TEMPLATE.md
process_file(os.path.join(root_dir, "PLAYBOOK_TEMPLATE.md"))
