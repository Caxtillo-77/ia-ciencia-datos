import numpy as np

#Calificaciones de 0 a 100
matriz  = np.random.randint(0, 101, size=(4, 3))

#Promedio de cada estudiante
promedio_estudiantes = np.mean(matriz, axis=1)

#Promedio de cada examen
promedio_examenes = np.mean(matriz, axis=0)

#Bonificacion
notas_bonificacion = np.clip(matriz + 5, 0, 100)

#Resultado Final
print("----------Promedio de cada estudiante--------")
print(promedio_estudiantes)
print("\n")

print("----------Promedio cada examen----------------")
print(promedio_examenes)
print("\n")

print("----------Bonificacion----------------")
print(notas_bonificacion)
print("\n")

print("----------Matriz Original----------------")
print(matriz)

    
#La vectorización aplica operaciones por lotes sobre arreglos contiguos en memoria desde código compilado, evitando
#la sobrecarga de interpretrar un bucle en python elemento a elemento.
#SOn más eficiente los arreglos que un ciclo for porque los arreglos suelen ser más rapido y legibilidad de memoria.




