# Module 3: Persistence & Config (Volumes vs Bind Mounts)

## 1. Environment Variables (Runtime Settings)
Variables let you change the behavior of your app **without** rebuilding the image.
- `docker run -e MY_VAR=val ...`
- This is where you pass **Secrets** (API keys) and **Configs** (Database hostnames).

## 2. Persistence (Storage)
By default, data inside a container is **Volatile**. If you delete the container, your data is gone. Docker offers two ways to fix this:

### 2a. Docker Volumes (The "Internal" Way)
- Managed by Docker (stored in `/var/lib/docker/volumes`).
- Safe from deletion: They stay even after the container is removed.
- **Best for databases.**

### 2b. Bind Mounts (The "External" Way)
- Mounts a **specific folder on your laptop** into the container.
- Great for development: You can edit code on your laptop and see it update *inside* the container instantly.
- **Best for development.**

---

## 3. Key Commands
| Command | What it does |
| :--- | :--- |
| `docker run -e VAR=val` | Sets an environment variable |
| `docker volume create my-data` | Explicitly creates a volume |
| `docker run -v my-data:/data` | Mounts a VOLUME |
| `docker run -v $(pwd):/app` | Mounts a BIND MOUNT (current directory) |
