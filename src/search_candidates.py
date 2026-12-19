import os
from dotenv import load_dotenv
from googleapiclient.discovery import build
import pandas as pd

load_dotenv()
youtube = build("youtube", "v3", developerKey=os.environ["YOUTUBE_API_KEY"])

search_terms= {
    "AI": ["virtual influencer GRWM",
                "#aiinfluencer makeup",
                "ai influencer makeup tut"],
    "Human": ["#grwmroutine",
                "#smallyoutuber grwm",
                "#smallyoutuber makeup"]
}

# search_terms= {
#     "Test ai": ["realistic ai beauty influencer makeup tutorial",
#                 "AI model makeup",
#                 "#aiinfluencer makeup"],
#     "Test human": ["#smallyoutubermakeuptut",
#                    "#smallyoutuber makeup"]
# }

rows = []

for group, search in search_terms.items(): #(key, value)
    for s in search:
        print(group, s)
        response = youtube.search().list(part="snippet", q=s, videoDuration= "short", type="video", maxResults=50, relevanceLanguage="en")
        response = response.execute()
       
        for rank, item in enumerate(response["items"], start=1): 
            video_id = item["id"]["videoId"]
            title=item["snippet"]["title"]
            rows.append({"Group":group,
                         "Search terms": s,
                         "Video Id": video_id,
                         "Title": title,
                         "Rank": rank})

df= pd.DataFrame(rows)

df.to_csv("data/raw/search_results_2026-12-19.csv", index=False)
