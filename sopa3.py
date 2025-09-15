import random
import string

temas = {
    "Animales": ["GATO", "PERRO", "RANA", "LEON"],
    "Países": ["CHILE", "JAPON", "PERU", "CANADA"],
    "Frutas": ["MANGO", "UVA", "PIÑA", "FRESA"],
    "Nombres": ["CARLA", "LUIS", "SOFIA", "DIEGO"]
}

def generar_cuadricula(tamaño):
    return [[random.choice(string.ascii_uppercase) for _ in range(tamaño)] for _ in range(tamaño)]

def insertar_horizontal(cuadricula, palabra, fila, col):
    for i, letra in enumerate(palabra):
        cuadricula[fila][col + i] = letra

def insertar_vertical(cuadricula, palabra, fila, col):
    for i, letra in enumerate(palabra):
        cuadricula[fila + i][col] = letra

def insertar_diagonal(cuadricula, palabra, fila, col):
    for i, letra in enumerate(palabra):
        cuadricula[fila + i][col + i] = letra

def mostrar_cuadricula(cuadricula, letras_correctas):
    print("\n\033[1m¡SOPA DE LETRAS!\033[0m\n")
    for i, fila in enumerate(cuadricula):
        fila_mostrada = []
        for j, letra in enumerate(fila):
            if (i, j) in letras_correctas:
                fila_mostrada.append(f"\033[9m{letra}\033[0m")  
            else:
                fila_mostrada.append(letra)
        print(' '.join(fila_mostrada))
    print()

def insertar_palabras(cuadricula, palabras):
    for palabra in palabras:
        insertada = False
        for _ in range(500):
            dirección = random.choice(["H", "V", "D"])
            fila = random.randint(0, len(cuadricula) - 1)
            col = random.randint(0, len(cuadricula[0]) - 1)

            if dirección == "H" and col + len(palabra) <= len(cuadricula[0]):
                insertar_horizontal(cuadricula, palabra, fila, col)
                insertada = True
                break
            elif dirección == "V" and fila + len(palabra) <= len(cuadricula):
                insertar_vertical(cuadricula, palabra, fila, col)
                insertada = True
                break
            elif dirección == "D" and fila + len(palabra) <= len(cuadricula) and col + len(palabra) <= len(cuadricula[0]):
                insertar_diagonal(cuadricula, palabra, fila, col)
                insertada = True
                break

        if not insertada:
            insertar_horizontal(cuadricula, palabra, 0, 0)

def verificar(cuadricula, palabra, fila1, col1, fila2, col2):
    letras = []
    if fila1 == fila2:  
        paso = 1 if col2 >= col1 else -1
        for c in range(col1, col2 + paso, paso):
            letras.append(cuadricula[fila1][c])
    elif col1 == col2: 
        paso = 1 if fila2 >= fila1 else -1
        for f in range(fila1, fila2 + paso, paso):
            letras.append(cuadricula[f][col1])
    elif abs(fila2 - fila1) == abs(col2 - col1):  
        paso_fila = 1 if fila2 >= fila1 else -1
        paso_col = 1 if col2 >= col1 else -1
        for i in range(abs(fila2 - fila1) + 1):
            letras.append(cuadricula[fila1 + i*paso_fila][col1 + i*paso_col])
    return ''.join(letras) == palabra

def jugar():
    seguir_jugando = True
    while seguir_jugando:
        print("\nTemas disponibles:")
        for i, tema in enumerate(temas.keys(), 1):
            print(f"{i}. {tema}")
        try:
            opción = int(input("Elige un tema (1-4): "))
            tema_elegido = list(temas.keys())[opción - 1]
        except:
            print("❌ Opción inválida.❌")
            continue

        palabras = temas[tema_elegido]
        cuadricula = generar_cuadricula(10)
        insertar_palabras(cuadricula, palabras)
        encontradas = []
        letras_correctas = []

        while len(encontradas) < len(palabras):
            mostrar_cuadricula(cuadricula, letras_correctas)
            print("Palabras por encontrar:", [p for p in palabras if p not in encontradas])
            palabra = input("Escribe la palabra que encontraste: ").upper()

            if palabra not in palabras or palabra in encontradas:
                print("❌ Palabra inválida o ya encontrada.❌")
                continue

            intentos = 0
            while intentos < 3:
                try:
                    fila1 = int(input("Fila inicial: ")) - 1
                    col1 = int(input("Columna inicial: ")) - 1
                    fila2 = int(input("Fila final: ")) - 1
                    col2 = int(input("Columna final: ")) - 1
                except:
                    print("❌ Entrada inválida.❌")
                    continue

                if verificar(cuadricula, palabra, fila1, col1, fila2, col2):
                    print("✅ ¡Correcto!✅")
                    encontradas.append(palabra)

                   
                    if fila1 == fila2:  
                        paso = 1 if col2 >= col1 else -1
                        for c in range(col1, col2 + paso, paso):
                            letras_correctas.append((fila1, c))
                    elif col1 == col2: 
                        paso = 1 if fila2 >= fila1 else -1
                        for f in range(fila1, fila2 + paso, paso):
                            letras_correctas.append((f, col1))
                    else:  
                        paso_fila = 1 if fila2 >= fila1 else -1
                        paso_col = 1 if col2 >= col1 else -1
                        for i in range(abs(fila2 - fila1) + 1):
                            letras_correctas.append((fila1 + i*paso_fila, col1 + i*paso_col))
                    break
                else:
                    print("❌ Incorrecto. Intenta de nuevo.❌")
                    intentos += 1

            if intentos == 3:
                print("😢 Fallaste 3 veces. El juego se reiniciará.😢")
                break

        if len(encontradas) == len(palabras):
            mostrar_cuadricula(cuadricula, letras_correctas)
            print("\n🎉 ¡Felicidades! Encontraste todas las palabras.🎉")
            respuesta = input("¿Quieres jugar otra vez? (s/n): ").lower()
            if respuesta != 's':
                seguir_jugando = False
                print("👋 ¡Gracias por jugar!👋")

if __name__ == "__main__":
    jugar()


