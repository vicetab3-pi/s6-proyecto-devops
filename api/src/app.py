import os
from flask import Flask, jsonify, request

app = Flask(__name__)

DOCUMENTOS_SIMULADOS = [
    {
        "id": "DOC-001",
        "titulo": "Procedimiento de Gestión Documental v3.2",
        "categoria": "Normativa",
        "version": "3.2",
        "actualizado": "2026-11-15",
        "estado": "Vigente"
    },
    {
        "id": "DOC-002",
        "titulo": "Matriz de Control de Correspondencia Interna",
        "categoria": "Operaciones",
        "version": "1.8",
        "actualizado": "2026-11-20",
        "estado": "Vigente"
    },
    {
        "id": "DOC-003",
        "titulo": "Guía de Archivo y Retención de Expedientes",
        "categoria": "Cumplimiento",
        "version": "2.1",
        "actualizado": "2026-10-30",
        "estado": "Vigente"
    },
    {
        "id": "DOC-004",
        "titulo": "Plantilla Oficial de Memorándum Administrativo",
        "categoria": "Plantillas",
        "version": "4.0",
        "actualizado": "2026-12-01",
        "estado": "Vigente"
    }
]


@app.get("/health")
def health():
    return jsonify({
        "status": "ok",
        "service": "api-catalogo-documental",
        "environment": os.getenv("APP_ENV", "local")
    }), 200


@app.get("/api/documentos")
def listar_documentos():
    categoria = request.args.get("categoria", "").strip()
    if categoria:
        filtrados = [
            d for d in DOCUMENTOS_SIMULADOS
            if d["categoria"].lower() == categoria.lower()
        ]
        return jsonify({
            "total": len(filtrados),
            "filtro_categoria": categoria,
            "documentos": filtrados
        }), 200

    categorias = sorted({d["categoria"] for d in DOCUMENTOS_SIMULADOS})
    return jsonify({
        "total": len(DOCUMENTOS_SIMULADOS),
        "categorias": categorias,
        "documentos": DOCUMENTOS_SIMULADOS
    }), 200


if __name__ == "__main__":
    port = int(os.getenv("API_PORT", "5000"))
    app.run(host="0.0.0.0", port=port)
