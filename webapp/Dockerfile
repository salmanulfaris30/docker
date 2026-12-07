
# 1. Base image
FROM python:3.12.1-slim

# 2. Environment variables
ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

# 3. Working directory
WORKDIR /app

# 4. Install dependencies (as root)
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# 5. Create non-root user and group
RUN groupadd -r appuser && \
    useradd -r -g appuser appuser

# 6. Copy application code with ownership
COPY --chown=appuser:appuser . .

# 7. Switch to non-root user
USER appuser

# 8. Expose Flask port
EXPOSE 5000

# 9. Run application
CMD ["python", "app.py"]

