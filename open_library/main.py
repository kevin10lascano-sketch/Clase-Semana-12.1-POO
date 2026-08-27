import requests
from time import perf_counter

#https://openlibrary.org/search.json?q=programming&fields=key,title,author_name,first_publish_year&limit=5
# --------------------------------------------------
# 1. OBTENER LIBROS DESDE UNA API
# --------------------------------------------------

url = "https://openlibrary.org/search.json"

parametros = {
    "q": "programming",
    "fields": "key,title,author_name,first_publish_year",
    "limit": 500
}

respuesta = requests.get(url, params=parametros, timeout=10)
respuesta.raise_for_status()

datos = respuesta.json()
libros = datos["docs"]

print(f"Libros obtenidos desde la API: {len(libros)}")


# --------------------------------------------------
# 2. ELEGIR UN LIBRO PARA LA PRUEBA
# --------------------------------------------------

libro_buscado = libros[-1]
codigo_buscado = libro_buscado["key"]

print(f"Libro buscado: {libro_buscado['title']}")
print(f"Código: {codigo_buscado}")


# --------------------------------------------------
# 3. BÚSQUEDA TRADICIONAL EN LISTA
# --------------------------------------------------

def buscar_en_lista(libros, codigo):
    for libro in libros:
        if libro["key"] == codigo:
            return libro

    return None


inicio = perf_counter()

for _ in range(10000):
    resultado_lista = buscar_en_lista(libros, codigo_buscado)

fin = perf_counter()

tiempo_lista = fin - inicio


# --------------------------------------------------
# 4. CREAR ÍNDICE EN MEMORIA
# --------------------------------------------------

indice_libros = {
    libro["key"]: libro
    for libro in libros
}


def buscar_en_indice(indice, codigo):
    return indice.get(codigo)


inicio = perf_counter()

for _ in range(10000):
    resultado_indice = buscar_en_indice(
        indice_libros,
        codigo_buscado
    )

fin = perf_counter()

tiempo_indice = fin - inicio


# --------------------------------------------------
# 5. COMPARAR RESULTADOS
# --------------------------------------------------

print("\n--- RESULTADOS ---")

print(f"Búsqueda con lista: {tiempo_lista:.6f} segundos")
print(f"Búsqueda con índice: {tiempo_indice:.6f} segundos")

print(
    f"El índice fue aproximadamente "
    f"{tiempo_lista / tiempo_indice:.2f} veces más rápido."
)