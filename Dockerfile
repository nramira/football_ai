FROM python:3.12-slim

# Install system dependencies
RUN apt-get update && apt-get install -y \
    ffmpeg \
    libgl1-mesa-glx \
    libglib2.0-0 \
    libsm6 \
    libxext6 \
    libxrender-dev \
    libgomp1 \
    && rm -rf /var/lib/apt/lists/*

# Set working directory
WORKDIR /app

# Copy dependency files
COPY pyproject.toml ./
COPY .python-version ./

# Install uv for faster dependency management
RUN pip install uv

# Install dependencies
RUN uv pip install --system -e .

# Copy source code
COPY src/ ./src/
COPY configs/ ./configs/

# Create data directories
RUN mkdir -p data/matches data/models data/videos data/clips

# Expose ports for FastAPI and MLflow
EXPOSE 8000 5000

# Default command
CMD ["python", "-m", "src.main"]
