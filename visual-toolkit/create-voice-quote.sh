#!/bin/bash
# Create voice quote video (image + voiceover)
# Usage: create-voice-quote.sh <image.png> <quote-text> <output.mp4>

IMAGE=$1
TEXT=$2
OUTPUT=$3

if [ -z "$IMAGE" ] || [ -z "$TEXT" ] || [ -z "$OUTPUT" ]; then
  echo "Usage: create-voice-quote.sh <image.png> <quote-text> <output.mp4>"
  exit 1
fi

VOICE_ID="IKne3meq5aSn9XLyUdCD"  # Charlie
TEMP_AUDIO="/tmp/quote-voice-$$.mp3"

# Generate voice using sag (ElevenLabs wrapper)
echo "Generating voice..."
sag "$TEXT" -o "$TEMP_AUDIO" --voice "$VOICE_ID"

if [ ! -f "$TEMP_AUDIO" ]; then
  echo "Error: Voice generation failed"
  exit 1
fi

# Get audio duration
DURATION=$(ffprobe -v error -show_entries format=duration -of default=noprint_wrappers=1:nokey=1 "$TEMP_AUDIO")

# Create video from image + audio
echo "Creating video..."
ffmpeg -y -loop 1 -i "$IMAGE" -i "$TEMP_AUDIO" \
  -c:v libx264 -tune stillimage -c:a aac -b:a 192k \
  -pix_fmt yuv420p -shortest -t "$DURATION" \
  -vf "scale=1080:1920:force_original_aspect_ratio=decrease,pad=1080:1920:(ow-iw)/2:(oh-ih)/2" \
  -r 30 "$OUTPUT"

rm "$TEMP_AUDIO"

echo "✓ Created: $OUTPUT"
echo "  Duration: ${DURATION}s"
