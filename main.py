import os
from dotenv import load_dotenv
import google_auth_oauthlib.flow
from googleapiclient.discovery import build
import googleapiclient.errors


load_dotenv()
API_KEY = os.getenv("API")

def parse_time_iso(time: str)-> int:
    time = time[1:]
    h = 0
    m = 0
    s = 0
    d = 0
    cur = 0
    for c in time:
        if c == 'T':
            pass
        elif c == 'H':
            h += cur
            cur = 0
        elif c == 'M':
            m += cur
            cur = 0
        elif c == 'S':
            s += cur
            cur = 0
        elif c == 'D':
            d += cur
            cur = 0
        else:
            cur *= 10
            cur += int(c)
    return s + m * 60 + h * 60 * 60 + d * 60 * 60 * 24

def find_video(target_time: int):
    api_service_name = "youtube"
    api_version = "v3"
    youtube = build(api_service_name, api_version, developerKey=API_KEY)
    youtube.search()

    search_response = youtube.search().list(
        q=f'{target_time} seconds timer',
        part="id",
        type="video",
        maxResults=100000,
    )
    response = search_response.execute()
    videos_id = [elem['id']['videoId'] for elem in response['items']]
    
    videos_response = youtube.videos().list(
        part="contentDetails,snippet",
        id=",".join(videos_id)
    ).execute()
    
    # ans = []
    
    for video in videos_response['items']:
        duration = video['contentDetails']['duration']
        time = parse_time_iso(duration)
        # ans.append((duration, video['id'], time))
        
        if abs(time - target_time) == 0:
            return f"https://www.youtube.com/watch?v={video['id']}"
    
    # print(ans)
    return 0
if __name__ == "__main__":
    print(find_video(360))