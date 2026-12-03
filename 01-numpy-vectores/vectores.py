import numpy as np

#Calificaciones de 0 a 100
matriz  = np.random.randint(0, 101, size=(4, 3))

#Promedio de cada estudiante
promedioEstudiante = np.mean(matriz, axis=1)

#Promedio de cada examen
promedioExamen = np.mean(matriz, axis=0)

#Bonificacion
notasBonificacion = np.clip(matriz + 5, 0, 100)

#Resultado Final
print("----------Promedio de cada estudiante--------")
print(promedioEstudiante)
print("\n")

print("----------Promedio cada examen----------------")
print(promedioExamen)
print("\n")

print("----------Bonificacion----------------")
print(notasBonificacion)
print("\n")

print("----------Matriz Original----------------")
print(matriz)

    
#La vectarizacion en numpy nos ayuda más que todo para hacer arreglos bidimensionales y multidimensionales
# y es más eficiente los arreglos que un ciclo for porque los arreglos suelen ser más rapido y legibilidad de memeoria




