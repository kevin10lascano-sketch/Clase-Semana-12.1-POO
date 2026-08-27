# Demostración práctica – Optimización de búsquedas con colecciones

Este aplicativo complementa los contenidos desarrollados en la **Semana 12 – Utilización de colecciones para la mejora de rendimiento**.

La demostración utiliza datos obtenidos desde una **API pública de Open Library** para trabajar con información real. Sin embargo, **el consumo de la API no constituye el tema principal de la actividad**.

El objetivo es observar de manera práctica cómo puede mejorar una búsqueda cuando los datos se organizan utilizando una estructura adecuada.

---

## 🎯 Objetivo de la demostración

Comparar dos formas de localizar un libro dentro de una colección:

1. **Búsqueda secuencial utilizando una lista.**
2. **Búsqueda directa utilizando un diccionario como índice en memoria.**

En ambos casos:

* se utilizan los mismos libros;
* se busca el mismo elemento;
* se obtiene el mismo resultado.

Lo que cambia es **la forma de acceder a la información**.

---

## 📚 ¿Para qué utilizamos la API?

La aplicación consulta una API pública de **Open Library** para obtener una colección de libros en formato JSON.

De manera simplificada:

```text
Open Library
      ↓
     API
      ↓
    JSON
      ↓
Lista de libros en Python
```

La API solamente nos permite disponer rápidamente de una cantidad de datos reales.

Por lo tanto:

> **No estamos estudiando APIs como contenido principal. Utilizamos la API únicamente como fuente de datos para demostrar una técnica de optimización.**

---

## 🔄 Flujo general del aplicativo

```text
┌──────────────────────┐
│   API Open Library   │
└──────────┬───────────┘
           ↓
┌──────────────────────┐
│   Recibir los datos  │
│       en JSON        │
└──────────┬───────────┘
           ↓
┌──────────────────────┐
│   Lista de libros    │
└──────────┬───────────┘
           ↓
       COMPARAR
      ↙         ↘
┌─────────────┐   ┌───────────────┐
│ Buscar con  │   │ Crear índice  │
│    lista    │   │ con dict      │
└──────┬──────┘   └───────┬───────┘
       ↓                    ↓
 Recorrer datos       Acceder por clave
       ↓                    ↓
     O(n)             O(1) promedio
      ↘                    ↙
       ─── Comparar tiempos ───
```

---

## 🧩 ¿Qué ocurre primero?

Después de consultar la API, los libros quedan almacenados en una lista:

```python
datos = respuesta.json()
libros = datos["docs"]
```

Conceptualmente tenemos:

```text
libros = [
    libro_1,
    libro_2,
    libro_3,
    ...
]
```

Esta lista continúa siendo útil para:

* almacenar los elementos;
* recorrerlos;
* mostrarlos;
* procesar toda la colección.

Por lo tanto, **la lista no es incorrecta ni necesita ser eliminada**.

El problema aparece cuando queremos localizar repetidamente un elemento específico cuya clave ya conocemos.

---

## 🔎 Primera forma: búsqueda secuencial

Una búsqueda tradicional puede realizarse recorriendo la lista:

```python
def buscar_en_lista(libros, codigo):
    for libro in libros:
        if libro["key"] == codigo:
            return libro

    return None
```

El programa compara cada elemento hasta encontrar el código solicitado.

Visualmente:

```text
Libro 1 → ¿es el buscado? → No
Libro 2 → ¿es el buscado? → No
Libro 3 → ¿es el buscado? → No
Libro 4 → ¿es el buscado? → Sí
```

Si la colección crece, también puede aumentar la cantidad de elementos que deben revisarse.

Este comportamiento se representa de manera aproximada como:

```text
O(n)
```

Esto **no significa que utilizar listas sea malo**.

Significa que una búsqueda secuencial puede resultar poco conveniente cuando:

* existen muchos registros;
* conocemos una clave específica;
* la misma búsqueda se realiza repetidamente.

---

## ⚡ Segunda forma: crear un índice en memoria

En lugar de buscar siempre recorriendo la lista, podemos preparar una estructura auxiliar.

```python
indice_libros = {}

for libro in libros:
    indice_libros[libro["key"]] = libro
```

Ahora los libros también pueden localizarse mediante su clave:

```text
"/works/OL123" → Libro
"/works/OL456" → Libro
"/works/OL789" → Libro
```

Este diccionario funciona como un **índice en memoria**.

Importante:

> El índice no reemplaza la lista. Añade una forma adicional de acceder a los mismos datos.

---

## 🚀 Búsqueda utilizando el índice

Después de crear el índice, buscar un libro resulta mucho más directo:

```python
def buscar_en_indice(indice, codigo):
    return indice.get(codigo)
```

Ya no necesitamos escribir:

```python
for libro in libros:
```

para localizar cada elemento.

La clave conocida permite consultar directamente el diccionario:

```python
indice.get(codigo)
```

El acceso promedio mediante una clave en un diccionario se representa como:

```text
O(1)
```

---

## 🆚 Comparación

### Búsqueda mediante lista

```text
Código buscado
      ↓
Recorrer lista
      ↓
Comparar elementos
      ↓
Encontrar libro
```

### Búsqueda mediante índice

```text
Código buscado
      ↓
Consultar clave
      ↓
Encontrar libro
```

El resultado es el mismo.

La diferencia se encuentra en **el trabajo necesario para localizarlo**.

---

## ⏱️ ¿Por qué medimos el tiempo?

Una sola búsqueda puede ejecutarse tan rápido que la diferencia resulte difícil de apreciar.

Por eso el programa repite la operación varias veces:

```python
for _ in range(10000):
    buscar_en_lista(libros, codigo_buscado)
```

y posteriormente:

```python
for _ in range(10000):
    buscar_en_indice(indice_libros, codigo_buscado)
```

El objetivo de las repeticiones es **hacer visible la diferencia de rendimiento**.

No significa que una aplicación siempre tenga que realizar exactamente 10.000 búsquedas.

---

## ⏱️ `perf_counter()`

Para medir el tiempo utilizamos:

```python
from time import perf_counter
```

Ejemplo:

```python
inicio = perf_counter()

# operación que queremos medir

fin = perf_counter()

tiempo = fin - inicio
```

Así podemos comparar cuánto tarda cada estrategia durante la misma prueba.

Los resultados pueden variar dependiendo del computador y de la cantidad de datos utilizada.

---

## 🏗️ Crear el índice también tiene un costo

El índice no aparece automáticamente.

Primero debemos construirlo:

```python
indice_libros = {}

for libro in libros:
    indice_libros[libro["key"]] = libro
```

Esto requiere realizar un recorrido inicial.

La idea es:

```text
Crear índice una vez
        ↓
Costo inicial
        ↓
Reutilizarlo en muchas búsquedas
        ↓
Consultas posteriores más directas
```

Por esta razón, crear un índice tiene sentido principalmente cuando la consulta será utilizada repetidamente.

---

## 🔗 Relación con Biblioteca App

La demostración reproduce el mismo principio aplicado en el proyecto docente.

En Biblioteca App se utiliza:

```python
self._libros_por_codigo[libro.codigo] = libro
```

En esta demostración utilizamos:

```python
indice_libros[libro["key"]] = libro
```

Aunque los datos provienen de lugares diferentes, la estrategia es la misma:

```text
COLECCIÓN PRINCIPAL
        ↓
IDENTIFICAR UNA CLAVE
        ↓
CONSTRUIR UN ÍNDICE
        ↓
REALIZAR CONSULTAS DIRECTAS
```

---

## 🧠 Idea fundamental de la Semana 12

Optimizar no significa reemplazar todas las listas ni eliminar todos los ciclos `for`.

Un recorrido sigue siendo necesario cuando queremos:

* mostrar todos los elementos;
* procesar toda una colección;
* transformar todos los datos;
* reconstruir una estructura auxiliar.

La mejora aparece cuando detectamos una operación como:

```text
"Tengo una clave conocida
y necesito localizar frecuentemente
un elemento específico."
```

En ese caso podemos preguntarnos:

> **¿Es necesario recorrer toda la colección cada vez?**

---

## 💡 Conexión con el aplicativo del estudiante

En un sistema de restaurante puede aparecer el mismo problema.

Por ejemplo, una colección principal podría conservar:

```python
self._productos
```

pero si constantemente se busca un producto mediante su código, podría complementarse con:

```python
self._productos_por_codigo
```

De igual manera podrían existir necesidades como:

```text
identificación → cliente

código → producto

mesa → pedido activo

cliente → ventas

categorías únicas → set
```

Esto **no significa que todos estos índices deban implementarse obligatoriamente**.

Primero debe existir una necesidad real dentro del sistema.

---

## ⚠️ Algo importante sobre optimización

Agregar estructuras auxiliares también introduce responsabilidades.

Si un producto se registra, modifica o elimina, el índice relacionado debe mantenerse actualizado.

Por ejemplo:

```python
self._productos.append(producto)
self._productos_por_codigo[producto.codigo] = producto
```

La colección principal y el índice deben representar siempre el mismo estado.

Por eso:

```text
MÁS VELOCIDAD DE CONSULTA
           +
MÁS RESPONSABILIDAD DE SINCRONIZACIÓN
```

Optimizar implica encontrar un equilibrio entre:

* velocidad;
* memoria;
* claridad del código;
* mantenimiento de las estructuras.

---

## ▶️ Ejecución

El proyecto puede ejecutarse directamente desde Python.

### 1. Instalar la dependencia

```bash
pip install requests
```

### 2. Ejecutar el programa

```bash
python main.py
```

No es obligatorio utilizar un entorno virtual para esta demostración sencilla.

---

## 📂 Estructura

```text
demostracion_optimizacion/
│
├── main.py
└── README.md
```

`main.py` contiene la demostración completa y `README.md` explica el propósito y los conceptos utilizados.

---

## ✅ ¿Qué debe observar el estudiante?

Al ejecutar el programa, presta atención a:

1. La API proporciona una colección de libros.
2. Los libros inicialmente se encuentran en una lista.
3. La búsqueda secuencial recorre elementos para encontrar una coincidencia.
4. Se construye un diccionario utilizando el código como clave.
5. El mismo libro puede localizarse directamente mediante esa clave.
6. Se comparan los tiempos de ambas estrategias.
7. Crear el índice tiene un costo inicial, pero puede beneficiar consultas repetitivas.

---

## 🧩 Conclusión

La demostración permite observar que **una aplicación puede funcionar correctamente y aun así mejorar la manera en que accede a sus datos**.

La API únicamente proporciona información real para realizar la prueba.

El aprendizaje principal consiste en reconocer que:

```text
MISMO DATO
+
MISMO RESULTADO
+
DIFERENTE ESTRUCTURA DE ACCESO
=
DIFERENTE RENDIMIENTO
```

Por ello, antes de agregar una nueva colección o índice, debemos identificar **qué operación queremos mejorar y por qué esa estructura resulta adecuada para esa necesidad**.
