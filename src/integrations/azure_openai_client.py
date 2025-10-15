"""Azure OpenAI client integration using LangGraph and LangChain."""

from langchain_openai import AzureChatOpenAI  # , ChatOpenAI
from pydantic import SecretStr

from src.config import settings

llm = AzureChatOpenAI(
    temperature=0,
    api_key=SecretStr(settings.AZURE_OPENAI_API_KEY),
    azure_endpoint=settings.AZURE_OPENAI_ENDPOINT,
    azure_deployment=settings.AZURE_OPENAI_DEPLOYMENT,
    api_version=settings.AZURE_OPENAI_API_VERSION,
)
