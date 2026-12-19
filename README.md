# AI-generated vs Human influencer Videos: Comparing People's Engagement on YouTube

This project will explore and compare engagement across a few YouTube videos featuring AI-generated influencers and human creators

## Objectives
The aim of this project is to understand how people engage with AI-generated influencer videos and human creator videos and compare engagement differences.

## Research Question:
**Do YouTube videos featuring AI-generated influencers get different engagement, in terms of views, likes, comments, and replies, from comparable videos by human creators?**

## Why it matters
Engagement with AI influencers is interesting from a behavioral point of view, particularly in the beauty niche; AI is a relatively new technology that is rapidly transforming the media and it's important to understand how people view and engage with AI influencers in comparison to human influencers

## Data
Collected from YouTube using the YouTube Data API v3:
+ 300 search results (6 search terms × top 50 results), collected on 19/12/2026
+ screened against the selection criteria; 10 eligible videos per group randomly selected (20 videos in total)
+ up to 200 comments per video

## Libraries Used
*check requirements.txt for the full list*
+ pandas: data manipulation and tabular analysis
+ google-api-python-client: for collecting video and comment data from the YouTube API
+ python-dotenv: for securely loading the API key from a .env file

## Methodology
1. **Define "Comparable"**
   - Niche: beauty (GRWM, makeup or skincare content)
   - Format: Shorts only, as almost all AI beauty content on YouTube is short-form

   **Selection criteria (applied equally to both groups):**
   - **AI video:** features an AI-generated persona that the channel discloses as AI, and the video itself is GRWM, makeup or skincare content
   - **Human video:** features a real person's face on camera, has no AI disclosure in the hashtags or bio and no synthetic label, and the video itself is GRWM, makeup or skincare content
   - **Time:** views and likes keep growing after upload, so only videos at least 30 days old are included; publish date is recorded
   - **Channel size:** under 10k subscribers. The original 1,000+ subscriber rule was dropped because it would have excluded most AI channels; instead both groups are limited to small channels so they are size-matched
   - **Minimum view count:** 1,000+ views, so engagement ratios are not based on very small numbers. Backup rule (set before screening): if fewer than 12 AI videos qualify, the threshold is lowered to 500 for both groups
   - **Limit per channel:** maximum 2 videos per channel, so no single creator dominates a group
   - **Transparency:** a screening log records every screened video and why it was included or excluded

2. **Search, Screen & Sample** -- videos were found using the YouTube API rather than the website, because API results are not personalised by watch history. Search terms (top 50 English Shorts results each):
   - AI: "virtual influencer GRWM", "#aiinfluencer makeup", "ai influencer makeup tut"
   - Human: "#grwmroutine", "#smallyoutuber grwm", "#smallyoutuber makeup"

   A pilot run replaced two weak terms: "AI model makeup" mostly returned humans doing AI-inspired makeup, and "#smallyoutubermakeuptut" returned no results. Results were screened against the criteria above, then Python randomly picked 10 eligible videos per group.
3. **Clean & Structure Data** -- Load raw JSON responses into a dataframe; calculate normalized engagement rates "like-to-view ratio", "comment-to-view ratio", and "reply-to-comment ratio"; then handle missing values (e.g. where comments are disabled) and label each row as either AI or Human (creator type)
4. **Compare & Analyze Differences** -- group the engagement ratios by creator type; compare descriptive statistics across the three ratios

## Limitations
+ Small sample (10 videos per group), so results are exploratory rather than conclusive
+ human creators were partly found via #smallyoutuber to macth the small size of AI channels; this may have over-represemted growth-seeking creators
+ All creators observed in both groups presented as female; gender was not a selection criterion
+ API search results can differ from what users see in the YouTube app

## Results 
*Coming soon*

## Conclusions
*Coming soon*

## Status 
***In Progress***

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
   YouTube_API_KEY=your_key_here
   ```
4. Test the setup: `python src/test_key.py`
5. Collect the search results :`python src/search_candidates.py`