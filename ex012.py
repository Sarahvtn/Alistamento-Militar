from datetime import date
ano_Atual = date.today().year
nascimento = int(input("Ano de nascimento: "))
idade = ano_Atual - nascimento
print(f"Quem nasceu em {nascimento} tem {idade} anos em {ano_Atual}")

if idade > 18 :
    saldo = idade - 18
    print(f"Voçê já deveria ter se alis20tado há {saldo} anos!")
    ano = ano_Atual - saldo
    print(f"Seu alistamento foi em {ano}")

elif idade == 18:
    print(f"Voçê já pode se alistar!")

else:
    saldo = 18 - idade
    print(f"Ainda faltam {saldo} anos para voçê se alistar ")
    ano = ano_Atual + saldo
    print(f"Seu alistamento será em {ano}")
