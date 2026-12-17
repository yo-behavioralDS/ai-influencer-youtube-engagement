import os
from dotenv import load_dotenv
from googleapiclient.discovery import build

load_dotenv()
youtube = build("youtube", "v3", developerKey=os.environ["YOUTUBE_API_KEY"])

response = youtube.videos().list(part="snippet", id="dQw4w9WgXcQ")
response = response.execute()
print(response["items"][0]["snippet"]["title"])