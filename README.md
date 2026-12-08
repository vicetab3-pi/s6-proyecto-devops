# Catálogo Documental Local - Proyecto DevOps (S6)

Solución web contenerizada compuesta por un servicio **Frontend (`Nginx:alpine`)** y una **API REST (`Python Flask`)** para consultar un catálogo simulado de documentos administrativos, filtrar por categoría y verificar el estado del servicio de forma reproducible en local.

## Arquitectura y Flujo de Comunicación
`Navegador (http://localhost:8080)` → `frontend (Nginx:80)` → `api (Flask:5000 en red interna doc_net)`

- **Frontend:** Expone el puerto `8080:80` y actúa como proxy inverso hacia `http://api:5000`.
- **API:** Expone `/health` y `/api/documentos` únicamente dentro de la red interna `doc_net` (sin publicar el puerto 5000 al host).

## Estructura del Repositorio
- `frontend/`: Interfaz web (`src/index.html`) y `Dockerfile`.
- `api/`: Servicio Flask (`src/app.py`), pruebas (`tests/test_app.py`) y `Dockerfile`.
- `config/`: Configuración de proxy inverso (`nginx.conf`).
- `.github/workflows/ci-pipeline.yml`: Pipeline de CI con validación, build, pruebas y deploy simulado.
- `compose.yaml`: Definición declarativa de servicios, redes, healthchecks y variables.
- `.env.example` / `.gitignore`: Plantilla de variables sin secretos y exclusión de `.env`.
- `evidencias/`: Capturas y registros del funcionamiento local.

## Requisitos Previos
- Git y cuenta en GitHub
- Docker Desktop con Docker Compose habilitado

## Instalación y Ejecución Local
1. Clonar el repositorio y entrar al directorio:
   ```bash
   git clone [https://github.com/vicetab3-pi/s6-proyecto-devops.git](https://github.com/vicetab3-pi/s6-proyecto-devops.git)
   cd s6-proyecto-devops
