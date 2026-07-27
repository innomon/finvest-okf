#!/usr/bin/env python3
import os
import sys
import re
import json

def parse_frontmatter(content):
    """
    Parses YAML frontmatter block at the start of a markdown file.
    Returns (frontmatter_dict, body_content).
    """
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
            val = val.strip()
            # Handle list formats
            if val.startswith('[') and val.endswith(']'):
                val = [item.strip().strip('"').strip("'") for item in val[1:-1].split(',') if item.strip()]
            else:
                val = val.strip('"').strip("'")
            data[key] = val
            
    return data, '\n'.join(body_lines)

def main():
    root_dir = os.path.abspath(os.path.dirname(os.path.dirname(__file__)))
    print(f"Generating OKF Graph Visualizer for: {root_dir}")
    
    # Exclude directories and specific files
    exclude_dirs = {'.git', 'scripts', '.system_generated', 'scratch', '.agents'}
    exclude_files = {'SPEC.md', 'README.md'}
    
    nodes_map = {} # rel_path -> node_data
    links = [] # list of dicts: {'from': src, 'to': dest}
    
    # 1. First pass: Collect all nodes (markdown files)
    for dirpath, dirnames, filenames in os.walk(root_dir):
        dirnames[:] = [d for d in dirnames if d not in exclude_dirs]
        
        for filename in filenames:
            if not filename.endswith('.md') or filename in exclude_files:
                continue
                
            file_path = os.path.join(dirpath, filename)
            rel_path = '/' + os.path.relpath(file_path, root_dir).replace('\\', '/')
            
            with open(file_path, 'r', encoding='utf-8') as f:
                content = f.read()
                
            frontmatter, body = parse_frontmatter(content)
            
            # Extract title and description
            title = frontmatter.get('title') or filename.replace('.md', '').replace('_', ' ').replace('-', ' ').title()
            description = frontmatter.get('description') or "No description provided."
            concept_type = frontmatter.get('type') or "Reference"
            tags = frontmatter.get('tags') or []
            timestamp = frontmatter.get('timestamp') or ""
            
            nodes_map[rel_path] = {
                'id': rel_path,
                'label': title,
                'type': concept_type,
                'description': description,
                'tags': tags,
                'timestamp': timestamp,
                'absolute_path': os.path.abspath(file_path)
            }
            
    # 2. Second pass: Parse body for cross-links
    link_pattern = re.compile(r'\[([^\]]*)\]\(([^)]+)\)')
    
    for rel_path, node in nodes_map.items():
        file_path = node['absolute_path']
        with open(file_path, 'r', encoding='utf-8') as f:
            content = f.read()
            
        _, body = parse_frontmatter(content)
        
        # Scan lines ignoring code blocks
        lines = body.split('\n')
        in_code_block = False
        for line in lines:
            stripped = line.strip()
            if stripped.startswith('```'):
                in_code_block = not in_code_block
                continue
            if in_code_block:
                continue
                
            # Strip inline code
            line_clean = re.sub(r'`[^`]*`', '', line)
            
            for match in link_pattern.finditer(line_clean):
                target = match.group(2)
                
                # Filter out external/web/anchor links
                if target.startswith(('http://', 'https://', 'mailto:', '#')):
                    continue
                    
                # Strip query or anchors
                clean_target = target.split('#')[0].split('?')[0]
                if not clean_target:
                    continue
                    
                # Resolve target to root-relative path
                if clean_target.startswith('/'):
                    target_rel = clean_target
                else:
                    target_abs = os.path.normpath(os.path.join(os.path.dirname(file_path), clean_target))
                    target_rel = '/' + os.path.relpath(target_abs, root_dir).replace('\\', '/')
                
                # Check directory indexes (e.g. folder/ links to folder/index.md)
                if target_rel.endswith('/'):
                    target_rel = target_rel + 'index.md'
                elif os.path.isdir(os.path.join(root_dir, target_rel.lstrip('/'))):
                    target_rel = target_rel + '/index.md'
                    
                # Standardize path
                target_rel = target_rel.replace('//', '/')
                
                # If target exists in our node list, add link
                if target_rel in nodes_map:
                    links.append({
                        'from': rel_path,
                        'to': target_rel
                    })
                    
    # Generate HTML content
    html_template = """<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>OKF Knowledge Graph Visualizer</title>
    
    <!-- vis.js CDN -->
    <script type="text/javascript" src="https://unpkg.com/vis-network/standalone/umd/vis-network.min.js"></script>
    
    <!-- Google Fonts -->
    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
    <link href="https://fonts.googleapis.com/css2?family=Outfit:wght@300;400;500;600;700&display=swap" rel="stylesheet">
    
    <style>
        :root {
            --bg-color: #0b0f19;
            --sidebar-bg: rgba(15, 23, 42, 0.75);
            --border-color: rgba(255, 255, 255, 0.08);
            --text-color: #f1f5f9;
            --text-muted: #94a3b8;
            --accent-primary: #38bdf8;
            --accent-glow: rgba(56, 189, 248, 0.15);
            --font-family: 'Outfit', sans-serif;
            
            /* Type Colors */
            --color-focus-area: #10b981;
            --color-project: #a855f7;
            --color-reference: #0ea5e9;
            --color-template: #f43f5e;
            --color-chapter: #f59e0b;
        }

        * {
            box-sizing: border-box;
            margin: 0;
            padding: 0;
        }

        body {
            font-family: var(--font-family);
            background-color: var(--bg-color);
            background-image: radial-gradient(circle at 50% 50%, #111827 0%, #030712 100%);
            color: var(--text-color);
            height: 100vh;
            overflow: hidden;
            display: flex;
        }

        #mynetwork {
            flex: 1;
            height: 100%;
        }

        /* Sidebar Glassmorphism */
        #sidebar {
            width: 380px;
            height: 100%;
            background: var(--sidebar-bg);
            backdrop-filter: blur(16px);
            -webkit-backdrop-filter: blur(16px);
            border-left: 1px solid var(--border-color);
            display: flex;
            flex-direction: column;
            box-shadow: -10px 0 30px rgba(0, 0, 0, 0.5);
            z-index: 10;
            transition: transform 0.3s ease;
        }

        .sidebar-header {
            padding: 24px;
            border-bottom: 1px solid var(--border-color);
        }

        .sidebar-header h1 {
            font-size: 20px;
            font-weight: 600;
            letter-spacing: -0.5px;
            background: linear-gradient(135deg, #fff 0%, #94a3b8 100%);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
        }

        .search-box {
            margin-top: 16px;
            position: relative;
        }

        .search-box input {
            width: 100%;
            padding: 10px 16px;
            background: rgba(255, 255, 255, 0.04);
            border: 1px solid var(--border-color);
            border-radius: 8px;
            color: #fff;
            font-family: var(--font-family);
            font-size: 14px;
            outline: none;
            transition: all 0.2s ease;
        }

        .search-box input:focus {
            border-color: var(--accent-primary);
            box-shadow: 0 0 10px var(--accent-glow);
            background: rgba(255, 255, 255, 0.08);
        }

        .sidebar-content {
            flex: 1;
            padding: 24px;
            overflow-y: auto;
            display: flex;
            flex-direction: column;
            gap: 20px;
        }

        .empty-state {
            color: var(--text-muted);
            text-align: center;
            margin: auto 0;
            font-size: 14px;
            line-height: 1.6;
        }

        .detail-card {
            display: none;
            animation: fadeIn 0.3s ease forwards;
        }

        @keyframes fadeIn {
            from { opacity: 0; transform: translateY(10px); }
            to { opacity: 1; transform: translateY(0); }
        }

        .concept-title {
            font-size: 22px;
            font-weight: 600;
            line-height: 1.3;
            margin-bottom: 12px;
            color: #fff;
        }

        .type-badge {
            display: inline-block;
            padding: 4px 10px;
            border-radius: 6px;
            font-size: 11px;
            font-weight: 600;
            text-transform: uppercase;
            letter-spacing: 0.5px;
            margin-bottom: 16px;
        }

        .type-focus-area { background: rgba(16, 185, 129, 0.15); color: #34d399; border: 1px solid rgba(16, 185, 129, 0.3); }
        .type-project { background: rgba(168, 85, 247, 0.15); color: #c084fc; border: 1px solid rgba(168, 85, 247, 0.3); }
        .type-reference { background: rgba(14, 165, 233, 0.15); color: #38bdf8; border: 1px solid rgba(14, 165, 233, 0.3); }
        .type-template { background: rgba(244, 63, 94, 0.15); color: #fb7185; border: 1px solid rgba(244, 63, 94, 0.3); }
        .type-chapter { background: rgba(245, 158, 171, 0.15); color: #fbbf24; border: 1px solid rgba(245, 158, 171, 0.3); }

        .section-label {
            font-size: 11px;
            font-weight: 600;
            text-transform: uppercase;
            letter-spacing: 0.8px;
            color: var(--text-muted);
            margin-bottom: 6px;
        }

        .description-text {
            font-size: 14px;
            line-height: 1.6;
            color: var(--text-color);
            background: rgba(255, 255, 255, 0.02);
            padding: 12px;
            border-radius: 8px;
            border: 1px solid var(--border-color);
        }

        .tag-pill {
            display: inline-block;
            padding: 3px 8px;
            background: rgba(255, 255, 255, 0.05);
            border: 1px solid var(--border-color);
            border-radius: 6px;
            font-size: 12px;
            color: var(--text-muted);
            margin-right: 6px;
            margin-bottom: 6px;
        }

        .meta-info-item {
            font-size: 13px;
            color: var(--text-muted);
            display: flex;
            justify-content: space-between;
            padding: 8px 0;
            border-bottom: 1px solid rgba(255, 255, 255, 0.04);
        }

        .meta-info-item span:last-child {
            color: var(--text-color);
            font-weight: 500;
        }

        .btn-open-vscode {
            display: flex;
            align-items: center;
            justify-content: center;
            gap: 8px;
            width: 100%;
            padding: 12px;
            background: linear-gradient(135deg, #0284c7 0%, #0369a1 100%);
            border: none;
            border-radius: 8px;
            color: #fff;
            font-family: var(--font-family);
            font-size: 14px;
            font-weight: 600;
            cursor: pointer;
            text-decoration: none;
            transition: all 0.2s ease;
            box-shadow: 0 4px 12px rgba(2, 132, 199, 0.3);
            margin-top: auto;
        }

        .btn-open-vscode:hover {
            transform: translateY(-1px);
            box-shadow: 0 6px 16px rgba(2, 132, 199, 0.4);
            filter: brightness(1.1);
        }

        .btn-open-vscode:active {
            transform: translateY(0);
        }

        /* Controls Panel */
        .controls {
            position: absolute;
            bottom: 24px;
            left: 24px;
            display: flex;
            gap: 10px;
            z-index: 10;
        }

        .control-btn {
            background: var(--sidebar-bg);
            backdrop-filter: blur(8px);
            -webkit-backdrop-filter: blur(8px);
            border: 1px solid var(--border-color);
            color: var(--text-color);
            width: 40px;
            height: 40px;
            border-radius: 8px;
            cursor: pointer;
            display: flex;
            align-items: center;
            justify-content: center;
            font-size: 18px;
            transition: all 0.2s ease;
            box-shadow: 0 4px 12px rgba(0, 0, 0, 0.3);
        }

        .control-btn:hover {
            background: rgba(255, 255, 255, 0.1);
            border-color: var(--accent-primary);
            color: var(--accent-primary);
        }
    </style>
</head>
<body>

    <div class="controls">
        <button class="control-btn" onclick="zoomIn()" title="Zoom In">+</button>
        <button class="control-btn" onclick="zoomOut()" title="Zoom Out">-button>
        <button class="control-btn" onclick="resetView()" title="Fit Graph">⛶</button>
    </div>

    <div id="mynetwork"></div>

    <div id="sidebar">
        <div class="sidebar-header">
            <h1>OKF Knowledge Graph</h1>
            <div class="search-box">
                <input type="text" id="searchInput" placeholder="Search concepts or tags..." oninput="handleSearch()">
            </div>
        </div>
        
        <div class="sidebar-content">
            <div id="empty-state" class="empty-state">
                Select a node in the network to inspect its YAML frontmatter, links, and open the document.
            </div>
            
            <div id="detail-card" class="detail-card">
                <div id="node-title" class="concept-title">Concept Title</div>
                <div id="node-type" class="type-badge">Reference</div>
                
                <div style="margin-bottom: 16px;">
                    <div class="section-label">Description</div>
                    <div id="node-desc" class="description-text">Description goes here...</div>
                </div>
                
                <div style="margin-bottom: 16px;">
                    <div class="section-label">Tags</div>
                    <div id="node-tags"></div>
                </div>
                
                <div style="margin-bottom: 24px;">
                    <div class="section-label">Metadata</div>
                    <div class="meta-info-item">
                        <span>Concept ID</span>
                        <span id="node-id">/path</span>
                    </div>
                    <div class="meta-info-item">
                        <span>Last Modified</span>
                        <span id="node-time">-</span>
                    </div>
                </div>
                
                <a id="btn-vscode" class="btn-open-vscode" href="#">
                    <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M18 13v6a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V8a2 2 0 0 1 2-2h6"></path><polyline points="15 3 21 3 21 9"></polyline><line x1="10" y1="14" x2="21" y2="3"></line></svg>
                    Open in VS Code
                </a>
            </div>
        </div>
    </div>

    <script type="text/javascript">
        // Inject Nodes and Edges from Python
        const nodesData = _NODES_JSON_;
        const edgesData = _EDGES_JSON_;

        // Group colors
        const groupStyles = {
            "Focus Area": { color: "#10b981", shape: "dot", size: 28 },
            "Project": { color: "#a855f7", shape: "dot", size: 25 },
            "Reference": { color: "#0ea5e9", shape: "dot", size: 22 },
            "Template": { color: "#f43f5e", shape: "dot", size: 20 },
            "Book Chapter": { color: "#f59e0b", shape: "dot", size: 25 },
            "KDP Book Project": { color: "#f59e0b", shape: "dot", size: 26 }
        };

        // Format nodes for vis.js
        const nodes = new vis.DataSet(nodesData.map(node => {
            const style = groupStyles[node.type] || { color: "#64748b", shape: "dot", size: 20 };
            return {
                id: node.id,
                label: node.label,
                title: node.description, // Tooltip
                value: style.size,
                color: {
                    background: style.color,
                    border: style.color,
                    highlight: {
                        background: "#fff",
                        border: style.color
                    }
                },
                shape: style.shape,
                font: {
                    color: "#e2e8f0",
                    face: "Outfit",
                    size: 14,
                    strokeWidth: 3,
                    strokeColor: "#0b0f19"
                }
            };
        }));

        const edges = new vis.DataSet(edgesData.map(edge => {
            return {
                from: edge.from,
                to: edge.to,
                arrows: "to",
                color: {
                    color: "rgba(255, 255, 255, 0.15)",
                    highlight: "#38bdf8",
                    hover: "rgba(255, 255, 255, 0.3)"
                },
                width: 1.5,
                smooth: {
                    type: "continuous"
                }
            };
        }));

        const container = document.getElementById("mynetwork");
        const data = { nodes: nodes, edges: edges };
        const options = {
            interaction: {
                hover: true,
                tooltipDelay: 200
            },
            physics: {
                solver: "forceAtlas2Based",
                forceAtlas2Based: {
                    gravitationalConstant: -50,
                    centralGravity: 0.01,
                    springLength: 100,
                    springConstant: 0.08
                },
                stabilization: {
                    iterations: 150
                }
            }
        };

        const network = new vis.Network(container, data, options);

        // Sidebar Elements
        const emptyState = document.getElementById("empty-state");
        const detailCard = document.getElementById("detail-card");
        const nodeTitle = document.getElementById("node-title");
        const nodeType = document.getElementById("node-type");
        const nodeDesc = document.getElementById("node-desc");
        const nodeTags = document.getElementById("node-tags");
        const nodeId = document.getElementById("node-id");
        const nodeTime = document.getElementById("node-time");
        const btnVscode = document.getElementById("btn-vscode");

        // Handle Node Selection
        network.on("selectNode", function (params) {
            const selectedId = params.nodes[0];
            const nodeInfo = nodesData.find(n => n.id === selectedId);
            
            if (nodeInfo) {
                // Update Sidebar
                emptyState.style.display = "none";
                detailCard.style.display = "flex";
                
                nodeTitle.innerText = nodeInfo.label;
                nodeType.innerText = nodeInfo.type;
                
                // Style type badge
                nodeType.className = "type-badge";
                const typeClass = "type-" + nodeInfo.type.toLowerCase().replace(/\\s+/g, '-');
                nodeType.classList.add(typeClass);
                
                nodeDesc.innerText = nodeInfo.description;
                nodeId.innerText = nodeInfo.id;
                nodeTime.innerText = nodeInfo.timestamp || "Not specified";
                
                // Tags
                nodeTags.innerHTML = "";
                if (nodeInfo.tags && nodeInfo.tags.length > 0) {
                    nodeInfo.tags.forEach(tag => {
                        const tagSpan = document.createElement("span");
                        tagSpan.className = "tag-pill";
                        tagSpan.innerText = tag;
                        nodeTags.appendChild(tagSpan);
                    });
                } else {
                    nodeTags.innerHTML = "<em style='color: var(--text-muted); font-size:12px;'>No tags</em>";
                }
                
                // VS Code protocol link: vscode://file/<path>
                const vscodeUrl = "vscode://file" + nodeInfo.absolute_path;
                btnVscode.href = vscodeUrl;
            }
        });

        network.on("deselectNode", function () {
            emptyState.style.display = "block";
            detailCard.style.display = "none";
        });

        // Search Heuristics
        function handleSearch() {
            const query = document.getElementById("searchInput").value.toLowerCase();
            if (!query) {
                resetHighlight();
                return;
            }

            const matchedNodeIds = nodesData.filter(node => {
                const titleMatch = node.label.toLowerCase().includes(query);
                const tagMatch = node.tags.some(t => t.toLowerCase().includes(query));
                const typeMatch = node.type.toLowerCase().includes(query);
                return titleMatch || tagMatch || typeMatch;
            }).map(n => n.id);

            // Highlight matched nodes
            const allNodeIds = nodes.getIds();
            allNodeIds.forEach(id => {
                if (matchedNodeIds.includes(id)) {
                    nodes.update({
                        id: id,
                        color: {
                            background: "rgba(56, 189, 248, 0.8)",
                            border: "#38bdf8"
                        },
                        font: { size: 16 }
                    });
                } else {
                    nodes.update({
                        id: id,
                        color: {
                            background: "rgba(100, 116, 139, 0.15)",
                            border: "rgba(100, 116, 139, 0.1)"
                        },
                        font: { size: 11 }
                    });
                }
            });

            if (matchedNodeIds.length > 0) {
                // Focus on the first match
                network.focus(matchedNodeIds[0], {
                    scale: 1.2,
                    animation: {
                        duration: 500,
                        easingFunction: "easeInOutQuad"
                    }
                });
            }
        }

        function resetHighlight() {
            nodesData.forEach(node => {
                const style = groupStyles[node.type] || { color: "#64748b", shape: "dot", size: 20 };
                nodes.update({
                    id: node.id,
                    color: {
                        background: style.color,
                        border: style.color
                    },
                    font: { size: 14 }
                });
            });
        }

        // Camera Controls
        function zoomIn() {
            network.moveTo({ scale: network.getScale() * 1.2 });
        }

        function zoomOut() {
            network.moveTo({ scale: network.getScale() / 1.2 });
        }

        function resetView() {
            network.fit({
                animation: {
                    duration: 500,
                    easingFunction: "easeInOutQuad"
                }
            });
        }
    </script>
</body>
</html>
"""

    # Inject JSON nodes and edges into template
    html_output = html_template.replace('_NODES_JSON_', json.dumps(list(nodes_map.values()), indent=2))
    html_output = html_output.replace('_EDGES_JSON_', json.dumps(links, indent=2))
    
    # Save the file to root directory
    output_path = os.path.join(root_dir, 'graph.html')
    with open(output_path, 'w', encoding='utf-8') as f:
        f.write(html_output)
        
    print(f"Graph visualizer generated successfully: {output_path}")
    print(f"You can now open 'graph.html' in your browser to view your OKF Knowledge Base Graph!")

if __name__ == '__main__':
    main()
