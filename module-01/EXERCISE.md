# Module 1 Exercise: Pulling, Running, and Port Mapping

Let's start by getting a pre-built web server (`nginx`) running with a port map.

### 1. Pull an Image
Pull the official `nginx` image from Docker Hub (the "Blueprint"):
```bash
docker pull nginx:latest
```

### 2. Verify the Image
Check to see if it's stored on your machine:
```bash
docker images
```

### 3. Run the Container
Now, let's turn that "blueprint" into a "house" (running instance).
We will name it `my-web-server` and map our local port `8080` to its internal port `80`.

```bash
docker run -d -p 8080:80 --name my-web-server nginx
```
**Flags explained:**
- `-d`: **Detached mode** (runs in the background).
- `-p 8080:80`: **Port mapping** (localhost:8080 -> container:80).
- `--name my-web-server`: Gives the container a friendly name.

### 4. Verify it's Running
It should show up in the list of running containers:
```bash
docker ps
```

### 5. Test it!
Open your browser and go to:
[http://localhost:8080](http://localhost:8080)

You should see the "Welcome to nginx!" page.

---

### Challenge (Cleanup)
When you're done, stop and remove the container:
```bash
docker stop my-web-server
docker rm my-web-server
```
Check `docker ps` again to confirm it's gone.
