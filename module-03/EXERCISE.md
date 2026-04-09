# Module 3 Exercise: Envs, Volumes, and Mounts

Let's test our app's ability to handle dynamic config and persistent storage.

### 1. Run with Environment Variables
Start a new container and pass a custom user name:
```bash
docker run -d -p 8002:8000 \
  --name app-with-env \
  -e USER_NAME="Hero" \
  -e APP_ENVIRONMENT="Development" \
  my-python-app:v1.0
```

Check the result: [http://localhost:8002/env](http://localhost:8002/env)
You should see `"USER_NAME": "Hero"`.

---

### 2. Run with a Docker Volume (Persistence)
Let's see what happens to our "notes" if the container is deleted.

First, create a volume:
```bash
docker volume create my-app-data
```

Now, run a container using that volume:
```bash
docker run -d -p 8003:8000 \
  --name app-volume-test \
  -v my-app-data:/data \
  my-python-app:v1.0
```

**Step 1:** Write some data to the container:
[http://localhost:8003/write?data=Docker_is_Magic](http://localhost:8003/write?data=Docker_is_Magic)

**Step 2:** Read it back to confirm:
[http://localhost:8003/read](http://localhost:8003/read)

**Step 3:** Delete the container:
```bash
docker stop app-volume-test
docker rm app-volume-test
```

**Step 4:** Start a **new** container with the **same** volume:
```bash
docker run -d -p 8003:8000 \
  --name app-volume-test-2 \
  -v my-app-data:/data \
  my-python-app:v1.0
```

**Step 5:** Check the data again:
[http://localhost:8003/read](http://localhost:8003/read)
It's still there! The container was deleted, but the volume "lives on".

---

### Challenge (Bind Mount)
Edit your `/Users/omarmasood/docker-devops-infrastructure/app/main.py` locally and mount it.
Try this (if you are on Mac/Linux):
```bash
docker run -d -p 8004:8000 \
  --name app-hot-reload \
  -v $(pwd)/app/main.py:/app/main.py \
  my-python-app:v1.0
```
Change the code in your editor, and see if it updates (Note: FastAPI usually needs `--reload` for this, but for now, it's a great concept to learn!).
