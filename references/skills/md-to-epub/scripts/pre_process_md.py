import sys
import re
import os

def process_content(content):
    lines = content.splitlines()
    processed_lines = []
    
    for i, line in enumerate(lines):
        # Match lines starting with '*' (bullet point) or '1.' (numeric list)
        # but NOT horizontal rules (e.g., ***)
        if re.match(r'^(\*|\d+\.)\s+', line):
            # If the previous line is not empty and not the start of the file
            if i > 0 and processed_lines[-1].strip() != "":
                processed_lines.append("")
        processed_lines.append(line)
    
    return "\n".join(processed_lines)

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python3 pre_process_md.py <file1.md> [file2.md ...]")
        sys.exit(1)
        
    for file_path in sys.argv[1:]:
        if not os.path.exists(file_path):
            continue
            
        with open(file_path, 'r', encoding='utf-8') as f:
            content = f.read()
            
        processed = process_content(content)
        
        with open(file_path, 'w', encoding='utf-8') as f:
            f.write(processed)
