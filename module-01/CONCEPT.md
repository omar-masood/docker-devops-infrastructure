# Module 1: Images, Containers, and Port Mapping

## 1. What is a Docker Image?
Think of an **Image** as a **Read-Only Blueprint** or a "Snapshotted" operating system that contains everything your app needs:
- The OS (e.g., Linux Ubuntu)
- The dependencies (e.g., Python, Node.js)
- Your app's code

> [!TIP]
> Just like you can't live inside a blueprint, you can't "run" an image. You use it to build something you can run.

## 2. What is a Docker Container?
A **Container** is a **Running Instance** of an image. If the image is the blueprint, the container is the actual house.
- You can have many containers running from the **same** image.
- Containers are isolated: they have their own file system and network, even though they share the host's kernel.

## 3. What is Port Mapping?
Containers are isolated, meaning they have their own "Internal" network. If your web app runs inside a container on port 80, your laptop (the Host) can't see it by default.

**Port Mapping** (`-p host_port:container_port`) creates a bridge:
- `8080:80` means: "When I hit `localhost:8080` on my laptop, send that traffic to port `80` inside the container."

## 4. Key Commands
| Command | What it does |
| :--- | :--- |
| `docker pull <image>` | Downloads an image from Docker Hub |
| `docker images` | Lists all images on your machine |
| `docker run <image>` | Creates and starts a container from an image |
| `docker ps` | Lists all **running** containers |
| `docker ps -a` | Lists **all** containers (even stopped ones) |
| `docker rm <id>` | Deletes a container |
