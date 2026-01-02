# 🐳 Docker Guide for SmartServe

Complete guide to running SmartServe using Docker.

## Prerequisites

- Docker installed ([Download Docker](https://www.docker.com/products/docker-desktop))
- Docker Compose (included with Docker Desktop)

---

## 🚀 Quick Start with Docker

### Option 1: Using Docker Compose (Recommended)

**Step 1: Build and run**
```bash
docker-compose up --build
```

**Step 2: Access the app**
Open your browser to: `http://localhost:8501`

**Stop the container:**
```bash
docker-compose down
```

**Run in background:**
```bash
docker-compose up -d
```

**View logs:**
```bash
docker-compose logs -f
```

---

### Option 2: Using Docker Commands

**Step 1: Build the image**
```bash
docker build -t smartserve:latest .
```

**Step 2: Generate data and train model (first time only)**
```bash
# Generate data
docker run --rm -v ${PWD}/data:/app/data smartserve:latest python scripts/generate_synthetic_data.py

# Train model
docker run --rm -v ${PWD}/data:/app/data -v ${PWD}/artifacts:/app/artifacts smartserve:latest python -m src.train
```

**Step 3: Run the container**
```bash
docker run -d \
  --name smartserve-app \
  -p 8501:8501 \
  -v ${PWD}/data:/app/data \
  -v ${PWD}/artifacts:/app/artifacts \
  smartserve:latest
```

**Access the app:**
Open browser to: `http://localhost:8501`

**Stop the container:**
```bash
docker stop smartserve-app
docker rm smartserve-app
```

---

## 📋 Detailed Instructions

### Method 1: Docker Compose (Easiest)

#### First Time Setup

1. **Ensure data and model exist locally:**
   ```bash
   # Generate data (if not exists)
   python scripts/generate_synthetic_data.py
   
   # Train model (if not exists)
   python -m src.train
   ```

2. **Build and start:**
   ```bash
   docker-compose up --build
   ```

3. **Access app:**
   - Open `http://localhost:8501` in your browser

#### Daily Usage

```bash
# Start
docker-compose up -d

# Stop
docker-compose down

# Restart
docker-compose restart

# View logs
docker-compose logs -f smartserve
```

---

### Method 2: Docker Commands

#### Build Image

```bash
docker build -t smartserve:latest .
```

#### Prepare Data and Model

**Option A: Generate inside container (recommended for first run)**
```bash
# Generate data
docker run --rm \
  -v ${PWD}/data:/app/data \
  smartserve:latest \
  python scripts/generate_synthetic_data.py

# Train model
docker run --rm \
  -v ${PWD}/data:/app/data \
  -v ${PWD}/artifacts:/app/artifacts \
  smartserve:latest \
  python -m src.train
```

**Option B: Use existing local data**
If you already have `data/restaurant_revenue.csv` and `artifacts/model.pkl` locally, skip the above steps.

#### Run Container

```bash
docker run -d \
  --name smartserve-app \
  -p 8501:8501 \
  -v ${PWD}/data:/app/data \
  -v ${PWD}/artifacts:/app/artifacts \
  --restart unless-stopped \
  smartserve:latest
```

#### Manage Container

```bash
# View logs
docker logs -f smartserve-app

# Stop container
docker stop smartserve-app

# Start container
docker start smartserve-app

# Remove container
docker rm smartserve-app

# Remove image
docker rmi smartserve:latest
```

---

## 🔧 Advanced Configuration

### Auto-generate Data and Train on Build

Edit `Dockerfile` and uncomment these lines:
```dockerfile
RUN python scripts/generate_synthetic_data.py
RUN python -m src.train
```

Then rebuild:
```bash
docker-compose build --no-cache
```

### Change Port

Edit `docker-compose.yml`:
```yaml
ports:
  - "8502:8501"  # Change 8502 to your preferred port
```

Or with Docker command:
```bash
docker run -d -p 8502:8501 --name smartserve-app smartserve:latest
```

### Environment Variables

Add to `docker-compose.yml`:
```yaml
environment:
  - PYTHONUNBUFFERED=1
  - STREAMLIT_SERVER_PORT=8501
```

### Resource Limits

Add to `docker-compose.yml`:
```yaml
deploy:
  resources:
    limits:
      cpus: '2'
      memory: 2G
    reservations:
      cpus: '1'
      memory: 1G
```

---

## 🐛 Troubleshooting

### Issue: "Model not found" error

**Solution:** Ensure model is trained before running container:
```bash
# Train model locally first
python -m src.train

# Or train inside container
docker run --rm -v ${PWD}/data:/app/data -v ${PWD}/artifacts:/app/artifacts smartserve:latest python -m src.train
```

### Issue: Port already in use

**Solution:** Change the port mapping:
```bash
# In docker-compose.yml, change:
ports:
  - "8502:8501"  # Use different host port
```

### Issue: Container exits immediately

**Solution:** Check logs:
```bash
docker logs smartserve-app
```

Common causes:
- Missing model file
- Missing data file
- Port conflict

### Issue: Permission denied

**Solution (Linux/Mac):**
```bash
sudo chown -R $USER:$USER data/ artifacts/
```

### Issue: Build fails

**Solution:**
```bash
# Clean build
docker-compose build --no-cache

# Or remove old images
docker system prune -a
```

---

## 📊 Verify Installation

### Check if container is running:
```bash
docker ps
```

You should see `smartserve-app` in the list.

### Check container logs:
```bash
docker logs smartserve-app
```

### Test the app:
```bash
curl http://localhost:8501
```

Or open in browser: `http://localhost:8501`

---

## 🔄 Update Workflow

### When code changes:

1. **Rebuild image:**
   ```bash
   docker-compose build
   ```

2. **Restart container:**
   ```bash
   docker-compose up -d
   ```

### When model needs retraining:

```bash
# Train new model
python -m src.train

# Restart container to load new model
docker-compose restart
```

---

## 📝 Docker Commands Cheat Sheet

```bash
# Build
docker build -t smartserve:latest .

# Run
docker run -d -p 8501:8501 --name smartserve-app smartserve:latest

# Stop
docker stop smartserve-app

# Start
docker start smartserve-app

# Remove
docker rm smartserve-app

# View logs
docker logs -f smartserve-app

# Execute command in container
docker exec -it smartserve-app bash

# List containers
docker ps -a

# List images
docker images

# Clean up
docker system prune -a
```

---

## 🎯 Production Deployment

For production, consider:

1. **Use specific image tags:**
   ```bash
   docker build -t smartserve:v1.0.0 .
   ```

2. **Add health checks** (already included)

3. **Use environment variables** for configuration

4. **Set up reverse proxy** (nginx, traefik)

5. **Enable HTTPS** with SSL certificates

6. **Use Docker secrets** for sensitive data

---

## ✅ Quick Checklist

- [ ] Docker installed
- [ ] Data generated (`data/restaurant_revenue.csv`)
- [ ] Model trained (`artifacts/model.pkl`)
- [ ] Image built (`docker build` or `docker-compose build`)
- [ ] Container running (`docker ps`)
- [ ] App accessible (`http://localhost:8501`)

---

**You're all set! 🎉**

For more help, see `README.md` or check Docker logs: `docker logs smartserve-app`

