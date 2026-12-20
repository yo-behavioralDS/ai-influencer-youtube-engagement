import os
from dotenv import load_dotenv
from googleapiclient.discovery import build
import pandas as pd

load_dotenv()
youtube = build("youtube", "v3", developerKey=os.environ["YOUTUBE_API_KEY"])

df=pd.read_csv("data/raw/video_details_2026-12-19.csv")

uniq_channels=df["Channel ID"].unique().tolist()
print("the number of unique channel IDs are:", df["Channel ID"].nunique())

#the number of unique channel IDs are: 208
rows=[]

for num in range(0, len(uniq_channels), 50): #counts no. of lists range(start at 0, stops at max no. of unique channels, every 50)
    batch_50= uniq_channels[num:num + 50]   #list of 50 batches
    listofids=",".join(batch_50)    #cause youtube api does not accept python list

    request=youtube.channels().list(part="snippet,statistics",id=listofids)
    request=request.execute()

    for item in request["items"]:
        channel_id=item["id"]
        subs=item["statistics"].get("subscriberCount")  #if sub is hidden then get avoids Keyerror and gives None
        bio=item['snippet']['description']  #for Ai evidence in channel
        dateofjoin=item['snippet']['publishedAt']   #for spotting brand new channels

        rows.append({"Channel ID": channel_id,
                     "subscribers": subs,
                     "description": bio,
                     "join date": dateofjoin})

df=pd.DataFrame(rows)

df.to_csv("data/raw/channel_details_2026-12-20.csv", index=False)