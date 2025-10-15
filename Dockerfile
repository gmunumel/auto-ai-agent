FROM python:3.12-slim

ENV DEBIAN_FRONTEND=noninteractive

# Install system dependencies: X virtual framebuffer + minimal desktop utilities
RUN apt-get update && \
    apt-get install -y --no-install-recommends \
        libpq5 libpq-dev gcc  \
        xvfb fluxbox x11-apps \
        firefox-esr xdotool scrot \
        curl wget git ca-certificates \
    && apt-get clean && rm -rf /var/lib/apt/lists/*

WORKDIR /app

# Copy app code
COPY . /app

# Install uv (from prebuilt image)
COPY --from=ghcr.io/astral-sh/uv:latest /uv /uvx /bin/

RUN chmod +x /app/entrypoint.sh

# Sync dependencies
RUN uv sync --frozen --no-cache

# Force install of uvicorn as CLI
RUN uv pip install --system .

EXPOSE 8001

CMD ["tail", "-f", "/dev/null"]
#CMD ["/app/entrypoint.sh"]