# Module 4: Operations & Troubleshooting (Inside the Container)

## 1. Container Logs (The "What happened?")
By default, Docker captures anything your app writes to `stdout` (standard output) and `stderr` (standard error).
- **Command**: `docker logs my-container`
- **Follow**: `docker logs -f my-container` (Watch logs in real-time)

## 2. Docker Exec (The "SSH" into Container)
If you need to enter a running container to check files, debug, or verify the environment:
- **Command**: `docker exec -it my-container /bin/bash`
- `-i`: Interactive
- `-t`: Terminal (TTY)

## 3. Metadata & Health
- **Inspect**: `docker inspect my-container` (Returns a huge JSON with EVERY detail about the container).
- **Stats**: `docker stats` (Live CPU/Memory usage).

---

## 4. Common Troubleshooting Tips
- **Port already in use**: Another container (or your own laptop) is using the same port.
- **Permission Denied**: Docker can't write to a folder in a Bind Mount.
- **App Crash**: Check the logs (`docker logs`) to see the error message.
