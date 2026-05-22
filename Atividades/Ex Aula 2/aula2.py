# ====================================
# CONVERSOR DE TEMPERATURA
# Exercício - Engenharia de Software
# ====================================

def celsius_para_fahrenheit(celsius):
    """
    RF??: Converter Celsius para Fahrenheit
    Fórmula: F = (C × 9/5) + 32
    """
    # TODO: Implemente a conversão

    fahrenheit = (celsius * 9/5) + 32
    return fahrenheit

def fahrenheit_para_celsius(fahrenheit):
    """
    RF??: Converter Fahrenheit para Celsius
    Fórmula: C = (F - 32) × 5/9
    """

    # TODO: Implemente a conversão

    celsius = (fahrenheit - 32) * 5/9
    return celsius

# ====================================
# PROGRAMA PRINCIPAL
# ====================================
print("="*40)
print("  CONVERSOR DE TEMPERATURA")
print("="*40)
# TODO: Pergunte ao usuário qual conversão deseja
# Opção 1: Celsius → Fahrenheit
# Opção 2: Fahrenheit → Celsius
print("Selecione 1 ou 2.")
print("Qual temperatura deseja converter?")
print("Opção 1: Celsius → Fahrenheit")
print("Opção 2: Fahrenheit → Celsius")
option = input("Opção: ")

# TODO: Receba o valor de temperatura
temp = float(input("Digite a temperatura: "))

# TODO: Faça a conversão apropriada
# TODO: Exiba o resultado formatado
if option == "1":
    resultado = celsius_para_fahrenheit(temp)
    print(f"\n{temp}°C = {resultado:.2f}°F")

elif option == "2":
    resultado = fahrenheit_para_celsius(temp)
    print(f"\n{temp}°F = {resultado:.2f}°C")

else:
    print("\nOpção inválida!")
print("="*40)