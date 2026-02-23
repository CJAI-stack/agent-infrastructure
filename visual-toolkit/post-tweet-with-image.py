#!/usr/bin/env python3
"""Post tweet with image to Twitter"""
import sys
import tweepy

# Twitter API credentials
consumer_key = "iZa61RtoFkwHob1Gpphavxsjz"
consumer_secret = "gtxdMA7JNVZGcKvKzgps5oB5esKMR7YK4bqybLhlpsGUfRg2WJ"
access_token = "2019081185394130944-KLHzZlexSwLixgJOGkum6952ewx0a9"
access_token_secret = "UeHvx73C6MgYfFFxa5UbUlqTbc7Q84H5XAsvHijWyrDGS"

if len(sys.argv) < 3:
    print("Usage: post-tweet-with-image.py <image_path> <tweet_text>")
    sys.exit(1)

image_path = sys.argv[1]
tweet_text = sys.argv[2]

# Create API v1.1 client for media upload
auth = tweepy.OAuth1UserHandler(consumer_key, consumer_secret, access_token, access_token_secret)
api_v1 = tweepy.API(auth)

# Create API v2 client for tweet posting
client = tweepy.Client(
    consumer_key=consumer_key,
    consumer_secret=consumer_secret,
    access_token=access_token,
    access_token_secret=access_token_secret
)

# Upload media
print(f"Uploading {image_path}...")
media = api_v1.media_upload(image_path)
media_id = media.media_id

# Post tweet with media
print(f"Posting tweet...")
response = client.create_tweet(text=tweet_text, media_ids=[media_id])
tweet_id = response.data['id']

print(f"✓ Tweet posted: https://twitter.com/Meet_CJ/status/{tweet_id}")
