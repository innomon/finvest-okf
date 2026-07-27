#!/usr/bin/env node

const { execSync } = require('child_process');
const fs = require('fs');

/**
 * Consolidates multiple markdown files into one and converts to PDF.
 * Usage: node md2pdf.cjs <output.pdf> <file1.md> [file2.md ...]
 */

const args = process.argv.slice(2);
if (args.length < 2) {
  console.log("Usage: node md2pdf.cjs <output.pdf> <file1.md> [file2.md ...]");
  process.exit(1);
}

const outputFile = args[0];
const inputFiles = args.slice(1);

const tempMd = 'temp_consolidated.md';
const tempHtml = 'temp_consolidated.html';

try {
  // 1. Consolidate
  let content = "";
  
  if (inputFiles.length === 1) {
    // If only one file is provided, use its content directly without adding redundant wrappers
    if (fs.existsSync(inputFiles[0])) {
      content = fs.readFileSync(inputFiles[0], 'utf8');
    } else {
      throw new Error(`File not found: ${inputFiles[0]}`);
    }
  } else {
    // For multiple files, combine them with clear separations and headers
    content = "# Consolidated Documentation\n\n";
    inputFiles.forEach(file => {
      if (fs.existsSync(file)) {
        const fileContent = fs.readFileSync(file, 'utf8');
        const fileName = file.split('/').pop().replace('.md', '');
        content += `\n---\n\n# ${fileName}\n\n${fileContent}\n`;
      } else {
        console.warn(`Warning: File not found: ${file}`);
      }
    });
  }
  
  // --- Linting Layer ---
  function lintMarkdown(md) {
    // Fix 1: Insert a blank line between bold text (pseudo-headings) and bullet lists
    // Matches e.g., "**Key Highlights:**\n* Item" -> "**Key Highlights:**\n\n* Item"
    md = md.replace(/(\*\*[^\n]+\*\*)\n(\s*[\*\-]\s)/g, '$1\n\n$2');
    
    // Fix 2: Ensure a blank line after standard ATX headings (e.g., "# Heading\nText" -> "# Heading\n\nText")
    md = md.replace(/^(#{1,6}\s+[^\n]+)\n([^\n])/gm, '$1\n\n$2');
    
    return md;
  }
  
  content = lintMarkdown(content);
  fs.writeFileSync(tempMd, content);

  // 2. Markdown to HTML (standalone with simple CSS and TOC)
  console.log("Converting Markdown to HTML...");
  // Fix: Added --toc and --toc-depth=3 to ensure Pandoc generates a proper Table of Contents
  // Added --embed-resources so CSS is fetched and inlined before PDF generation
  execSync(`pandoc -f markdown-yaml_metadata_block --standalone --embed-resources --toc --toc-depth=3 --to html "${tempMd}" -o "${tempHtml}" --css https://cdn.jsdelivr.net/npm/water.css@2/out/water.css --metadata title="Document"`);

  // 3. HTML to PDF
  console.log("Generating PDF using Chromium...");
  // Add 2>/dev/null to hide noisy Chromium logs about unrecognized flags or missing descriptors
  // Use --no-pdf-header-footer to remove default browser-generated headers/footers (URL, title, timestamp)
  execSync(`chromium --headless --no-sandbox --disable-gpu --no-pdf-header-footer --print-to-pdf="${outputFile}" "${tempHtml}" 2>/dev/null`);

  console.log(`✅ PDF successfully created: ${outputFile}`);

} catch (error) {
  console.error("❌ Error generating PDF:", error.message);
  process.exit(1);
} finally {
  // Cleanup
  if (fs.existsSync(tempMd)) fs.unlinkSync(tempMd);
  if (fs.existsSync(tempHtml)) fs.unlinkSync(tempHtml);
}
