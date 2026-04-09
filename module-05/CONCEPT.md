# Module 5: Multi-Container Orchestration (Docker Compose)

## 1. Why Docker Compose?
Building, pulling, and linking 10 containers manually is a nightmare. **Docker Compose** is a tool for defining and running multi-container Docker applications.
- You use a single **YAML** file to configure all services.
- One command (`docker-compose up`) starts everything.
- It handles networking automatically.

## 2. Shared Networking
By default, Docker Compose creates a single **private** network for your app.
- Each service can reach another by its **Service Name** (not IP).
- For example, if your DB service is named `db`, your app can connect to `postgresql://db:5432` without knowing the IP.

## 3. Restart Policies
What if your app crashes?
- `no`: Does not restart (default).
- `always`: Always restarts.
- `on-failure`: Restarts only if the container exits with a non-zero exit code.
- `unless-stopped`: Restarts until the container is stopped by you.

---

## 4. Key Commands
| Command | What it does |
| :--- | :--- |
| `docker-compose up` | Starts all services in the foreground |
| `docker-compose up -d` | Starts all services in the background |
| `docker-compose down` | Stops and **removes** all containers and networks |
| `docker-compose logs -f` | Shows logs for ALL services at once |
| `docker-compose ps` | Shows status of all services in the current project |
