print("Hello Vladi, I told you from python")
# variable numericas
edad=25 # entero
altura=1.74 #flotante
bandera=True #Booleano
nombre= "Vladimir Huanca Choque" #String
print("PRINT TRADICIONAL")
print("---------------------")
print("My name is : ", nombre)
print("My age is: ", edad)
print("My height is", altura)
print("I am alive", bandera)

# Entrada de datos
print("\nEntrada de datos")
print("---------------------")
nombre = input("Enter your name: ")
edad = int(input("Enter your age: ")) #se castea para valor numerico con int
altura=float(input("Enter your height: ")) #se castea para valores decimales
bandera=input("Are you alive? (true/false): ")

#Segunda forma de imprimir
print("\nPrint moderno")
print("-------------------------")
print(f"My name is: {nombre}")
print(f"My age is: {edad}")
print(f"My height is: {altura}")
print(f"I am alive: {bandera}")