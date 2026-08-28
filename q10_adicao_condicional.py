

def calcular_adicao_condicional(a: float, b: float) -> None:
    soma = a + b
    if soma > 20:
        resultado = soma + 8
    else:
        resultado = soma - 5
    print(f"Soma original: {soma} | Resultado processado: {resultado}")

if __name__ == "__main__":
    v1 = float(input("Digite o primeiro número: "))
    v2 = float(input("Digite o segundo número: "))
    calcular_adicao_condicional(v1, v2)
