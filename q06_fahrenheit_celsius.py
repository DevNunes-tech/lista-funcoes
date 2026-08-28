

def fahrenheit_para_celsius(f: float) -> float:
    return (f - 32) / 1.8

if __name__ == "__main__":
    f_temp = float(input("Digite a temperatura em Fahrenheit (°F): "))
    print(f"Temperatura em Celsius: {fahrenheit_para_celsius(f_temp):.2f} °C")
