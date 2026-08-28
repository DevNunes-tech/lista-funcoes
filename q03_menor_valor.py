
def menor_valor(a: float, b: float) -> float:
    return a if a < b else b

if __name__ == "__main__":
    num1 = float(input("Digite o primeiro valor: "))
    num2 = float(input("Digite o segundo valor: "))
    print(f"O menor valor é: {menor_valor(num1, num2)}")
