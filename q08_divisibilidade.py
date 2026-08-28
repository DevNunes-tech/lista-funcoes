
def verificar_divisivel(x: int, y: int) -> int:
    if y == 0:
        return 0
    return 1 if x % y == 0 else 0

if __name__ == "__main__":
    x = int(input("Digite o valor de x: "))
    y = int(input("Digite o valor de y: "))
    resultado = verificar_divisivel(x, y)
    print(f"Resultado (1 para divisível / 0 para não divisível): {resultado}")
