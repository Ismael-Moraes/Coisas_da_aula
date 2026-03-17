algo = input("digite um caractere: ")

if(algo == algo.upper() and algo != algo.lower()):
    print("Seu caractere é um texto maiusculo")
elif(algo == algo.lower() and algo != algo.upper()):
    print("Seu caractere é um texto minusculo")
elif(algo.isnumeric()):
    print("Seu caractere é um numero")
else:
    print("Seu caractere não é nada")

