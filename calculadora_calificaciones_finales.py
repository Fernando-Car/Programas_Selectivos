#Calculadora de nota final con validación de rango

parcial=float(input("Nota parciales (0-100): "))
proyecto=float(input("Nota proyecto (0-100): "))
final=float(input("Nota examen final (0-100): "))

#Validar que las notas estén entre 0 a 100
if (parcial < 0 or parcial > 100) or (proyecto < 0 or proyecto > 100) or (final < 0 or final > 100):

 print("Error: Las notas deben estar entre 0 y 100.")

else:
 nota_final = (parcial * 0.4) + (proyecto * 0.3) + (final * 0.3)

print("Calificación final:", nota_final)
