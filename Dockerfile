FROM agrigorev/zoomcamp-model:2025

WORKDIR /code

# Copy the app and model files
COPY app.py .
COPY pipeline_v1.bin .

# Install Python dependencies
RUN pip install --no-cache-dir fastapi uvicorn scikit-learn

# Expose port 8000
EXPOSE 8000

# Run the FastAPI app
CMD ["uvicorn", "app:app", "--host", "0.0.0.0", "--port", "8000"]
