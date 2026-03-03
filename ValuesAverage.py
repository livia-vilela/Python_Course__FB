quantity = 0
add = 0
average = 0
value = float(input("Digite um valor: "))

while (value > 0.0):
    add = add + value
    quantity = quantity + 1
    #Input of values
    value = float(input("Digite um valor: "))

#if a negative value enters in the input, the loop ends
average = add / quantity
print("\n Total da Soma: ", add)
print("\n Quantidade de valores digitados: ", quantity)
print("\n Média dos valores: %.2f" % average)
