# auto-ai-agent

An AI agent that autonomously generates and executes Python code to solve user-defined tasks.

## Setup Instructions

1. **Install Package Manager `uv`**

   ```
   # On macOS and Linux.
   curl -LsSf https://astral.sh/uv/install.sh | sh
   ```

   ```
   # On Windows.
   powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
   ```

   Or from [PyPI](https://pypi.org/project/uv/):

   ```
   # With pip.
   pip install uv
   ```

2. **Install Local Virtual Environment**:

   ```
   uv venv --python 3.12.0
   ```

   Then activate:

   ```
   source .venv/bin/activate
   ```

3. **Install Dependencies**:

   Install all the dependencies:

   ```
   uv sync --frozen --no-cache
   ```

## Run the Application

### Local Run

**Notice**: it's encourage to run it using [Using Dev Containers](#using-dev-containers-vs-code-only)

Start the `FastAPI` using `uvicorn` server with:

```
uvicorn src.main:app --host 0.0.0.0 --port 8001 --reload
```

You can start using the API with url [http://localhost:8001](http://localhost:8001).

### Using Docker

```
docker build -t auto-ai-agent . && docker run -p 8001:8001 --rm --name "auto-ai-agent" auto-ai-agent
```

### Using Dev Containers (VSCode only)

1. Prerequisites needed:
   Make sure you have Docker (or Docker Desktop) running.
2. Open your project in **VSCode**.
3. Reopen in Container

   - Press `F1` (or `Ctrl+Shift+P` / `Cmd+Shift+P` on macOS)
   - Run: **Dev Containers: Reopen in Container**
     VS Code will:

     - Build your Dockerfile using `.devcontainer/devcontainer.json`
     - Start a container with your code mounted in `/app`
     - Install recommended extensions inside the container

4. Launch the app with `./entrypoint.sh`.

In devcontainer the python instance is not project-based (`.venv`) because there is an issue with hosted instance. The python used is created by Dockerfile located in **/usr/local/bin/python3.12**.

## Configure Environment Variables

To properly run the project some environment variables need to be defined in file `.env`.
See [.env.example](.env.example) as a reference.

| Name                      | Description                                          | Default Value          |
| ------------------------- | ---------------------------------------------------- | ---------------------- |
| `AZURE_OPENAI_API_KEY`    | Azure OpenAI Key                                     | N.A                    |
| `AZURE_OPENAI_ENDPOINT`   | Azure OpenAi Endpoint                                | N.A                    |
| `AZURE_OPENAI_VERSION`    | Azure OpenAI Version                                 | 2025-03-01-preview     |
| `AZURE_OPENAI_DEPLOYMENT` | Azure OpenAI Deployment name                         | gpt-4o                 |
| `AZURE_OPENAI_EMBEDDINGS` | Azure OpenAI Embeddings model name                   | text-embedding-3-small |
| `POSTGRES_HOST`           | Postgres host server                                 | postgres               |
| `POSTGRES_PORT`           | Postgres port                                        | 5432                   |
| `POSTGRES_DB`             | Postgres database                                    | chatdb                 |
| `POSTGRES_USER`           | Postgres user                                        | chatuser               |
| `POSTGRES_PASSWORD`       | Postgres password                                    | chatpass               |
| `DEBUG`                   | If true `DEBUG` log level is used. Otherwise, `INFO` | true                   |

## API Documentation

To see the API documentation navigate to [http://localhost:8001/docs](http://localhost:8001/docs).
