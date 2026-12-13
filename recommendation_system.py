"""Sistema sencillo que recomienda productos segun las preferencias."""


# Cada producto es un diccionario y la coleccion de productos es una lista.
productos = [
    {"nombre": "Auriculares Bluetooth", "categoria": "tecnologia", "precio": 29.99},
    {"nombre": "Botella deportiva", "categoria": "deporte", "precio": 12.50},
    {"nombre": "Libro de emprendimiento", "categoria": "libros", "precio": 18.00},
    {"nombre": "Agenda semanal", "categoria": "oficina", "precio": 8.75},
    {"nombre": "Banda elastica de ejercicio", "categoria": "deporte", "precio": 9.99},
]


def recomendar_productos(preferencias, catalogo):
    """Devuelve los productos cuya categoria coincide con las preferencias."""
    recomendaciones = []

    for producto in catalogo:
        if producto["categoria"] in preferencias:
            recomendaciones.append(producto)

    return recomendaciones


def mostrar_recomendaciones(recomendaciones):
    """Muestra en la terminal la lista de productos recomendados."""
    if not recomendaciones:
        print("\nNo encontramos productos para esas preferencias.")
        return

    print("\nProductos recomendados:")
    for producto in recomendaciones:
        print(
            "- {} (${:.2f}) - Categoria: {}".format(
                producto["nombre"], producto["precio"], producto["categoria"]
            )
        )


def main():
    """Solicita preferencias y presenta las recomendaciones."""
    print("=== Recomendador de productos ===")
    print("Categorias disponibles: tecnologia, deporte, libros y oficina")

    # Separa las preferencias ingresadas por comas y elimina espacios.
    entrada = input("Escribe tus preferencias separadas por comas: ")
    preferencias = [preferencia.strip().lower() for preferencia in entrada.split(",")]

    recomendaciones = recomendar_productos(preferencias, productos)
    mostrar_recomendaciones(recomendaciones)


if __name__ == "__main__":
    main()