# Pedimos al usuario que escriba su nombre
nombre = input("¿Cómo te llamas? ")

# Pedimos al usuario que escriba su edad
edad = int(input("¿Cuántos años tienes? "))

# Respondemos según la edad
if edad >= 10:
    print("Hola", nombre, "¡Eres un genio pequeñin!")
elif edad >= 18:
    print("Hola", nombre, "¡Eres un viejales!")    
else:
    print("Hola", nombre, "¡Eres menor de edad! renacuajo")
