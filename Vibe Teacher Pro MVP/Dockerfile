# Use a lightweight professional Python image
FROM python:3.11-slim

# Set industrial-grade environment standards
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

# Establish the workspace
WORKDIR /app

# Install system dependencies for ChromaDB and Stripe
RUN apt-get update && apt-get install -y \
    build-essential \
    && rm -rf /var/lib/apt/lists/*

# Copy the "Ingredients List" and install dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy the entire Cognitive Architecture into the container
COPY . .

# Expose the port for the Developer Cockpit
EXPOSE 8001

# The execution command for a persistent cloud microservice
CMD ["uvicorn", "main.py:app", "--host", "0.0.0.0", "--port", "8001"]