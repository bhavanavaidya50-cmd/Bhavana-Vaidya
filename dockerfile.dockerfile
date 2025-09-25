FROM python:3.9-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

RUN mkdir -p data cache

EXPOSE 8501
EXPOSE 8000

# Health check
HEALTHCHECK --interval=30s --timeout=30s --start-period=5s --retries=3 \
    CMD curl -f http://localhost:8000/health || exit 1

# Command to run both backend and frontend (using a script would be better in production)
CMD ["sh", "-c", "python backend.py & streamlit run app.py --server.port=8501 --server.address=0.0.0.0"]