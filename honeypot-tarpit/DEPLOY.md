# Local deploy
docker compose up --build -d
docker compose ps
curl http://127.0.0.1:8080/robots.txt
pytest -q
No home port-forward.
