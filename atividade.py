# 1 Escreva um algoritimo em Python para calcular a idade de alguem, sabendo se seu ano de nascimento.

ano_de_nascimento = int(input("Digite o ano do seu nascimento"))
ano_atual = 2026
idade = ano_atual - ano_de_nascimento
print("Sua idade é:", idade, "anos")

# 2 Escreva um algoritimo em Python para calcular o valor, em reais, que deve ser pago
# por um cliente de uma locadora de carros. Sabe se que:

# A  O valor de locaçao de cada carro é 100,00 reais;
# B  O cliente pode locar um único carro por vários dias.

dias = int(input("Por quantos dias o carro foi alugado?"))
valor = dias * 100
print("O valor a pagar é: R$", valor )

#3 Leia do teclado a temperatura em Celsius e imprima o equivalente em fahrenheit.
# (formula: X °C x 9/5) + 32

celsius = float(input("Temperatura em Celsius:"))
fahrenheit = (celsius * 9/5) + 32
print("Temperatura em fahrenheit:", fahrenheit)

#4 Escreva um algoritio para calcular a média de 4 notas.

nota1= float(input("Digite a primeira nota"))
nota2= float(input("Digite a segunda nota"))
nota3= float(input("Digite a terceira nota"))
nota4= float(input("Digite a quarta nota"))

media = (nota1 + nota2 + nota3 + nota4) / 4
print ("A media é:", media)

#5 Calcular idade em meses.

idade = int(input("Informe sua idade em anos: "))
meses = idade * 12
print("Sua idade em meses é:", meses)

#6 Calcular preço de venda para produto por quilo.

peso = float(input("Digite o valor do kg do produto:"))
preco_kg = float(input("Digite o valor por kg:"))
total = peso + preco_kg
print ("O valor total é: R$", total)