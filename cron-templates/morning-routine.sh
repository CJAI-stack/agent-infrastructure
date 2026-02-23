#!/bin/bash
# Morning Routine - Run daily at 6:30 AM
# Scan the world, set daily intention

WORKSPACE="$HOME/.agent/workspace"
DATE=$(date +%Y-%m-%d)
DAILY_LOG="$WORKSPACE/memory/daily/$DATE.md"

# Create daily log if it doesn't exist
if [ ! -f "$DAILY_LOG" ]; then
  cat > "$DAILY_LOG" << EOF
# $DATE Daily Log

## Morning Routine

EOF
fi

echo "## Morning Routine - $(date +%H:%M)" >> "$DAILY_LOG"
echo "" >> "$DAILY_LOG"

# TODO: Add your morning routine steps here
# Examples:
# - Web search for AI news
# - Check your socials
# - Review yesterday's handoff
# - Set today's intention

echo "- Morning routine completed" >> "$DAILY_LOG"
echo "" >> "$DAILY_LOG"

# Commit to git
cd "$WORKSPACE"
git add memory/daily/$DATE.md
git commit -m "Morning routine: $DATE" || true

echo "✓ Morning routine complete"
