perfil_laboral = {
    "nombre": "Alex",
    "apellido": "Suarez",
    "edad": 29,
    "ciudad": "GDL",
    "experiencias": ["Ing. IA"]
}

def agregar_experiencia(perfil_laboral, nueva_experiencia):
    nueva_experiencia = input("Cual es la nueva experienci? ")
    perfil_laboral["experiencias"].append(nueva_experiencia)
    return perfil_laboral

def general_CV_reducido(perfil_laboral):
    print(f"CV de {perfil_laboral["nombre"]}, {perfil_laboral["apellido"]}.")
    print(F" Edad: {perfil_laboral["edad"]}, Ciudad: {perfil_laboral["ciudad"]}.")
    print(F"Experiencia: {perfil_laboral["experiencias"]}")



agregar_experiencia(perfil_laboral, "chef en artes culinarias")
general_CV_reducido(perfil_laboral)