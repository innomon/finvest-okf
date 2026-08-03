#!/usr/bin/env python3
import os
import sys
import json
import shutil
import re
from datetime import datetime

# Color output helpers
GREEN = "\033[92m"
RED = "\033[91m"
YELLOW = "\033[93m"
CYAN = "\033[96m"
BOLD = "\033[1m"
RESET = "\033[0m"

def print_success(msg):
    print(f"{GREEN}✔ {msg}{RESET}")

def print_error(msg):
    print(f"{RED}✘ {msg}{RESET}")

def print_warning(msg):
    print(f"{YELLOW}⚠ {msg}{RESET}")

def print_info(msg):
    print(f"{CYAN}i {msg}{RESET}")

def parse_frontmatter(content):
    lines = content.split('\n')
    if not lines or lines[0].strip() != '---':
        return {}, content
    
    yaml_lines = []
    body_lines = []
    in_frontmatter = False
    
    for i, line in enumerate(lines):
        if i == 0:
            in_frontmatter = True
            continue
        if in_frontmatter:
            if line.strip() == '---':
                in_frontmatter = False
                body_lines = lines[i+1:]
                break
            yaml_lines.append(line)
        else:
            body_lines = lines[i:]
            break
            
    if in_frontmatter:
        return {}, content
        
    data = {}
    for line in yaml_lines:
        if not line.strip() or line.strip().startswith('#'):
            continue
        if ':' in line:
            key, val = line.split(':', 1)
            key = key.strip()
            val = val.strip().strip('"').strip("'")
            if val.startswith('[') and val.endswith(']'):
                val = [item.strip().strip('"').strip("'") for item in val[1:-1].split(',') if item.strip()]
            data[key] = val
            
    return data, '\n'.join(body_lines)

def update_index_file(root_dir, dest_file_path, title, description):
    if os.path.basename(dest_file_path) == 'index.md':
        dest_dir = os.path.dirname(os.path.dirname(dest_file_path))
    else:
        dest_dir = os.path.dirname(dest_file_path)
    
    if os.path.abspath(dest_dir) == os.path.abspath(root_dir) or not dest_dir.startswith(root_dir):
        return True
        
    index_path = os.path.join(dest_dir, 'index.md')
    is_new_index = not os.path.exists(index_path)
    rel_dest = '/' + os.path.relpath(dest_file_path, root_dir).replace('\\', '/')
    
    if is_new_index:
        dir_name = os.path.basename(dest_dir).replace('-', ' ').replace('_', ' ').title()
        index_content = f"# {dir_name}\n\nConcepts and materials related to {dir_name}.\n\n## Concepts\n\n* [{title}]({rel_dest}) - {description}\n"
        with open(index_path, 'w', encoding='utf-8') as f:
            f.write(index_content)
        print_success(f"Created new index: {os.path.relpath(index_path, root_dir)}")
        
        parent_dir = os.path.dirname(dest_dir)
        parent_title = dir_name
        parent_desc = f"Collection of financial concepts under {dir_name}."
        update_index_file(root_dir, index_path, parent_title, parent_desc)
    else:
        with open(index_path, 'r', encoding='utf-8') as f:
            content = f.read()
            
        if rel_dest in content:
            print_info(f"Link {rel_dest} is already indexed in {os.path.basename(index_path)}.")
            return True
            
        new_item = f"* [{title}]({rel_dest}) - {description}"
        lines = content.split('\n')
        inserted = False
        
        for i in range(len(lines) - 1, -1, -1):
            if lines[i].strip().startswith('*') or lines[i].strip().startswith('-'):
                lines.insert(i + 1, new_item)
                inserted = True
                break
                
        if not inserted:
            lines.append("")
            lines.append(new_item)
            
        with open(index_path, 'w', encoding='utf-8') as f:
            f.write('\n'.join(lines))
            
        print_success(f"Indexed in {os.path.relpath(index_path, root_dir)}")
        
    return True

def update_log_file(root_dir, entries):
    log_path = os.path.join(root_dir, 'log.md')
    if not os.path.exists(log_path):
        print_warning("log.md not found. Skipping log update.")
        return
        
    today = datetime.now().strftime('%Y-%m-%d')
    with open(log_path, 'r', encoding='utf-8') as f:
        content = f.read()
        
    log_lines = []
    for entry in entries:
        action_type = entry.get('log_type', 'Creation')
        title = entry.get('title')
        dest_path = entry.get('destination')
        rel_dest = '/' + os.path.relpath(dest_path, root_dir).replace('\\', '/')
        log_lines.append(f"* **{action_type}**: Ingested [{title}]({rel_dest}) into knowledgebase.")
        
    log_block = '\n'.join(log_lines)
    date_header = f"## {today}"
    
    if date_header in content:
        parts = content.split(date_header, 1)
        new_content = parts[0] + date_header + "\n" + log_block + "\n" + parts[1]
    else:
        parts = content.split('# Knowledgebase Update Log\n', 1)
        if len(parts) > 1:
            new_content = "# Knowledgebase Update Log\n\n" + date_header + "\n" + log_block + "\n\n" + parts[1]
        else:
            new_content = content + f"\n\n{date_header}\n{log_block}"
            
    with open(log_path, 'w', encoding='utf-8') as f:
        f.write(new_content)
    print_success("Updated log.md with ingestion record")

def main():
    if len(sys.argv) < 2:
        print_error("Usage: ingest.py <manifest_path.json>")
        sys.exit(1)
        
    manifest_path = sys.argv[1]
    if not os.path.exists(manifest_path):
        print_error(f"Manifest not found: {manifest_path}")
        sys.exit(1)
        
    root_dir = os.path.abspath(os.path.dirname(os.path.dirname(__file__)))
    
    with open(manifest_path, 'r', encoding='utf-8') as f:
        manifest = json.load(f)
        
    log_entries = []
    
    for item in manifest:
        action = item.get("action", "move_and_format")
        src_path = os.path.join(root_dir, item["source"])
        dest_path = os.path.join(root_dir, item["destination"])
        
        if not os.path.exists(src_path):
            print_error(f"Source file not found: {src_path}")
            continue
            
        os.makedirs(os.path.dirname(dest_path), exist_ok=True)
        
        if action == "move_asset":
            shutil.move(src_path, dest_path)
            print_success(f"Moved asset {item['source']} -> {item['destination']}")
            continue
            
        with open(src_path, 'r', encoding='utf-8') as f:
            content = f.read()
            
        existing_fm, body = parse_frontmatter(content)
        new_fm = item.get("frontmatter", {})
        merged_fm = {**existing_fm, **new_fm}
        
        if "generated" not in merged_fm:
            merged_fm["generated"] = {"by": "human:finvest-ingest", "at": datetime.now().astimezone().isoformat()}
        if "status" not in merged_fm:
            merged_fm["status"] = "stable"
            
        fm_lines = ["---"]
        for k, v in merged_fm.items():
            if isinstance(v, list):
                if v and isinstance(v[0], dict):
                    fm_lines.append(f"{k}:")
                    for subitem in v:
                        first_key = True
                        for dk, dv in subitem.items():
                            if first_key:
                                fm_lines.append(f"  - {dk}: {dv}")
                                first_key = False
                            else:
                                fm_lines.append(f"    {dk}: {dv}")
                else:
                    fm_lines.append(f"{k}: [{', '.join(str(x) for x in v)}]")
            elif isinstance(v, dict):
                dict_str = ", ".join([f"{dk}: {dv}" for dk, dv in v.items()])
                fm_lines.append(f"{k}: {{ {dict_str} }}")
            else:
                fm_lines.append(f"{k}: {v}")
        fm_lines.append("---")
        
        final_content = "\n".join(fm_lines) + "\n\n" + body.lstrip()
        with open(dest_path, 'w', encoding='utf-8') as f:
            f.write(final_content)
            
        if os.path.exists(src_path) and os.path.abspath(src_path) != os.path.abspath(dest_path):
            os.remove(src_path)
            
        title = merged_fm.get("title", os.path.basename(dest_path).replace('.md', '').title())
        desc = merged_fm.get("description", "Ingested concept document.")
        
        update_index_file(root_dir, dest_path, title, desc)
        log_entries.append({
            "title": title,
            "destination": dest_path,
            "description": desc,
            "log_type": "Creation"
        })
        
    if log_entries:
        update_log_file(root_dir, log_entries)
        
    print_success("Ingestion complete.")

if __name__ == "__main__":
    main()
