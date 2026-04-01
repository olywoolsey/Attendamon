FROM ghcr.io/astral-sh/uv:python3.14-alpine

WORKDIR /app

# Enable bytecode compilation and ensure the virtualenv is used
ENV UV_COMPILE_BYTECODE=1
ENV PATH="/app/.venv/bin:$PATH"

# Copy locks first for layer caching
COPY pyproject.toml uv.lock ./

# Install dependencies
RUN uv sync --frozen --no-install-project --no-dev

# Copy the rest of the application code
COPY . .

# Install the project itself
RUN uv sync --frozen --no-dev

EXPOSE 8080

# Default command (Compose will override this during dev)
CMD ["fastapi", "run", "main.py", "--port", "8080", "--host", "0.0.0.0"]