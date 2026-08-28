

def pes_para_metros(feet: float) -> float:
    return feet / 3.281

if __name__ == "__main__":
    pes = float(input("Digite o valor em pés (feet): "))
    print(f"{pes} pés equivalem a {pes_para_metros(pes):.4f} metros.")
