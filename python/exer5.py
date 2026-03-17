idade = int(input("Digite a idade: "))

if (idade > 0 and idade <= 12):
    print("é criança")
elif (idade > 12 and idade <= 17):
    print("é adolecente")
elif (idade > 17 and idade <= 59):
    print("é adulto")
else:
    print("é idoso")