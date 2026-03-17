ang1 = float(input("escreva o primeiro angulo: "))
ang2 = float(input("escreva o segundo angulo: "))
ang3 = float(input("escreva o terceiro angulo: "))

if(ang1 + ang2 + ang3 > 180):
    print("não é um triangulo")
elif(ang1 + ang2 + ang3 < 180):
    print("não é um triangulo")
else:
    if(ang1 == ang2 == ang3):
        print("seu triangulo é equilatero")
    elif(ang1 == ang2 != ang3 or ang1 == ang3 != ang2 or ang2 == ang3 != ang1):
        print("seu triangulo é isosceles")
    else:
        print("seu triangulo é escaleno")