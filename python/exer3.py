time_da_casa = int(input("Quantidade de gols do time da casa: "))
outro_time = int(input("Quantidade de gols do outro time: "))

if(time_da_casa == outro_time):
    print("o jogo empatou")
elif(time_da_casa > outro_time):
    print("o time da casa ganhou")
else:
    print("o outro time ganhou")