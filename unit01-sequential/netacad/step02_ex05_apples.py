john_apples = 3
mary_apples = 5
adam_apples = 6
total_people = 3 #número de pessoas

print(john_apples, mary_apples, adam_apples, sep=", ")

total_apples = john_apples + mary_apples + adam_apples # calcula o total de maçãs
print("Total de maçãs:", total_apples)

apple_divi = total_apples // total_people # dividi corretamente o total de pessoas para cada
print("maças divididas:", apple_divi)

#apples_rest = total_apples % total_peoples # maças que sobraram após a divisão
#print("Maçãs que sobraram:" + apples_rest)
#TypeError: can only concatenate str (not "int") to str
# esse erro aparece por o sinal de + só funciona para juntar dois textos ou somar dois números
#para corrigir troque '+' por ',' (sinal de mais por sinal de vírgula)

apples_rest = total_apples % total_people
print("Maças que sobraram:", apples_rest)