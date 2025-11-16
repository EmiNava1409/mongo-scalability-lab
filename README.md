
# Práctica: Simulación de Sistema Escalable con Docker, Nginx y MongoDB
Este proyecto implementa una infraestructura simulada con **3 nodos MongoDB**, una aplicación desarrollada en **Flask** y un **balanceador Nginx**.  
El objetivo es observar el comportamiento del sistema ante diferentes niveles de carga y analizar los tiempos de respuesta utilizando contenedores Docker.


## Arquitectura del Sistema
El sistema está compuesto por los siguientes contenedores:
- **mongoo1** → Nodo MongoDB 1  
- **mongoo2** → Nodo MongoDB 2  
- **mongoo3** → Nodo MongoDB 3  
- **webapp** → Aplicación Flask  
- **nginx_lb** → Balanceador de carga Nginx  


### Diagrama general
Balanceador Nginx → webapp (Flask) → mongoo1 / mongoo2 / mongoo3
                         ┌─────────────────────┐
                         │    Usuario / Web    │
                         └───────────▲─────────┘
                                     │
                                     │ HTTP
                         ┌───────────┴──────────┐
                         │     Nginx (LB)       │
                         │   http://localhost   │
                         └───────────▲──────────┘
                                     │
                                     │ Proxy Pass
                         ┌───────────┴──────────┐
                         │     Flask App        │
                         │       webapp         │
                         └───────┬─────┬────────┘
                                 │     │
                                 │     │
              ┌──────────────────┘     └──────────────────┐
              │                                           │
      ┌───────▼───────┐                         ┌─────────▼────────┐
      │    mongoo1    │                         │     mongoo2      │
      │   MongoDB     │                         │     MongoDB      │
      └───────────────┘                         └──────────────────┘
                     ┌─────────────────────────────┐
                     │         mongoo3             │
                     │         MongoDB             │
                     └─────────────────────────────┘



## Estructura del Proyecto
mongo-scalability-lab/
│
├── docker-compose.yml
│
├── app/
│   ├── app.py
│   ├── requirements.txt
│   └── Dockerfile
│
├── docker/
│   └── nginx.conf
│
└── scripts/
└── load_test.py


## Requisitos
Para ejecutar el proyecto se necesita:
- Docker Desktop  
- Docker Compose  
- Python 3.x  
- Visual Studio Code (opcional)


## Cómo Ejecutar la Infraestructura

### 1. Abrir una terminal en la carpeta del proyecto
bash
cd mongo-scalability-lab

### 2. Construir e iniciar los contenedores
bash
docker-compose up -d --build


### 3. Verificar que todos los contenedores están activos
bash
docker ps

Al colocar esos comandos, se debe ver lo siguiente:
* mongoo1
* mongoo2
* mongoo3
* webapp
* nginx_lb


## Endpoints Disponibles

### -Página principal-

**[http://localhost/](http://localhost/)**

### -Estado general del sistema-

**[http://localhost/status](http://localhost/status)**

### -Registrar peticiones-

**[http://localhost/request](http://localhost/request)**

### -Estadísticas acumuladas-

**[http://localhost/stats](http://localhost/stats)**


Los endpoints interactúan con los tres nodos MongoDB.
* `/request` genera carga real insertando documentos.
* `/stats` muestra cuántas peticiones recibió cada nodo.


## Pruebas de Carga
Este proyecto incluye un script en Python para medir rendimiento bajo diferentes cargas.
### Ejecutar prueba
bash
python scripts/load_test.py


Esto enviará múltiples solicitudes concurrentes al endpoint `/request`.
El script muestra:
* Total de peticiones
* Éxitos y fallos
* Tiempo mínimo
* Tiempo máximo
* Tiempo promedio

Se puede modificar la carga editando en **load_test.py**:
* `TOTAL_REQUESTS`
* `CONCURRENCY`


## Análisis del Rendimiento
* Con baja carga, los tiempos de respuesta son estables y bajos.
* Con mayor concurrencia, el tiempo promedio sube por la interacción simultánea con la base de datos.
* `/stats` muestra cómo se distribuyen las peticiones entre nodos.
* Esto ayuda a validar conceptos de **escalabilidad horizontal**.


## Cómo Detener la Infraestructura
bash
docker-compose down


## Conclusión
El proyecto cumplió exitosamente con la simulación de un sistema escalable utilizando Docker.
Los tres nodos MongoDB, el balanceador Nginx y la aplicación Flask funcionaron correctamente y las pruebas demostraron cómo cambian los tiempos de respuesta según la carga.
Esto permitió entender cómo reaccionan los sistemas distribuidos ante diferentes niveles de demanda.