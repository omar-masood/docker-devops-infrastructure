# Module 2: Building your Own (Dockerfile)

## 1. What is a Dockerfile?
A **Dockerfile** is a text file that contains all the commands a user could call on the command line to assemble an image. It's essentially a list of instructions for Docker to follow.

## 2. The Golden Rule: Layer Caching
Docker builds images in **layers**. Each instruction (`FROM`, `COPY`, `RUN`) creates a new layer.
- If you don't change a layer (e.g., your `requirements.txt` stays the same), Docker will **reuse** the cache.
- This is why we copy `requirements.txt` **before** the rest of the code!

## 3. Key Instructions
| Instruction | What it does |
| :--- | :--- |
| `FROM` | Sets the Base Image (e.g., `python:3.11-slim`) |
| `WORKDIR` | Sets the working directory inside the container |
| `COPY` | Copies files from your local machine to the container |
| `RUN` | Executes commands **during** the build (e.g., `pip install`) |
| `EXPOSE` | Informs Docker that the container listens on specified ports |
| `CMD` | Provides defaults for an executing container (The final command) |

## 4. Multi-Stage Builds (The "Mid-Level" Secret)
Why have a huge image full of compilers and build tools when you only need the final app to run?
- **Stage 1 (Builder)**: Compile the app, install all build dependencies.
- **Stage 2 (Runner)**: Copy only the final app/binaries from Stage 1 into a tiny production image.
- **Result**: Smaller image, faster pulls, better security.
