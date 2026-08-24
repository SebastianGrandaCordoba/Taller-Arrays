# Taller: listas unidimensionales y bidimensionales

# 1. Declaración e inicialización de listas
lista = ["Python", "Java", "C++", "JavaScript", "HTML"]

matriz = [
    ["Ana", "Luis", "Sofia"],
    ["Pedro", "Maria", "Carlos"],
    ["Laura", "Diego", "Valentina"]
]

print("Lista unidimensional:", lista)
print("Lista bidimensional:", matriz)

# 2. Acceso a elementos
print("\nSegundo elemento de la lista:", lista[1])
print("Elemento de la segunda fila y segunda columna:", matriz[1][1])

# 3. Inserción y eliminación
# La posición 3 para una persona normalmente corresponde al índice 2 en Python.
lista.insert(2, "Estructura de datos")
print("\nLista después de insertar:", lista)

# Se elimina el elemento ubicado en la tercera fila y tercera columna.
del matriz[2][2]
print("Matriz después de eliminar el elemento [3][3]:", matriz)

# 4. Búsqueda de elementos
indice_estructura = lista.index("Estructura de datos")
print("\nÍndice de 'Estructura de datos':", indice_estructura)

# Se busca el valor elegido de la segunda fila.
valor_buscado = "Maria"
indice_valor = matriz[1].index(valor_buscado)
print(f"Índice de '{valor_buscado}' en la segunda fila:", indice_valor)
