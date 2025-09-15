import sys

def tabla_multiplicar(n):
    for i in range(1, 11):
        print(f"{n} x {i} = {n * i}")

if __name__ == "__main__":
    numero = int(sys.argv[1])
    tabla_multiplicar(numero)