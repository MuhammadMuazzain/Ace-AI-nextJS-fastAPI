from langchain_community.llms import OpenAI
from core.config import settings

def get_openai_client():
    # return OpenAI(api_key=settings.OPENAI_API_KEY)
    return OpenAI(api_key=settings.OPENAI_API_KEY)
