def transform(data):
    """
    Transformando respuesta del API a formatto requerido:
    nombre, capital, region, poblacion
    """
    transform_data = []

    for pais in data:
        nombre = pais.get("name", {}).get("common", "Sin nombre")

        capital_data = pais.get("capital", [])
        if isinstance(capital_data, list) and len(capital_data) > 0:
            capital = capital_data[0]
        else:
            capital = "Sin capital"

        region = pais.get("region", "Sin región")
        poblacion = pais.get("population", 0)

        transform_data.append({
            "nombre": nombre,
            "capital": capital,
            "region": region,
            "poblacion": poblacion
        })

    return transform_data