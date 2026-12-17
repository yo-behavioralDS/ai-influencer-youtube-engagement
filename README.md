# AI Trust and Security Project
--------
This project will explore and compare engagement across a few videos in Youtube about AI
------
## Objectives
The aim of this project is to understand how people engage with AI-generated influencer videos and human creator videos and compare engagement differences.
-----
## Research Question:
**Do Youtube videos featuring AI-generated influencers get different engagement in terms of views, likes, comments, and replies from comparable videos by human creators?
-----
## Datasets
+ about 20 videos; 10 per group
+ up to 200 comments per video
------
## Libraries Used
*check file requirements.txt for more info*
+ numpy & pandas: data manipulation and tabular analysis
+  google-api-python-client: for interacting with Google APIs
+ requests: making standard web/HTTP requests
+ pyton-dotenv: for securaly loading API keys and secrets from a .env file
+ **Google & Data Serialization** : google-auth, google-api-core, protobuf, proto-plus, googleapis-common-protos (handle login and data formatting for Google)
+ **Web & Security** : urllib3, httplib2, certifi, cryptography, charset-normalizer, idna, uritemplate, pyasn1, cffi, pycparser (handle encrypted connections, SSL certificates and URL parsing)
+ **Dates & Utilities** : python-dateutil, tzdata, pyparsing, opentelemetry-api, typing_extensions (handle time zones, test parsing, and system monitoring)
-------
## Methodology
1. Define "Comparable" -- niche & video format
2. Dataset Exploration & Extraction -- screen through Youtube and filter through AI-generated and human creators; randomly pick 10 for each group based on prerequisite definitions (total 20 videos); parse through the each videos' performance metrics.
3. Clean & Structure Data -- Load raw JSON responses into a dataframe; calculate normalized engagement rates "like-to-view ratio", "comment-to-view ratio", and "reply-to-comment ratio"; then handle missing values (e.g. where comments are disabled) and label each row as either AI or Human (creator type)
4. Compare & Analyze Differences: group dataset by creator type; compare descriptive analysis across four metrics (likes, views, comments, replies)
------
## Results 

------
## Conclusions

-------
## Status 
***In Progress***