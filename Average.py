def readgrades():
    n = float(input('Digite uma nota para o aluno(a): '))
    return n
def result(n1, n2):
    average = (n1 + n2) / 2
    print("Nota 1: ", n1)
    print("Nota 2: ", n2)
    print("Média: ", average, "Resultado: ", end="")
    if average >= 7:
        print("Aprovado")
    else:
        print("Reprovado")

a = readgrades()
b = readgrades()
result (a, b)