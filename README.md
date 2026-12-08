# Catálogo Documental Local - Proyecto DevOps (S6)

Solución web contenerizada con Frontend (Nginx:alpine) y API REST (Python Flask), orquestada con Docker Compose y validada con GitHub Actions.

## Ejecución local
```bash
cp .env.example .env
docker compose -f compose.yaml up -d --build
```
