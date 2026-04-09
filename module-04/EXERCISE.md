# Module 4 Exercise: Troubleshooting and Ops

Let's play "Inside the Box".

### 1. View Logs
Find a container name that's running:
```bash
docker ps
```
Replace `<container-id>` with your actual running container's ID:
```bash
docker logs <container-id>
```
Try writing some data with the browser and seeing it hit the logs in real-time (`-f`).

---

### 2. SSH Into a Container
Let's see the file list inside the container:
```bash
docker exec -it <container-id> ls -la /app
```
Now, let's enter it interactively (like "SSH-ing" into it):
```bash
docker exec -it <container-id> /bin/bash
```
**Inside the container, try this:**
- `ls` (See the app files)
- `env` (See the environment variables)
- `exit` (Return to your laptop)

---

### 3. Resource Usage
How heavy is your app?
```bash
docker stats
```
(Press `Ctrl+C` to quit).

---

### 4. Inspect Metadata
Find the IP address of your container (internal):
```bash
docker inspect <container-id> | grep IPAddress
```
This is useful for networking later.
