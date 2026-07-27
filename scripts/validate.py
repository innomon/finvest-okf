#!/usr/bin/env python3
import os
import re
import sys

# Color output helpers
GREEN = "\033[92m"
RED = "\033[91m"
YELLOW = "\033[93m"
CYAN = "\033[96m"
BOLD = "\033[1m"
RESET = "\033[0m"

def print_success(message):
    print(f"{GREEN}✔ {message}{RESET}")

def print_error(message):
    print(f"{RED}✘ {message}{RESET}")

def print_warning(message):
    print(f"{YELLOW}⚠ {message}{RESET}")

def print_info(message):
    print(f"{CYAN}i {message}{RESET}")

def parse_frontmatter(content):
    """
    Parses YAML frontmatter block at the start of a markdown file.
    Returns (frontmatter_dict, body_content) or (None, content).
    """
    lines = content.split('\n')
    if not lines or lines[0].strip() != '---':
        return None, content
    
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
        # Closed delimiter was not found
        return None, content
        
    data = {}
    for line in yaml_lines:
        if not line.strip() or line.strip().startswith('#'):
            continue
        if ':' in line:
            key, val = line.split(':', 1)
            key = key.strip()
            val = val.strip()
            # Handle inline list e.g., [tag1, tag2]
            if val.startswith('[') and val.endswith(']'):
                val = [item.strip().strip('"').strip("'") for item in val[1:-1].split(',') if item.strip()]
            else:
                val = val.strip('"').strip("'")
            data[key] = val
            
    return data, '\n'.join(body_lines)

def check_link(link_target, current_file, root_dir):
    """
    Checks if a markdown link target exists locally.
    Returns True if valid, False if broken, or None if external.
    """
    # Ignore web URLs, mailto, anchors within page
    if link_target.startswith(('http://', 'https://', 'mailto:', '#')):
        return None
    
    # Strip any anchors or query params
    clean_target = link_target.split('#')[0].split('?')[0]
    if not clean_target:
        return True # Just an anchor to current page, assume valid
        
    if clean_target.startswith('/'):
        # Root-relative path
        target_abs = os.path.join(root_dir, clean_target.lstrip('/'))
    else:
        # Relative path
        target_abs = os.path.normpath(os.path.join(os.path.dirname(current_file), clean_target))
        
    # Directories with trailing slash (e.g. subdir/) can refer to subdir/index.md
    if os.path.isdir(target_abs):
        if os.path.exists(os.path.join(target_abs, 'index.md')):
            return True
            
    return os.path.exists(target_abs)

def main():
    root_dir = os.path.abspath(os.path.dirname(os.path.dirname(__file__)))
    print_info(f"Validating OKF bundle at: {root_dir}")
    
    errors = 0
    warnings = 0
    total_files = 0
    
    # For link validation
    links_to_check = [] # tuple of (source_file, target_path, line_number)
    
    # Exclude directories and specific repo files
    exclude_dirs = {'.git', 'scripts', '.system_generated', 'scratch', '.agents'}
    exclude_files = {'SPEC.md', 'README.md'}
    
    for dirpath, dirnames, filenames in os.walk(root_dir):
        # Exclude specific directories in-place
        dirnames[:] = [d for d in dirnames if d not in exclude_dirs]
        
        for filename in filenames:
            if not filename.endswith('.md') or filename in exclude_files:
                continue
                
            total_files += 1
            file_path = os.path.join(dirpath, filename)
            rel_path = os.path.relpath(file_path, root_dir)
            
            with open(file_path, 'r', encoding='utf-8') as f:
                content = f.read()
                
            frontmatter, body = parse_frontmatter(content)
            
            # 1. Reserved filename index.md check
            if filename == 'index.md':
                is_root = (dirpath == root_dir)
                if frontmatter is not None:
                    if not is_root:
                        print_error(f"{rel_path}: Subdirectory index.md must not contain frontmatter.")
                        errors += 1
                    else:
                        # Root index.md frontmatter check
                        for key in frontmatter:
                            if key != 'okf_version':
                                print_error(f"{rel_path}: Root index.md frontmatter can only contain 'okf_version'. Found key: '{key}'")
                                errors += 1
                
            # 2. Reserved filename log.md check
            elif filename == 'log.md':
                if frontmatter is not None:
                    print_error(f"{rel_path}: Log file must not contain frontmatter.")
                    errors += 1
                
                # Check log headings format (## YYYY-MM-DD)
                log_lines = content.split('\n')
                for line_idx, line in enumerate(log_lines, 1):
                    if line.startswith('## '):
                        heading = line[3:].strip()
                        if not re.match(r'^\d{4}-\d{2}-\d{2}$', heading):
                            print_warning(f"{rel_path}:{line_idx}: Date heading '{heading}' does not follow YYYY-MM-DD format.")
                            warnings += 1
                            
            # 3. Concept file checks (non-reserved)
            else:
                if frontmatter is None:
                    print_error(f"{rel_path}: Missing YAML frontmatter block.")
                    errors += 1
                else:
                    if 'type' not in frontmatter or not frontmatter['type']:
                        print_error(f"{rel_path}: Missing or empty 'type' field in frontmatter.")
                        errors += 1
                        
            # Collect links from body for verification, ignoring code blocks
            link_pattern = re.compile(r'\[([^\]]*)\]\(([^)]+)\)')
            lines = content.split('\n')
            in_code_block = False
            for line_idx, line in enumerate(lines, 1):
                stripped = line.strip()
                if stripped.startswith('```'):
                    in_code_block = not in_code_block
                    continue
                if in_code_block:
                    continue
                # Strip inline code backticks to avoid parsing links in inline code
                line_no_inline = re.sub(r'`[^`]*`', '', line)
                for match in link_pattern.finditer(line_no_inline):
                    link_target = match.group(2)
                    links_to_check.append((file_path, link_target, line_idx))
                    
    # Validate links
    for source_file, target, line in links_to_check:
        status = check_link(target, source_file, root_dir)
        rel_source = os.path.relpath(source_file, root_dir)
        if status is False:
            print_warning(f"{rel_source}:{line}: Broken internal link: '{target}'")
            warnings += 1
            
    # Summary
    print("\n" + "=" * 40)
    print(f"Validation Summary for {BOLD}{os.path.basename(root_dir)}{RESET}:")
    print(f"Files scanned: {total_files}")
    
    if errors > 0:
        print_error(f"Conformant: NO ({errors} errors, {warnings} warnings)")
        sys.exit(1)
    else:
        if warnings > 0:
            print_success(f"Conformant: YES, but with {warnings} warnings")
        else:
            print_success("Conformant: YES (0 errors, 0 warnings)")
        sys.exit(0)

if __name__ == '__main__':
    main()
