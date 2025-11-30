## Prerequisites

Before running this project, ensure you have the following installed:

- **Docker** and **Docker Compose**
- **LM Studio** (for local LLM inference)
- Git (to clone the repository)

## Project Structure

```
project/
├── frontend/          # Vue.js frontend application
├── app.py            # FastAPI backend server
├── requirements.txt  # Python dependencies
├── Dockerfile        # Backend Docker configuration
├── docker-compose.yml
└── data/             # SQLite database storage (created automatically)
```

## Setup Instructions

### 1. Clone the Repository

```bash
git clone <repository-url>
cd <project-directory>
```

### 2. Set Up LM Studio

In order to use sentence completions, you must also run
[LM Studio](https://lmstudio.ai/). To do this:
1. Download LM Studio
2. Inside LM Studio, download a model
3. Load the model in LM Studio
4. Start the server in LM Studio. You should see something like the below:
```text
2024-09-18 16:37:12  [INFO] [LM STUDIO SERVER] Supported endpoints:
2024-09-18 16:37:12  [INFO] [LM STUDIO SERVER] ->	GET  http://localhost:1234/v1/models
2024-09-18 16:37:12  [INFO] [LM STUDIO SERVER] ->	POST http://localhost:1234/v1/chat/completions
2024-09-18 16:37:12  [INFO] [LM STUDIO SERVER] ->	POST http://localhost:1234/v1/completions
2024-09-18 16:37:12  [INFO] [LM STUDIO SERVER] ->	POST http://localhost:1234/v1/embeddings
```

### 3. Configure Docker Networking

The configuration depends on your operating system:

#### For Linux/Mac Users:

The default configuration should work. The `docker-compose.yml` is already configured with:
```yaml
extra_hosts:
  - "localhost:host-gateway"
```

#### For Windows (WSL) Users:

1. Find your Windows host IP from WSL:
```bash
ip route show | grep -i default | awk '{print $3}'
```

2. Update `docker-compose.yml` and replace the `extra_hosts` section:
```yaml
extra_hosts:
  - "localhost:YOUR_WINDOWS_IP"  # e.g., "localhost:172.26.96.1"
```

### 4. Run the Application

```bash
# Start all services
docker-compose up -d

# View logs (optional)
docker-compose logs -f

# Stop services
docker-compose down
```

## Accessing the Application

Once the containers are running:

- **Frontend**: http://localhost:5173
- **Backend API**: http://localhost:8000
- **API Documentation**: http://localhost:8000/docs

## Closing notes

- The Dockerfiles provided in both frontend and backend are *not* production ready. I believe setting this part up is outside the requirements of the assignment
