# Module 6 Exercise: Tagging, Shipping, and Final Cleanup

Let's finish the lab by shipping our image and cleaning up your host.

### 1. Tag for a Registry
If you have a Docker Hub account, you would replace `<your_username>` with your actual username.
```bash
docker tag my-python-app:v1.0 <your_username>/my-python-app:v1.0
```

### 2. Login and Push
This is how you would send the image to a registry. (You don't have to do this now if you don't have an account).
```bash
docker login
docker push <your_username>/my-python-app:v1.0
```

---

### 3. Check System Disk Space
See if Docker is eating your laptop's memory:
```bash
docker system df
```

### 4. Final System Cleanup (The "Big Clean")
Let's remove every container and image you created today, and every network that's not being used. **Wait!** Only do this if you are sure you want to clean up everything.

```bash
docker system prune -a --volumes
```
**Flags explained:**
- `-a`: Removes all images, not just "dangling" ones.
- `--volumes`: Removes all unused volumes too.

---

### Congratulations!
You've completed the **Docker DevOps Infrastructure Lab**. You now have the skills of a junior to mid-level DevOps engineer in:
- Building with Dockerfiles (Multi-stage)
- Volumes and Bind Mounts
- Networking and Port Mapping
- Multi-container Orchestration (Docker Compose)
- Operations and Troubleshooting
