print('*** Sistema de Empleados ***')
nombre_empleado = input('Nombre del Empleado: ')
edad_empleado = int(input('Edad del Empleado: '))
salario_empleado = float(input('Salario del Empleado: '))
es_jefe_departamento = input('Es jefe departamento (Si/No)? ')

# Vamos a convertir a un tipo bool la variable es_jefe_departamento
es_jefe_departamento = es_jefe_departamento.lower() == 'si'

# Imprimir los valores del Empleado
print('\nDatos del Empleado')
print(f'Nombre: {nombre_empleado}')
print(f'Edad: {edad_empleado}')
print(f'Salario: {salario_empleado:.2f}')
print(f'Es Jede de Departamento: {es_jefe_departamento}')