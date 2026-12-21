FROM python:3.12-slim
WORKDIR /app
COPY skill_lint.py /app/
ENTRYPOINT ["python3", "/app/skill_lint.py", "mcp"]
