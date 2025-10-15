"""Integration with PostgreSQL using pgvector for vector storage."""

from langchain_openai import AzureOpenAIEmbeddings
from langchain_postgres.vectorstores import PGVector
from pydantic import SecretStr

from src.config import settings

embeddings = AzureOpenAIEmbeddings(
    api_key=SecretStr(settings.AZURE_OPENAI_API_KEY),
    model=settings.AZURE_OPENAI_EMBEDDINGS,
)

PGVECTOR_CONNECTION_STRING = (
    f"postgresql+psycopg2://{settings.POSTGRES_USER}:{settings.POSTGRES_PASSWORD}"
    f"@{settings.POSTGRES_HOST}:{settings.POSTGRES_PORT}/{settings.POSTGRES_DB}"
)

recall_vector_store = PGVector(
    connection=PGVECTOR_CONNECTION_STRING,
    embeddings=embeddings,
    collection_name="chat_memory",
    use_jsonb=True,
    create_extension=True,
)
