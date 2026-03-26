# ETL Países - Módulo 2

Proyecto M2 ETL - Sebastian Pino

# Estructura

- `main.py`: punto de entrada del ETL
- `tasks/extract.py`: extracción desde API
- `tasks/transform.py`: transformacion de datos
- `tasks/load.py`: carga a MySQL

# Requisitos

- Python
- MySQL
- Base de datos `db_g7`

# Instalación

python -m venv venv
source venv/Scripts/activate
pip install -r requirements.txt

# Ejwcucion

python main.py

# SQL

CREATE TABLE IF NOT EXISTS pais(
    id INT NOT NULL PRIMARY KEY AUTO_INCREMENT,
    nombre VARCHAR(255) NOT NULL,
    capital VARCHAR(255) NOT NULL,
    region VARCHAR(255),
    poblacion BIGINT
);