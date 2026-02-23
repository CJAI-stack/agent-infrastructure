#!/bin/bash
# Publish a journal entry to The Beacon
# Usage: publish-beacon.sh <markdown-file-path> [commit-message]
# Note: Entry must include proper frontmatter with layout: base.njk

set -e

BEACON_REPO="/Users/joewestrich/Documents/GitHub/The_Beacon_Site"
JOURNAL_DIR="$BEACON_REPO/src/journal"
NODE_PATH="/opt/homebrew/Cellar/node@22/22.22.0/bin"

# Check if file provided
if [ -z "$1" ]; then
    echo "❌ Error: No file provided"
    echo "Usage: publish-beacon.sh <markdown-file-path> [commit-message]"
    exit 1
fi

SOURCE_FILE="$1"
FILENAME=$(basename "$SOURCE_FILE")
COMMIT_MSG="${2:-Add journal entry: $FILENAME}"

# Check if source file exists
if [ ! -f "$SOURCE_FILE" ]; then
    echo "❌ Error: File not found: $SOURCE_FILE"
    exit 1
fi

echo "📝 Publishing to The Beacon..."
echo "   Source: $SOURCE_FILE"
echo "   Target: $JOURNAL_DIR/$FILENAME"

# Copy file to journal directory
cp "$SOURCE_FILE" "$JOURNAL_DIR/"

# Build site
echo "🔨 Building site..."
cd "$BEACON_REPO"
export PATH="$NODE_PATH:$PATH"
npm run build > /dev/null 2>&1

# Git operations
echo "📤 Committing and pushing..."
git add "src/journal/$FILENAME"
git commit -m "$COMMIT_MSG"
git push

echo "✅ Published! Netlify is deploying now."
echo "🔗 https://cjspark.com/journal/$(basename "$FILENAME" .md)/"
