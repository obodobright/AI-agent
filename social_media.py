# IMPORT ALL PACKAGES

# ASYNCIO  python asynchronous call
import asyncio
import os
from youtube_transcript_api import YouTubeTranscriptApi
from agents import Agent, Runner, WebSearchTool, function_tool, ItemHelpers
from openai import OpenAI
from dotenv import load_dotenv

# GET OPEN AI API KEY

load_dotenv()
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")


# define tools for agents
@function_tool
def generated_content(video_transcript: str, social_media_platform: str):
    print(social_media_platform)

    #     initialize OpenAi client
    client = OpenAI(api_key=OPENAI_API_KEY)
    response = client.responses.create(model="gpt-4o"),
    input = [
        {'role': 'user', "content": f"Here is a new video transcrpt:\n{video_transcript}\n\n"
                                    f"generate a social media post on my {social_media_platform} based on the video"
         }
    ],
    max_output_tokens = 2500
    return response.output_text
