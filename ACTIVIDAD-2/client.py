import requests

url = "http://127.0.0.1:5000/command"

payload ={
  "client_id": "client_1",
  "type": "speed",
  "value": 50
}



response = requests.post(url, json=payload)

print("Respuesta del servidor:", response.json())

# Ver el estado actual del dispositivo
status = requests.get("http://127.0.0.1:5000/status")
print("Estado actual:", status.json())
