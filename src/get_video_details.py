import os
from dotenv import load_dotenv
from googleapiclient.discovery import build
import pandas as pd

load_dotenv()
youtube = build("youtube", "v3", developerKey=os.environ["YOUTUBE_API_KEY"])

#read csv and list the unique video IDs
df=pd.read_csv("data/raw/search_results_2026-12-19.csv")

unique_videos=df["Video Id"].unique().tolist()   #returns a numpy array; convert it into list

print(len(unique_videos))   #or print(df["Video Id"].value_counts())

# #get details for first 50 IDs

# part = "snippet,statistics,contentDetails"
# first_50 = unique_videos[0:50] 
# id_list = ",".join(first_50)

# response = youtube.videos().list(part=part, id = id_list)
# response = response.execute()

# for item in response["items"]:
#     viewscount= item["statistics"]["viewCount"]
#     datepublish =  item["snippet"]["publishedAt"]
#     vid_id = item["id"]
    
#     print(vid_id, viewscount,datepublish)

#save all 286 unique IDs to a CSV

rows=[]

for i in range(0, len(unique_videos), 50):
    
    batches_50 = unique_videos[i:i + 50]
    id_list=",".join(batches_50)

    part = "snippet,statistics,contentDetails"
    response = youtube.videos().list(part=part, id = id_list)
    response = response.execute()

    for item in response["items"]:
        viewscount= item["statistics"]["viewCount"]
        datepublish =  item["snippet"]["publishedAt"]
        vid_id = item["id"]
        title=item["snippet"]["title"]
        channel=item["snippet"]["channelTitle"]
        channel_id=item["snippet"]["channelId"]
        likes=item["statistics"].get("likeCount")
        commentcount= item["statistics"].get("commentCount")
        duration=item["contentDetails"]["duration"]

        
        print(vid_id, viewscount,datepublish)

        rows.append({"Video Id":vid_id,
                     "Title": title,
                     "Views Count": viewscount,
                     "Likes Count": likes,
                     "Comment Count": commentcount,
                     "Published Date": datepublish,
                     "Channel Name": channel,
                     "Duration": duration,
                     "Channel ID": channel_id})

df=pd.DataFrame(rows)
df.to_csv("data/raw/video_details_2026-12-19.csv", index=False)