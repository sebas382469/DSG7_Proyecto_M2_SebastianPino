import mysql.connector


def load(data):
    """
    Crea la tabla si no existe e inserta los registros transformados.
    """
    resultado = 0

    conn = mysql.connector.connect(
        host="localhost",
        user="root",
        password="root2025",
        database="db_g7"
    )

    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS pais(
            id INT NOT NULL PRIMARY KEY AUTO_INCREMENT,
            nombre VARCHAR(255) NOT NULL,
            capital VARCHAR(255) NOT NULL,
            region VARCHAR(255),
            poblacion BIGINT
        );
    """)

    cursor.execute("DELETE FROM pais;")

    insert_query = """
        INSERT INTO pais(nombre, capital, region, poblacion)
        VALUES (%s, %s, %s, %s)
    """

    valores = []
    for pais in data:
        valores.append((
            pais["nombre"],
            pais["capital"],
            pais["region"],
            pais["poblacion"]
        ))

    cursor.executemany(insert_query, valores)
    resultado = cursor.rowcount

    conn.commit()
    cursor.close()
    conn.close()

    return resultado