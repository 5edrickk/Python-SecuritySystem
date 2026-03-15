# 🏠 Home Surveillance System

> Simulation of a home alarm system combining a REST API and real-time communication via WebSocket.

---

## 📋 Description

This project simulates a residential surveillance system made up of two Python scripts that communicate with each other over the local network.

The **server** (`serveur_alarme.py`) exposes a REST API to manage the incident history and uses WebSocket (Socket.IO) to send real-time alerts. The **client** (`simulation_maison.py`) acts as the connected home: it reports incidents via HTTP and receives alert confirmations instantly via WebSocket.

This project was built as part of the **Connected Objects Development** course (Session 4, Cégep) and illustrates the differences in usage between REST and WebSocket in an IoT context.

---

## 🏗️ Architecture

```
┌─────────────────────────────┐         ┌──────────────────────────────┐
│    simulation_maison.py     │         │      serveur_alarme.py       │
│        (Client)             │         │         (Server)             │
│                             │         │                              │
│  POST /api/alerte ─────────────────►  │  Adds the incident           │
│                             │         │                              │
│  GET  /api/historique ──────────────► │  Returns the list            │
│                             │         │                              │
│  emit('declencher_alarme') ────────►  │  Receives the event          │
│                             │         │                              │
│  on('alerte') ◄────────────────────── │  emit('alerte', ...)         │
└─────────────────────────────┘         └──────────────────────────────┘
         WebSocket (Socket.IO) + HTTP REST on localhost:5000
```

---

## 📁 Project Structure

```
systeme_surveillance/
├── serveur_alarme.py       # Flask + Socket.IO server
├── simulation_maison.py    # Client simulating the home
├── requirements.txt        # Python dependencies
├── .gitignore              # Files to ignore by Git
└── README.md               # This file
```

---

## ⚙️ Prerequisites

- Python **3.10+**
- pip

---

## 🚀 Installation

### 1. Clone the repository

```bash
git clone https://github.com/your-user/systeme-surveillance.git
cd systeme-surveillance
```

### 2. Create a virtual environment (recommended)

```bash
# Create the environment
python -m venv venv

# Activate — Windows
venv\Scripts\activate

# Activate — Mac/Linux
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

---

## ▶️ Usage

You need **two terminals** open simultaneously.

### Terminal 1 — Start the server

```bash
python serveur_alarme.py
```

You should see:
```
Le serveur REST et SocketIO est demarre sur le port 5000
```

### Terminal 2 — Run the simulation

```bash
python simulation_maison.py
```

Expected output:
```
Reponse du serveur (POST): {'message': 'Incident ajoute avec succes'}
Serveur : Alerte envoye
Donnees recues (GET): [{'heure': '12:00', 'zone': 'Salon'}]
```

---

## 🔌 REST API

Base URL: `http://localhost:5000/api`

| Method | Route         | Description                      | Body (JSON)                             |
|--------|---------------|----------------------------------|-----------------------------------------|
| `POST` | `/alerte`     | Add an incident to the history   | `{ "zone": "Salon", "heure": "12:00" }` |
| `GET`  | `/historique` | Retrieve all incidents           | —                                       |

### POST Example

```bash
curl -X POST http://localhost:5000/api/alerte \
     -H "Content-Type: application/json" \
     -d '{"zone": "Kitchen", "heure": "14:30"}'
```

Response:
```json
{ "message": "Incident ajoute avec succes" }
```

### GET Example

```bash
curl http://localhost:5000/api/historique
```

Response:
```json
[
  { "zone": "Salon", "heure": "12:00" },
  { "zone": "Kitchen", "heure": "14:30" }
]
```

---

## ⚡ WebSocket Events

| Event               | Direction        | Data                 | Description                            |
|---------------------|------------------|----------------------|----------------------------------------|
| `declencher_alarme` | Client → Server  | `string` (message)   | Reports a detected movement            |
| `alerte`            | Server → Client  | `string` (response)  | Confirmation that the alert was sent   |

---

## 📦 Dependencies

| Package            | Role                                        |
|--------------------|---------------------------------------------|
| `flask`            | Web server and REST API                     |
| `flask-socketio`   | Server-side WebSocket support               |
| `python-socketio`  | Async WebSocket client                      |
| `requests`         | HTTP requests on the client side            |
| `aiohttp`          | Async transport for python-socketio         |

---

## ⚠️ Known Limitations

- The incident history is **stored in memory** — all data is lost when the server restarts.
- No **authentication** is implemented — the API is accessible to anyone who knows the URL.
- Designed for **local use only** (`localhost`).

---

## 💡 Possible Improvements

- [ ] Persist the history in a database (SQLite, PostgreSQL)
- [ ] Add API key authentication
- [ ] Add rate limiting to protect the server
- [ ] Validate the JSON schema of incoming requests
- [ ] Deploy on a VPS for real remote access

---

## 📄 License

Educational project — free to use for learning purposes.
