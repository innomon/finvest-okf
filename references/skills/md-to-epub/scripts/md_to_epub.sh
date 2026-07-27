#!/bin/bash

# Usage: md_to_epub.sh <output_name> <cover_image> <metadata_file> <css_file> [input_files...]

OUTPUT="$1"
COVER="$2"
METADATA="$3"
CSS="$4"
shift 4
INPUT_FILES="$@"

if [ -z "$OUTPUT" ] || [ -z "$COVER" ] || [ -z "$INPUT_FILES" ]; then
    echo "Usage: $0 <output_name.epub> <cover_image> <metadata_file> <css_file> <input_file1.md> [input_file2.md...]"
    exit 1
fi

# Create a temporary directory for processed files
TEMP_DIR=$(mktemp -d)
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PRE_PROCESSOR="$SCRIPT_DIR/pre_process_md.py"

# Copy files to temp dir and pre-process them
TEMP_FILES=""
for f in $INPUT_FILES; do
    BASENAME=$(basename "$f")
    cp "$f" "$TEMP_DIR/$BASENAME"
    TEMP_FILES="$TEMP_FILES $TEMP_DIR/$BASENAME"
done

echo "Pre-processing Markdown files for EPUB compatibility..."
python3 "$PRE_PROCESSOR" $TEMP_FILES

PANDOC_CMD="pandoc --metadata-file=$METADATA --epub-cover-image=$COVER --toc --css=$CSS --webtex -t epub3 -o $OUTPUT $TEMP_FILES"

echo "Executing: $PANDOC_CMD"
$PANDOC_CMD

EXIT_CODE=$?

# Cleanup
rm -rf "$TEMP_DIR"

if [ $EXIT_CODE -eq 0 ]; then
    echo "Successfully created $OUTPUT"
else
    echo "Error creating EPUB"
    exit 1
fi
