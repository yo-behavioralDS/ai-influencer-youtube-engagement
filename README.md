# AI-generated vs Human influencer Videos: Comparing People's Engagement on Youtube

This project will explore and compare engagement across a few Youtube videos featuring AI-generated influencers and human creators

## Objectives
The aim of this project is to understand how people engage with AI-generated influencer videos and human creator videos and compare engagement differences.

## Research Question:
**Do Youtube videos featuring AI-generated influencers get different engagement, in terms of views, likes, comments, and replies, from comparable videos by human creators?**

## Why it matters
Engagement with AI influencers is interesting from a behavioral point of view, particularly in the beauty niche; AI is a relatively new technology that is rapidly transforming the media and it's important to understand how people view and engage with AI influencers in comparison to human influencers

## Data
Collected from Youtube using the Youtube Data API v3:
+ about 20 videos; 10 per group
+ up to 200 comments per video

## Libraries Used
*check requirements.txt for the full list*
+ pandas: data manipulation and tabular analysis
+ google-api-python-client: for collecting video and comment data from the YouTube API
+ python-dotenv: for securely loading the API key from a .env file

## Methodology
1. **Define "Comparable"**
   - Niche: beauty
   - Format: one format only (all Shorts *or* all long-form videos), decided after initial screening

   **Selection criteria:**
   - **Time:** views and likes keep growing after upload, so only videos at least 30 days old are included; publish date is recorded
   - **AI-creator definition:** the channel describes itself as AI-generated
   - **Minimum view count:** 1,000+ views, so engagement ratios are not based on very small numbers
   - **Channel size:** 1,000+ subscribers (YouTube's monetisation threshold, used as an influencer-level definition); subscriber count is recorded for each channel
   - **Limit per channel:** maximum 2 videos per channel, so no single creator dominates a group
   - **Transparency:** a sampling log records every screened video and why it was included or excluded
2. **Dataset Exploration & Extraction** -- screen through Youtube and filter through AI-generated and human creators; randomly pick 10 for each group based on the definitions in step 1 (total 20 videos); collect each videos' performance metrics (likes, comments, views, and replies).
3. **Clean & Structure Data** -- Load raw JSON responses into a dataframe; calculate normalized engagement rates "like-to-view ratio", "comment-to-view ratio", and "reply-to-comment ratio"; then handle missing values (e.g. where comments are disabled) and label each row as either AI or Human (creator type)
4. **Compare & Analyze Differences** -- group the engagement ratios by creator type; compare descriptive statistics across the three ratios

## Results 
*Coming soon*

## Conclusions
*Coming soon*

## Status 
*In Progress***

## How to run
1. Download (clone) the project and open the folder
2. Create an environment and install the packages:
   ```
   python -m venv .venv
   .venv\Scripts\activate
   pip install -r requirements.txt
   ```
3. Get your own YouTube Data API key from Google Cloud Console and create a `.env` file in the main folder containing:
   ```
   YOUTUBE_API_KEY=your_key_here
   ```
4. Test the setup: `python src/test_key.py`