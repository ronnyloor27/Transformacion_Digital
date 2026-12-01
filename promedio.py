from typing import Iterable


def calcular_promedio(numeros: Iterable[float]) -> float:
    """Calcula el promedio aritmético de una colección de números.

    Parámetros:
        numeros (Iterable[float]): Secuencia o iterable de valores numéricos
            (int o float) sobre los que se calculará el promedio.

    Retorna:
        float: Promedio aritmético de los elementos recibidos.

    Excepciones:
        ValueError: Si la colección está vacía y no es posible calcular el promedio.
    """
    # Convertimos a lista para poder recorrer los valores y verificar su longitud
    valores = list(numeros)

    if not valores:
        raise ValueError("No se puede calcular el promedio de una lista vacía.")

    return sum(valores) / len(valores)


datos_ejemplo = [10, 8.5, 9.0, 7.5]
promedio = calcular_promedio(datos_ejemplo)
print(f"Promedio: {promedio:.2f}")