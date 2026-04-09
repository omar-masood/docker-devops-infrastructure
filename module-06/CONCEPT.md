# Module 6: Shipping & Cleanup (Image Registry and System Health)

## 1. Image Tagging (Versioning)
In production, you **never** use the `latest` tag because it changes!
- `my-app:v1.0` (Recommended)
- `my-app:v1.0.1` (Recommended)
- `my-app:latest` (Avoid!)

## 2. Docker Registry (Docker Hub)
To share your image with the world (or your deployment server), you must **Push** it to a Registry.
- **Login**: `docker login`
- **Tag for the Registry**: `docker tag my-app:v1.0 <your_username>/my-app:v1.0`
- **Push**: `docker push <your_username>/my-app:v1.0`

## 3. System Cleanup (The "Prune")
Docker can eat up your disk space quickly!
- **`docker system prune`**: Removes ALL unused containers, networks, and images (except the tagged ones).
- **`docker system df`**: Shows how much space Docker is using.
- **`docker image prune -a`**: Removes all unused images.

---

## 4. Final DevOps Troubleshooting Checklist
1.  **Look for error messages**: `docker logs <id>`
2.  **Verify the bridge**: `docker network ls` & `docker inspect <id>`
3.  **Check for zombies**: `docker ps -a` (stopped containers can block ports).
4.  **Restart if needed**: `docker restart <id>`
