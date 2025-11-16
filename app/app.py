from flask import Flask, jsonify
from pymongo import MongoClient
from datetime import datetime
import random

app = Flask(__name__)

# Nombres de los 3 nodos de Mongo tal como están en tu docker-compose
MONGO_NODES = ["mongoo1", "mongoo2", "mongoo3"]

def get_db_for_node(node_name: str):
    """
    Devuelve una conexión a la base de datos en el nodo indicado.
    """
    client = MongoClient(
        f"mongodb://{node_name}:27017/",
        serverSelectionTimeoutMS=2000  # 2 segundos de espera
    )
    return client.scalability_lab, node_name  # BD "scalability_lab"

@app.route("/")
def home():
    return """
    <html>
    <head>
        <title>Aplicación Escalable</title>
        <link rel="stylesheet"
              href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.0/dist/css/bootstrap.min.css">
        <style>
            body {
                background: #f5f5f5;
            }
            .card {
                border-radius: 12px;
            }
        </style>
    </head>
    <body>
        <div class="container d-flex justify-content-center align-items-center" style="height: 100vh;">
            <div class="card shadow p-4" style="max-width: 550px;">
                <h2 class="text-center">Simulación de Sistema Escalable</h2>
                <p class="text-center mt-3">
                    🚀 Práctica de escalabilidad con Docker, Nginx y MongoDB.
                </p>

                <div class="text-center mt-3">
                    <a href="/status" class="btn btn-primary btn-sm m-1">
                        Ver estado de los nodos
                    </a>
                    <a href="/request" class="btn btn-dark btn-sm m-1">
                        Generar petición (/request)
                    </a>
                    <a href="/stats" class="btn btn-secondary btn-sm m-1">
                        Ver estadísticas (/stats)
                    </a>
                </div>
            </div>
        </div>
    </body>
    </html>
    """

@app.route("/status")
def status():
    """
    Comprueba cada nodo Mongo y devuelve si responde al ping.
    """
    nodos = []
    for node in MONGO_NODES:
        try:
            db, _ = get_db_for_node(node)
            db.command("ping")
            nodos.append({"nodo": node, "ok": True, "detalle": "ping ok"})
        except Exception as e:
            nodos.append({"nodo": node, "ok": False, "detalle": str(e)})

    todos_ok = all(n["ok"] for n in nodos)

    return jsonify({
        "sistema_operativo": todos_ok,
        "descripcion": "Estado de los nodos de base de datos",
        "nodos": nodos
    })

@app.route("/request")
def register_request():
    """
    Registra una petición en UNO de los 3 nodos (elegido al azar).
    Devuelve info similar a la captura de tu amigo, pero con otro texto/campos.
    """
    try:
        # Elegimos un nodo aleatorio
        target_node = random.choice(MONGO_NODES)
        db, node_name = get_db_for_node(target_node)

        coll = db.requests

        now = datetime.utcnow()

        doc = {
            "mensaje": "Petición registrada en el sistema",
            "nodo": node_name,
            "timestamp": now
        }

        result = coll.insert_one(doc)

        return jsonify({
            "id_registro": str(result.inserted_id),
            "mensaje": "Petición registrada correctamente",
            "nodo_mongo": node_name,
            "fecha_utc": now.isoformat() + "Z"
        })
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route("/stats")
def stats():
    """
    Recorre los TRES nodos y cuenta cuántos documentos hay en la colección
    'requests' de cada uno. Esto te da las estadísticas por nodo.
    """
    stats_por_nodo = {}
    total = 0

    for node in MONGO_NODES:
        try:
            db, node_name = get_db_for_node(node)
            coll = db.requests
            count = coll.count_documents({})
            stats_por_nodo[node_name] = count
            total += count
        except Exception as e:
            stats_por_nodo[node] = f"error: {e}"

    return jsonify({
        "peticiones_por_nodo": stats_por_nodo,
        "total_peticiones_registradas": total,
        "n_nodos_considerados": len(MONGO_NODES)
    })

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)