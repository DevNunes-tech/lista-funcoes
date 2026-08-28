

def retangulo_info(base: float, altura: float) -> None:
    perimetro = 2 * (base + altura)
    area = base * altura
    print(f"Perímetro: {perimetro:.2f}")
    print(f"Área: {area:.2f}")

if __name__ == "__main__":
    b = float(input("Digite a base do retângulo: "))
    h = float(input("Digite a altura do retângulo: "))
    retangulo_info(b, h)
