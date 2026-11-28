nome = input("Digite seu nome: ")
peso = float(input("Digite seu peso: ").replace(",","."))
altura = float(input("Digite sua altura: ").replace(",","."))

imc = peso /(altura * altura)
print(f"{nome} seu IMC é: {imc}")
if imc < 18.5:
    print(f"{nome} esta abaixo do peso")
elif imc < 25:
    print(f"{nome} esta no peso ideal")
elif imc < 30:
    print(f"{nome} esta acima do peso")  
elif imc < 35: 
    print(f"{nome} esta obeso")
elif imc <40:
    print(f"{nome} esta com obesidade nivel 2")
else:
    print(f"{nome} esta com obesidade morbida")    


                                       