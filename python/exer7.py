salario = float(input("digite seu salario: "))
salarioDescontado = salario * 0.89
print(f"Seu salario com desconto de 11% é {salarioDescontado}")


if(salario <= 1903.98):
    print(f"isento, seu salario liquido será {salarioDescontado}")
elif(salario > 1903.98 and salario <= 2826.65):
    print(f"você não está isento, vai pagar imposto, vai pagar {salarioDescontado * 0.075} e seu salario liquido será {salarioDescontado - (salarioDescontado * 0.075)}")
elif(salario > 2826.65 and salario <= 3751.05):
    print(f"você não está isento, vai pagar imposto, vai pagar {salarioDescontado * 0.15} e seu salario liquido será {salarioDescontado - (salarioDescontado * 0.15)}")
elif(salario > 3751.05 and salario <= 4664.69):
    print(f"você não está isento, vai pagar imposto, vai pagar {salarioDescontado * 0.225} e seu salario liquido será {salarioDescontado - (salarioDescontado * 0.225)}")
else:
    print(f"você não está isento, vai pagar imposto, vai pagar {salarioDescontado * 0.275} e seu salario liquido será {salarioDescontado - (salarioDescontado * 0.275)}")