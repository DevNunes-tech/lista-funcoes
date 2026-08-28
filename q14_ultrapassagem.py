

def tempo_ultrapassagem(v_francisco: float = 80.0, v_matheus: float = 100.0, distancia: float = 60.0) -> float:
    velocidade_relativa = v_matheus - v_francisco
    return distancia / velocidade_relativa

if __name__ == "__main__":
    horas = tempo_ultrapassagem()
    print(f"Tempo necessário para ultrapassagem: {horas:.2f} horas ({horas * 60:.0f} minutos)")
