# Module 2 Exercise: Building and Tagging

In this exercise, you'll build your own image from our simple Python app.

### 1. Change your Directory
Go into the `app/` folder where our `Dockerfile` is:
```bash
cd /Users/omarmasood/docker-devops-infrastructure/app
```

### 2. Build the Image
Build the image and give it a **tag** (a friendly name):
```bash
docker build -t my-python-app:v1.0 .
```
**Flags explained:**
- `-t my-python-app:v1.0`: **Tag** (image name:version).
- `.`: The **Build Context** (tells Docker to look for the `Dockerfile` in the current folder).

### 3. Verify it's Built
You should see your new image in the list:
```bash
docker images
```

### 4. Run your New App!
Let's run our app on port `8001` (to avoid conflicting with another port you might be using):
```bash
docker run -d -p 8001:8000 --name my-running-app my-python-app:v1.0
```

### 5. Test it!
Open your browser and go to:
[http://localhost:8001](http://localhost:8001)

You should see: `"Welcome to the Docker DevOps Infrastructure!"`.

---

### Challenge (Check Logs)
See what's happening inside the container in real-time:
```bash
docker logs -f my-running-app
```
(Press `Ctrl+C` to stop watching the logs).
