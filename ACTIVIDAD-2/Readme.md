# Actividad 2: Protocolos de Comunicación

## Antecedentes

En esta actividad se trabajará con protocolos de comunicación, específicamente a través de solicitudes HTTP. Se emplea un servidor implementado en **Flask** que simula el comportamiento de un motor, el cual puede recibir comandos enviados por clientes en formato JSON.

---

## Objetivo

Ejecutar remotamente acciones sobre un dispositivo o servicio mediante el envío de instrucciones desde un cliente a un servidor a través de la red.

---

## Descripción de la Actividad

1. Instalar los paquetes necesarios:


   pip install Flask requests

   ![Dependencias](instalar-dependencias.png)


2. Ejecutar el servidor:


   python server.py


3. Enviar payloads desde clientes remotos en formato JSON. Ejemplo:

   ```json
   {
     "client_id": 1223,
     "type": "speed",
     "value": 20
   }
   ```

4. Validar que el servidor reciba y procese correctamente las acciones enviadas.

---

## Pruebas Realizadas

### 1. Prueba de Velocidad (`speed`)


```json
{
  "client_id": 1001,
  "type": "speed",
  "value": 50
}
```

**Evidencia de ejecución:**
![Captura 1](captura1.png)

---

### 2. Prueba de Dirección (`direction`)


```json
{
  "client_id": 1002,
  "type": "direction",
  "value": "left"
}
```

**Evidencia de ejecución:**
![Captura 2](captura2.png)

---

### 3. Prueba de Estado (`status`)



```json
{
  "client_id": 1003,
  "type": "status",
  "value": "on"
}
```

**Evidencia de ejecución:**
![Captura 3](captura3.png)

---

## Conclusiones

* Se comprobó que el servidor en Flask puede recibir comandos desde distintos clientes.
* Cada prueba valida la capacidad del sistema para procesar diferentes tipos de acciones.
* El ejercicio ilustra la utilidad de los protocolos de comunicación en la interacción remota con servicios o dispositivos.
