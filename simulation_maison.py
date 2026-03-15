import asyncio
import socketio
import requests

URL = "http://localhost:5000/api/"

sio = socketio.AsyncClient()

@sio.on('alerte')
async def on_reponse(data):
    print(f"Serveur : {data}")
    await sio.disconnect()
    
async def main():
    await sio.connect('http://localhost:5000')



    nouvel_incident = {"zone": "Salon", "heure": "12:00"}
    reponse_post = requests.post(URL + 'alerte', json=nouvel_incident)
    print(f"Reponse du serveur (POST):", reponse_post.json())


    await sio.emit('declencher_alarme', "Un mouvement a ete detecte")
    await sio.wait()

    reponse_get = requests.get(URL + 'historique')
    if reponse_get.status_code == 200:
        print("Donnees recues (GET):", reponse_get.json())

if __name__ == "__main__":
    asyncio.run(main())
