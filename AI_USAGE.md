# AI Usage

## How AI was used

During this work, I used AI to understand the project and improve its documentation. The examples below summarize requests from our conversation; they are not presented as prompts used to write the original application code:

1. "How do I open `localhost:8080`?" — I received instructions to start Docker Compose and open the port in a browser or forward it in VS Code.
2. "Update `ARCHITECTURE.md`." — I asked for documentation of the services, request flow, endpoints, Redis, and persistence.
3. "How can I test GitHub Actions?", "What are the actions doing?", and "What is the publish job doing?" — I asked for explanations of the image builds, Compose validation, and publishing images to GHCR.
4. "What is `app.py` doing?" — I asked for an explanation of the API, its endpoints, and its Redis connection.
5. "Read the assignment and tell me if anything is missing." — I asked for a comparison of the assignment requirements with the project files and documentation.

## AI error or inaccuracy and how it was corrected

- **Issue:** initially suggested working with Docker outside Docker devcontainer, but it broke the script which ran from inside the container and couldn't access port 8080 on hist.
- **How I found it:** The script failed while I ran it.
- **Correction:** I changed the devcontainer to Docker in Docker and the issue got fixed, the AI turned out wrong and the new devcontainer worked out of the box as expected.
