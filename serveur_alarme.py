from flask import Flask, jsonify, request
from flask_socketio import SocketIO, emit

app = Flask(__name__)
socketio = SocketIO(app, cors_allowed_origins="*")

historique_incidents = []

@socketio.on('declencher_alarme')
def declencher_alarme(message):
    print(f"ALERTE: {message}")
    emit('alerte', 'Alerte envoye')
    print(f"Envoye: Alerte envoye")

@app.route('/api/historique', methods=['GET'])
def get_incidents():
    return jsonify(historique_incidents)


@app.route('/api/alerte', methods=['POST'])
def ajouter_incident():
    nouvel_incident = request.get_json()
    historique_incidents.append(nouvel_incident)
    return jsonify({"message": "Incident ajoute avec succes"}), 201

if __name__ == "__main__":
    print("Le serveur REST et SocketIO est demarre sur le port 5000")
    socketio.run(app, port=5000)
    app.run(debug=True)
    