civil = input("Escreva seu estado civil [S/C/D/V]: ")

if(civil[0].upper() == "S"):
    print("solteiro")
elif(civil[0].upper() == "C"):
    print("Casado")
elif(civil[0].upper() == "D"):
    print("Divorciado")
elif(civil[0].upper() == "V"):
    print("Viuvo")
else:
    print("tu né nada otaro")