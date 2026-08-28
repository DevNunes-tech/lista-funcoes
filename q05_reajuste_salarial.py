

def reajuste_salarial(salario: float, porcentagem: float) -> float:
    return salario * (1 + porcentagem / 100)

if __name__ == "__main__":
    sal = float(input("Digite o salário atual (R$): "))
    pct = float(input("Digite a porcentagem de aumento (%): "))
    print(f"Novo salário com reajuste: R$ {reajuste_salarial(sal, pct):.2f}")
