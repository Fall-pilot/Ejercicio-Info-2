class Paciente:
    def __init__(self):
        self.__nombre = ""
        self.__cedula = 0
        self.__genero = ""
        self.__servicio = ""

    def asignarNombre(self, n):
        self.__nombre = n

    def asignarCedula(self, c):
        self.__cedula = c

    def asignarGenero(self, g):
        self.__genero = g

    def asignarServicio(self, s):
        self.__servicio = s

    def verNombre(self):
        return self.__nombre

    def verCedula(self):
        return self.__cedula

    def verGenero(self):
        return self.__genero

    def verServicio(self):
        return self.__servicio
    
class Sistema:
    def __init__(self):
        self.__listaPacientes= []
    
    def verificarPaciente(self, cedula):
        encontrado = False
        for p in self.__listaPacientes:
            if cedula == p.verCedula():
                encontrado = True
                break
        return encontrado
    
    def ingresarPaciente(self,pac):
        if self.verificarPaciente(pac.verCedula()):
            return False
        self.__listaPacientes.append(pac)
        return True
    
    def verDatosPaciente(self, c):
        for p in self.__listaPacientes:
            if c==p.verCedula():
                return p
    
    def verNumeroPacientes(self):
        print(f"En el sistema hay {len(self.__listaPacientes)} pacientes")

def main():
    sis = Sistema()
    
    while True:
        try: 
            opcion= int(input("""----------MENÚ----------
                          1. Ingresar Nuevo Paciente
                          2. Ver Paciente
                          3. Salir
                          Ingrese Opción: """))
        except ValueError:
            print("Debe ingresar un número")
            continue
        
        if opcion== 1:
            print("Datos del paciente:")
            nombre= input("Ingrese el nombre: ")
            try: 
                cedula= int(input("Ingrese la cedula: "))
            except ValueError:
                print("Debe ingresar un numero")
                continue
            genero= input("Ingrese el genero: ")
            servicio= input("Ingrese el servicio: ")
            pac = Paciente()
            pac.asignarNombre(nombre)
            pac.asignarCedula(cedula)
            pac.asignarGenero(genero)
            pac.asignarServicio(servicio)
            resultado = sis.ingresarPaciente(pac)
            
            if resultado== False:
                print("Ya existe un paciente con esa cedula")
            else:
                print("Paciente ingresado correctamente")
                
        elif opcion==2:
            try: 
                c = int(input("Cedula del paciente a buscar: ")) 
            except ValueError: 
                print("Debe ingresar un numero") 
                continue
            
            p = sis.verDatosPaciente(c)
            if p != None:
                print(f"""
                      Nombre: {p.verNombre()}
                      Cedula: {p.verCedula()}
                      Genero: {p.verGenero()}
                      Servicio: {p.verServicio()}""")
            else:
                print("Paciente no encontrado")
        
        elif opcion!=3:
            continue
        
        else: 
            break

if __name__ == "__main__":
    main()