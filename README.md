# Daily Task App

A small Python (Flask) web app that greets you and lets you add and remove daily tasks. It runs inside Docker, and tasks are saved in a `data` folder so they are not lost when the container restarts.

## Features

- Simple page with a hello message and today's date
- Add a task
- Mark a task as done (removes it)
- Tasks saved to `data/tasks.json`
- Runs in Docker on an Ubuntu server

## Project structure

```
task-app/
├── app.py
├── requirements.txt
├── Dockerfile
├── .dockerignore
├── .gitignore
├── README.md
└── data/
```

## Requirements

- Ubuntu server with Docker installed
- Port 5000 open in the firewall (and in the security group, if on a cloud server)

## How to run

1. Go into the project folder:
   ```bash
   cd task-app
   ```

2. Build the image:
   ```bash
   docker build -t task-app .
   ```

3. Start the container:
   ```bash
   docker run -d -p 5000:5000 -v $(pwd)/data:/app/data --name task-app task-app
   ```

4. Open in a browser:
   ```
   http://your-server-ip:5000
   ```

## Useful commands

```bash
docker ps                 # check it is running
docker logs task-app      # view logs
docker stop task-app      # stop the app
docker rm task-app        # remove the container
```

After changing `app.py`, stop and remove the container, then build and run again.

## Run without Docker (optional)

```bash
pip install -r requirements.txt
python app.py
```

Then open `http://localhost:5000`.

## Notes

- There is no login, so anyone with the link can edit the tasks. Close the port when you are not using it.
- `data/tasks.json` is ignored by git so your personal tasks are not pushed to GitHub.

## Built with

- Python 3.12
- Flask
- Docker
