grade1 = float(input("Informe a primeira nota: "))
grade2 = float(input("Informe a segunda nota: "))

#calculate average
final_average = (grade1 + grade2) / 2

#verify
if final_average >= 7.0:
    print("A média: %.1f - Aprovado" % final_average)
else:
    print("A média: %.1f - Reprovado" % final_average)