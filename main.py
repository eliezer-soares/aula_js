def calcular_imc():
    print("--- Calculadora de IMC ---")
    
    try:
        peso = float(input("Digite o seu peso em kg (ex: 70.5): "))
        altura = float(input("Digite a sua altura em metros (ex: 1.75): "))
        
        imc = peso / (altura ** 2)
        
        print(f"\nSeu IMC é: {imc:.2f}")
        
        if imc < 18.5:
            print("Classificação: Abaixo do peso")
        elif 18.5 <= imc < 25:
            print("Classificação: Peso normal")
        elif 25 <= imc < 30:
            print("Classificação: Sobrepeso")
        else:
            print("Classificação: Obesidade")
            
    except ValueError:
        print("Erro: Por favor, digite apenas números válidos usando ponto para decimais.")

if __name__ == "__main__":
    calcular_imc()