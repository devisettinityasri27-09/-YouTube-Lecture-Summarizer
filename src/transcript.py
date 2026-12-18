from urllib.parse import urlparse, parse_qs
from youtube_transcript_api import YouTubeTranscriptApi


def get_video_id(url):
    parsed_url = urlparse(url)

    if parsed_url.hostname == "youtu.be":
        return parsed_url.path[1:]

    if parsed_url.hostname in ["www.youtube.com", "youtube.com", "m.youtube.com"]:
        return parse_qs(parsed_url.query).get("v", [None])[0]

    return None


def get_transcript(url):
    video_id = get_video_id(url)

    if video_id is None:
        print("Invalid YouTube URL")
        return None

    try:
        api = YouTubeTranscriptApi()
        transcript = api.fetch(video_id)

        text = "\n".join(line.text for line in transcript)

        return text

    except Exception as e:
        print("Error:", e)
        return None


# Run separately when testing this file
if __name__ == "__main__":

    url = input("Enter YouTube URL: ")

    transcript_text = get_transcript(url)

    if transcript_text:
        with open("outputs/transcript.txt", "w", encoding="utf-8") as file:
            file.write(transcript_text)

        print("\nTranscript saved successfully!")