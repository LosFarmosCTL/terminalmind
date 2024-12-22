FROM python:3.13-slim
COPY --from=ghcr.io/astral-sh/uv:latest /uv /bin/uv

WORKDIR /app
ADD . /app

RUN uv sync --frozen

CMD [ "uv", "run" "terminalmind"]
