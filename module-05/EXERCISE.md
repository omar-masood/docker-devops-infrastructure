# Module 5 Exercise: Docker Compose

Now, let's spin up two services with a single command!

### 1. Build and Start the Services
Navigate to the `module-05/` directory:
```bash
cd /Users/omarmasood/docker-devops-infrastructure/module-05
```

Now, let's start the stack:
```bash
docker-compose up -d
```
Docker will build the custom `api` image and pull the `redis` image automatically.

### 2. Verify everything is Up
It should show two containers:
```bash
docker-compose ps
```

### 3. Check the Logs
See what's happening in both containers at once:
```bash
docker-compose logs -f
```

### 4. Test the Networking
Open your browser: [http://localhost:8000/env](http://localhost:8000/env)
You should see `"DB_HOST": "redis"`. This is the power of Docker Compose networking!

---

### Challenge (Scaling)
Try scaling up your API to 3 instances:
```bash
docker-compose up -d --scale api=3
```
Now, check `docker-compose ps` again. Note: Since we mapped a **fixed port** (8000), this might fail or conflict. In a real mid-level setup, we'd use a Load Balancer like Nginx or Traefik here.

### Cleanup
To stop AND delete everything (containers, networks):
```bash
docker-compose down
```
Check if anything is left: `docker ps`
(It should be totally gone).
