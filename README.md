\# Microservicio Caficultores



\## Descripción



Microservicio desarrollado con FastAPI para liquidar el pago semanal de recolectores de café.



La API recibe el nombre del recolector y una lista con los kilos recolectados durante los 6 días hábiles de la semana. Calcula el total de kilos, el pago base, el bono correspondiente y el pago total.



\## Endpoint



POST /liquidar-pago



\### Ejemplo de entrada



```json

{

&#x20; "nombre": "Carlos",

&#x20; "kilos\_diarios": \[15, 20, 18, 22, 10, 25]

}

```



\### Ejemplo de respuesta



```json

{

&#x20; "nombre": "Carlos",

&#x20; "total\_kilos": 110,

&#x20; "pago\_base": 66000,

&#x20; "bono": 20000,

&#x20; "pago\_total": 86000

}

```



\## Ejecución local



```bash

uvicorn main:app --reload

```



Abrir:



http://localhost:8000/docs



\## Construcción de la imagen Docker



```bash

docker build -t caficultores-api .

```



\## Ejecución del contenedor Docker



```bash

docker run -p 9050:8000 caficultores-api

```



Abrir:



http://localhost:9050/docs



