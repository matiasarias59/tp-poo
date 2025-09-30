from datetime import datetime 

""" ----------------- Utils ----------------- """

def strInput(msj : str) -> str:
    while True:
        try:
            txt = input(msj).strip().lower()

            if txt:
                return txt 
            else: 
                raise ValueError("No se puede ingresar texto vacío")
        except ValueError as e:
            print(f"Ocurrió un error: {e}") 

def intInput(msj : str):
    while True:
        try:
            txt = input(msj)
            if txt == "": return txt

            txt = int(txt)

            if txt >= 0:
                return txt 
            else: 
                raise ValueError("Ingrese numero válido")
        except ValueError as e:
            print(f"Ocurrió un error: {e}")            

def floatInput(msj : str):
    while True:
        try:
            txt = input(msj)
            if txt == "": return txt
            txt = float(txt)

            if txt >= 0:
                return txt 
            else: 
                raise ValueError("Ingrese una numero válido")
        except ValueError as e:
            print(f"Ocurrió un error: {e}")     

""" ----------------------------------------- """

#Definicion de Clases

class Persona:
    def __init__(self, dni, nombre, direccion, telefono):
        self.__dni = dni
        self.__nombre = nombre
        self.__direccion = direccion
        self.__telefono = telefono

    def getDni(self):
        return self.__dni

    def getNombre(self):
        return self.__nombre
    
    def getDireccion(self):
        return self.__direccion
    
    def getTelefono(self):
        return self.__telefono
    
    def setDni(self, dni ):
        self.__dni = dni

    def setNombre(self, nombre):
        self.__nombre = nombre
    
    def setDireccion(self, direccion):
        self.__direccion = direccion
    
    def setTelefono(self, telefono):
        self.__telefono = telefono 

    def __str__(self):
        return f"{self.__dni} {self.__nombre} {self.__direccion} {self.__telefono}"
    
class Cliente(Persona): 
    def __init__(self, dni, nombre, direccion, telefono):
        super().__init__(dni, nombre, direccion, telefono)
        self.__mascotas = []
    
    def agregarMascota(self, mascota):
        self.__mascotas.append(mascota)
    
    def eliminarMascota(self, mascota):
        self.__mascotas.remove(mascota)

    def getMascotas(self):
        return self.__mascotas

class Veterinario(Persona):
    def __init__(self, dni, nombre, direccion, telefono, matricula, especialidad, disponibilidad):
        super().__init__(dni, nombre, direccion, telefono)
        self.__matricula = matricula
        self.__especialidad = especialidad
        self.__disponibilidad = disponibilidad
    
    def getMatricula(self):
        return self.__matricula
    
    def getEspecialidad(self):
        return self.__especialidad
    
    def getDisponibilidad(self):
        return self.__disponibilidad
    
    def setMatricula(self, matricula):
        self.__matricula = matricula

    def setEspecialidad(self, especialidad):
        self.__especialidad = especialidad
    
    def setDisponibilidad(self, disponibilidad):
        self.__disponibilidad = disponibilidad

    def __str__(self):

        return super().__str__() + f" {self.__matricula} {self.__especialidad} {self.__disponibilidad}"

class Mascota:
    idCount = 0
    def __init__(self, nombre, especie, raza, edad):
        self.__nombre = nombre
        self.__especie = especie
        self.__raza = raza
        self.__edad = edad
        self.__id = self.__createId()
    
    def __createId(self):
        Mascota.idCount = Mascota.idCount + 1
        return Mascota.idCount        

    def getId(self):
        return self.__id    
    
    def getNombre(self):
        return self.__nombre

    def getEspecie(self):
        return self.__especie
    
    def getRaza(self):
        return self.__raza
    
    def getEdad(self):
        return self.__edad

    def setNombre(self, nombre):
        self.__nombre = nombre
    
    def setEspecie(self, especie):
        self.__especie = especie
    
    def setRaza(self, raza):
        self.__raza = raza
    
    def setEdad(self, edad):
        self.__edad = edad
    
    def __str__(self):
        return f"{self.__id} | {self.__nombre} {self.__especie} {self.__raza} {self.__edad} años"

class Producto:
    idCount = 0
    def __init__(self, nombre, precio, stock = 0):
        self.__id = self.__createId()
        self.__nombre = nombre
        self.__precio = precio
        self.__stock = stock

    def __createId(self):
        Producto.idCount = Producto.idCount + 1
        return Producto.idCount 

    def getId(self):
        return self.__id
     
    def getNombre(self):
        return self.__nombre
    
    def getPrecio(self):
        return self.__precio
    
    def getStock(self):
        return self.__stock
    
    def setNombre(self, nombre):
        self.__nombre = nombre
    
    def setPrecio(self, precio):
        self.__precio = precio
    
    def setStock(self, stock):
        self.__stock = stock
    
    def __str__(self):
        return f"{self.__id} | {self.__nombre} - ${self.__precio} - {self.__stock}u."

class Turno:
    idCount = 0
    def __init__(self, cliente, mascota, veterinario, fecha):
        self.__id= self.__createId()
        self.__cliente = cliente
        self.__mascota = mascota
        self.__veterinario = veterinario
        self.__fecha = fecha

    def __createId(self):
        Turno.idCount = Turno.idCount + 1
        return Turno.idCount  
    
    def getId(self):
        return self.__id

    def getCliente(self):
        return self.__cliente
    
    def getMascota(self):
        return self.__mascota
    
    def getVeterinario(self):
        return self.__veterinario
    
    def getFecha(self):
        return self.__fecha
    
    def setCliente(self, cliente):
        self.__cliente = cliente

    def setMascota(self, mascota):
        self.__mascota = mascota
    
    def setVeterinario(self, veterinario):
        self.__veterinario = veterinario
    
    def setFecha(self, fecha):
        self.__fecha = fecha

    def __str__(self):
        return f"{self.__id} | {self.__fecha.strftime("%d/%m/%Y - %H:%M")} - {self.__mascota.getNombre()} con {self.__veterinario.getNombre()}"

class Item:
    def __init__(self, producto, cantidad):
        self.__producto = producto
        self.__cantidad = cantidad
    
    def getProducto(self):
        return self.__producto
    
    def getNombre(self):
        return self.__producto.getNombre()
    
    def getPrecio(self):
        return self.__producto.getPrecio()

    def getCantidad(self):
        return self.__cantidad
    
    def setCantidad(self, cantidad):
        self.__cantidad = cantidad

    def __str__(self):
        return f"{self.getNombre()} - {self.getCantidad()}"

class Venta:
    idCount = 0
    def __init__(self, cliente, items):
        self.__id = self.__createId()
        self.__cliente = cliente
        self.__items = items
        self.__fecha = datetime.now()

    def __createId(self):
        Venta.idCount = Venta.idCount + 1
        return Venta.idCount   
    
    def getId(self):
        return self.__id

    def getCliente(self):
        return self.__cliente

    def getItems(self):
        return self.__items
    
    def getFecha(self):
        return self.__fecha
    
    def setCliente(self, cliente):
        self.__cliente = cliente
    
    def setItems(self, items):
        self.__items = items
    
    def getTotal(self):
        total = 0
        for item in items:
            totalItem = item.getCantidad() * item.getPrecio()
            total = total + totalItem
        return total

    def __str__(self):
        listItems = ""
        for item in self.__items:
            listItems = listItems + "\n" + item.__str__()

        return f"{self.__id} | {self.__cliente.getNombre()} - {self.__cliente.getDni()} {listItems}\nTotal: ${self.getTotal()}"

class Veterinaria():
    def __init__(self):
        self.__clientes = []
        self.__veterinarios = []
        self.__mascotas = []
        self.__productos = []
        self.__turnos = []
        self.__ventas = []

    def agregarCliente (self, cliente):
        try:
            self.__clientes.append(cliente)
            return True
        except:
            return False
    
    def modificarCliente(self, cliente):
        oldCliente = self.getClienteByDni(cliente["dni"])
        try:
            oldCliente.setNombre(cliente["nombre"])
            oldCliente.setDireccion(cliente["direccion"])
            oldCliente.setTelefono(cliente["telefono"])
        except TypeError as e:
            print(f"Error {e}")
    
    def eliminarCliente(self, cliente):
        try:
            self.__clientes.remove(cliente)
            return True
        except TypeError as e:
            print(f"Error {e}")

    def getClienteByDni(self,dni):
        for cliente in self.__clientes:
            if dni == cliente.getDni():
                return cliente

    def listarClientes(self, muestraMascota = False):
        for cliente in self.__clientes:
            if muestraMascota: 
                print(cliente)
                for mascota in cliente.getMascotas():
                    print (mascota)
            else: 
                print(cliente)

    def agregarMascota(self, cliente, mascota):
        try:
            cliente.agregarMascota(mascota)
            self.__mascotas.append(mascota)
            return True
        except:
            return False

    def modificarMascota(self, mascota):
            oldMascota = self.getMascotaById(mascota["id"])
            try:
                oldMascota.setNombre(mascota["nombre"])
                oldMascota.setEspecie(mascota["especie"])
                oldMascota.setRaza(mascota["raza"])
                oldMascota.setEdad(mascota["edad"])
            except TypeError as e:
                print(f"Error {e}")

    def eliminarMascota(self, mascota, cliente):
        try:
            self.__mascotas.remove(mascota)
            cliente.eliminarMascota(mascota)
            return True
        except TypeError as e:
            print(f"Error {e}")

    def getMascotaById(self,id):
        for mascota in self.__mascotas:
            if id == mascota.getId():
                return mascota
    
    def agregarVeterinario(self, veterinario):
        try:
            self.__veterinarios.append(veterinario)
            return True
        except:
            return False
  
    def getVeterinarioByDni(self, dni):
        for veterinario in self.__veterinarios:
            if dni == veterinario.getDni():
                return veterinario        
    
    def modificarVeterinario(self, veterinario):

        oldVeterinario = self.getVeterinarioByDni(veterinario["dni"])
        try:
            oldVeterinario.setNombre(veterinario["nombre"])
            oldVeterinario.setDireccion(veterinario["direccion"])
            oldVeterinario.setTelefono(veterinario["telefono"])
            oldVeterinario.setMatricula(veterinario["matricula"])
            oldVeterinario.setEspecialidad(veterinario["especialidad"])
            oldVeterinario.setDisponibilidad(veterinario["disponibilidad"])
        except TypeError as e:
            print(f"Error {e}")

    def eliminarVeterinario(self, veterinario):
        try:
            self.__veterinarios.remove(veterinario)
            return True
        except TypeError as e:
            print(f"Error {e}")       

    def listarVeterinarios(self):
        for veterinario in self.__veterinarios:
            print(veterinario)

    def agregarTurno(self, turno):
        try:
            self.__turnos.append(turno)
            return True
        except:
            return False
    
    def getTurnoById(self,id):
        for turno in self.__turnos:
            if id == turno.getId():
                return turno
            
    def modificarTurno(self, turno, fecha):
        turno.setFecha(fecha)

    def eliminarTurno(self, turno):
        try:
            self.__turnos.remove(turno)
            return True
        except TypeError as e:
            print(f"Error {e}")  

    def listarTurnos(self):
        for turno in self.__turnos:
            print(turno)
    
    def listarTurnosVeterinario(self, veterinario):
        for turno in self.__turnos:
            if veterinario == turno.getVeterinario():
                print(turno)

    def listarTurnosMascota(self, mascota):
        for turno in self.__turnos:
            if mascota == turno.getMascota():
                print(turno)

    def agregarProducto(self, producto):
        try:
            self.__productos.append(producto)
            return True
        except:
            return False  

    def modificarProducto(self, producto):
            oldProducto = self.getProductoById(producto["id"])
            try:
                oldProducto.setNombre(producto["nombre"])
                oldProducto.setPrecio(producto["precio"])
                oldProducto.setStock(producto["stock"])
            except TypeError as e:
                print(f"Error {e}")

    def eliminarProducto(self, producto):
        try:
            self.__productos.remove(producto)
            return True
        except TypeError as e:
            print(f"Error {e}")

    def getProductoById(self,id):
        for producto in self.__productos:
            if id == producto.getId():
                return producto
    
    def listarProductos(self):
        for producto in self.__productos:
            print(producto)
    
    def agregarVenta(self, venta):
        try:
            self.__ventas.append(venta)
            items = venta.getItems()
            for item in items:
                producto = item.getProducto()
                producto.setStock(producto.getStock()-item.getCantidad())

            return True
        except:
            return False
            
    def listarVentas(self):
        for venta in self.__ventas:
            print(venta)
    

#--------------------------------------------------
#Menu

veterinaria = Veterinaria()

opc = ""

while opc != 0 :
    print("---------------------")
    print("1 - Registrar Cliente")
    print("2 - Modificar Cliente")
    print("3 - Eliminar Cliente")
    print("---------------------")
    print("4 - Registrar Mascota")
    print("5 - Modificar Mascota")
    print("6 - Eliminar Mascota")
    print("---------------------")
    print("7 - Registrar Veterinario")
    print("8 - Modificar Veterinario")
    print("9 - Eliminar Veterinario")
    print("---------------------")
    print("10 - Asignar Turno")
    print("11 - Modificar Turno")
    print("12 - Eliminar Turno")
    print("13 - Listado de Turnos por Veterinario")
    print("14 - Listado de Turnos por Mascota")
    print("---------------------")
    print("15 - Agregar Producto")
    print("16 - Modificar Producto")
    print("17 - Eliminar Producto")
    print("----------------------")
    print("18 - Agregar Venta")
    print("19 - Listado de Ventas")
    print("----------------------")
    print("0 - Salir")


    opc = int(input("\nIngrese la opción que desea ejecutar: "))

    if opc == 1:
        print("\nAgregar Cliente.")

        dni = strInput("Ingrese el dni: ")
        nombre = strInput("Ingrese el nombre: ")
        direccion = strInput("Ingrese la direccion: ")
        telefono = strInput("Ingrese el telefono: ")
        try:
            cliente = Cliente(dni, nombre, direccion, telefono)
        
            if veterinaria.agregarCliente(cliente): 
                print("Cliente agregado con exito")
        
        except TypeError as e:
            print(f"Error: {e}")

    elif opc == 2:
        print("\nModificar Cliente.")

        dni = strInput("Ingrese el dni: ")

        cliente = veterinaria.getClienteByDni(dni)

        if cliente:
            nuevosDatos = {
                "dni": cliente.getDni(),
                "nombre": cliente.getNombre(),
                "direccion": cliente.getDireccion(),
                "telefono": cliente.getTelefono()
            }
            print("\nEdite los campos que desee. Si los deja en blanco no se modifican.")
            for key in nuevosDatos.keys():
                nuevoDato = input(f"Ingrese {key.title()}: ")
                if nuevoDato : nuevosDatos[key] = nuevoDato
            
            veterinaria.modificarCliente(nuevosDatos)
            print("Cliente modificado con éxito")

    elif opc == 3:
        print("\nEliminar Cliente.")
        dni = strInput("Ingrese el dni: ")

        cliente = veterinaria.getClienteByDni(dni)

        if cliente:
            if veterinaria.eliminarCliente(cliente):
                print("Cliente eliminado con éxito.")
    
    elif opc == 4:
        print("\nAgregar Mascota.")
        dni = strInput("Ingrese el dni del cliente: ")

        cliente = veterinaria.getClienteByDni(dni)

        if cliente:
            nombre = strInput("Ingrese nombre: ")
            especie = strInput("Ingrese especie: ")
            raza = strInput("Ingrese raza: ")
            edad = intInput("Inrese la edad: ")

            try:
                mascota = Mascota(nombre, especie, raza, edad)
            
                if veterinaria.agregarMascota(cliente, mascota): 
                    print("Masota agregada con exito")
            
            except TypeError as e:
                print(f"Error: {e}")

    elif opc == 5:
        print("\nModificar Mascota.")
        dni = strInput("Ingrese el dni del cliente: ")
        
        cliente = veterinaria.getClienteByDni(dni)

        if cliente and len(cliente.getMascotas()):
            print(f"Lista de mascotas de {cliente.getNombre()}")
            for mascota in cliente.getMascotas():
                print(mascota)
            idMascota = intInput("Ingrese el id de la mascota a modificar: ")
            
            mascota = veterinaria.getMascotaById(idMascota)

            if mascota:
                nuevosDatos = {
                    "id": mascota.getId(),
                    "nombre": mascota.getNombre(),
                    "especie": mascota.getEspecie(),
                    "raza": mascota.getRaza(),
                    "edad": mascota.getEdad()
                }
                print("\nEdite los campos que desee. Si los deja en blanco no se modifican.")
                for key in nuevosDatos.keys():
                    if key != "id":
                        nuevoDato = input(f"Ingrese {key.title()}: ")
                        if nuevoDato : nuevosDatos[key] = nuevoDato
                
                veterinaria.modificarMascota(nuevosDatos)
                print("Mascota modificada con éxito")

    elif opc == 6:
            print("\nEliminar Mascota.")
            dni = strInput("Ingrese el dni del cliente: ")
        
            cliente = veterinaria.getClienteByDni(dni)

            if cliente and len(cliente.getMascotas()):
                print(f"Lista de mascotas de {cliente.getNombre()}")
                for mascota in cliente.getMascotas():
                    print(mascota)
                idMascota = intInput("Ingrese el id de la mascota a eliminar: ")

                mascota = veterinaria.getMascotaById(idMascota)
                if mascota:
                    if veterinaria.eliminarMascota(mascota, cliente):
                        print("Mascota eliminada con éxito.")

    elif opc == 7:
            print("\nAgregar Veterinario.")

            dni = strInput("Ingrese el dni: ")
            nombre = strInput("Ingrese el nombre: ")
            direccion = strInput("Ingrese la direccion: ")
            telefono = strInput("Ingrese el telefono: ")
            matricula = strInput("Ingrese la matricula: ")
            especialidad = strInput("Ingrese la especialidad: ")
            disponibilidad = strInput("Ingrese Disponibilidad: ")

            try:
                veterinario = Veterinario(dni, nombre, direccion, telefono, matricula, especialidad, disponibilidad)
            
                if veterinaria.agregarVeterinario(veterinario): 
                    print("Veterinario agregado con exito")
            
            except TypeError as e:
                print(f"Error: {e}")
    
    elif opc == 8:
        print("\nModificar Veterinario.")

        dni = strInput("Ingrese el dni: ")

        veterinario = veterinaria.getVeterinarioByDni(dni)

        if veterinario:
            nuevosDatos = {
                "dni": veterinario.getDni(),
                "nombre": veterinario.getNombre(),
                "direccion": veterinario.getDireccion(),
                "telefono": veterinario.getTelefono(),
                "matricula": veterinario.getMatricula(),
                "especialidad": veterinario.getEspecialidad(),
                "disponibilidad": veterinario.getDisponibilidad()
            }
            print("\nEdite los campos que desee. Si los deja en blanco no se modifican.")
            for key in nuevosDatos.keys():
                nuevoDato = input(f"Ingrese {key.title()}: ")
                if nuevoDato  : nuevosDatos[key] = nuevoDato
            
            veterinaria.modificarVeterinario(nuevosDatos)
            print("Veterinario modificado con éxito")

    elif opc == 9:
        print("\nEliminar Veterinario.")
        dni = strInput("Ingrese el dni: ")

        veterinario = veterinaria.getVeterinarioByDni(dni)

        if veterinario:
            if veterinaria.eliminarVeterinario(veterinario):
                print("Veterinario eliminado con éxito.")

    elif opc == 10:
        print("\nAsignar Turno.")

        dni = strInput("Ingrese el dni del cliente: ")
        
        cliente = veterinaria.getClienteByDni(dni)

        if cliente and len(cliente.getMascotas()):
            print(f"Lista de mascotas de {cliente.getNombre()}")
            for mascota in cliente.getMascotas():
                print(mascota)
            idMascota = intInput("Ingrese el id de la mascota: ")
            
            mascota = veterinaria.getMascotaById(idMascota)

            if mascota:
                print("Listado de veterinarios disponibles:")
                veterinaria.listarVeterinarios()
                dniVet = strInput("Ingrese el dni del veterinario: ")
                veterinario = veterinaria.getVeterinarioByDni(dniVet)
                
                if veterinario: 
                    fecha = strInput("Ingrese la fecha del turno en formato DD/MM/AAAA HH:MM: ")
                    try:
                        fechaTurno = datetime.strptime(fecha, "%d/%m/%Y %H:%M")
                    except ValueError as e:
                        print(f"Error {e}")
                    try:
                        turno = Turno(cliente, mascota, veterinario, fechaTurno)
                    
                        if veterinaria.agregarTurno(turno): 
                            print("Turno agregado con exito")
                    
                    except TypeError as e:
                        print(f"Error: {e}")
            
    elif opc == 11:
        print("\nModificar Turno.")
        veterinaria.listarTurnos()
        idTurno = intInput("Ingrese el número de turno que desea modificar: ")

        turno = veterinaria.getTurnoById(idTurno)

        if turno: 
            fecha = strInput("Ingrese la nueva fecha del turno en formato DD/MM/AAAA HH:MM : ")
            try:
                fechaTurno = datetime.strptime(fecha, "%d/%m/%Y %H:%M")
            except ValueError as e:
                print(f"Error {e}")
            veterinaria.modificarTurno(turno, fechaTurno)
            print("\nTurno modificado con exito")

    elif opc == 12:
        print("\nEliminar Turno.")
        veterinaria.listarTurnos()
        idTurno = intInput("Ingrese el número de turno que desea eliminar: ")

        turno = veterinaria.getTurnoById(idTurno)

        if turno:
            veterinaria.eliminarTurno(turno)
            print("Turno eliminado con éxito.")
            
    elif opc == 13:
        print("\nLista de turnos por Veterinario.")

        dni = strInput("Ingrese el dni: ")

        veterinario = veterinaria.getVeterinarioByDni(dni)

        if veterinario:
            veterinaria.listarTurnosVeterinario(veterinario)

    elif opc == 14:
        print("\nLista de turnos por mascota.")

        dni = strInput("Ingrese el dni del cliente: ")
        
        cliente = veterinaria.getClienteByDni(dni)

        if cliente and len(cliente.getMascotas()):
            print(f"Lista de mascotas de {cliente.getNombre()}")
            for mascota in cliente.getMascotas():
                print(mascota)
            idMascota = intInput("Ingrese el id de la mascota: ")
            
            mascota = veterinaria.getMascotaById(idMascota)

            if mascota:
                veterinaria.listarTurnosMascota(mascota)

    elif opc == 15:
        print("\nAgregar Producto.")

        nombre = strInput("Ingrese el nombre: ")
        precio = floatInput("Ingrese el precio: ")
        stock = intInput("Ingrese la cantidad ")
        try:
            producto = Producto(nombre, precio, stock)
        
            if veterinaria.agregarProducto(producto): 
                print("Producto agregado con exito")
        
        except TypeError as e:
            print(f"Error: {e}")

    elif opc == 16:
        print("\nModificar Producto.")
        veterinaria.listarProductos()
        idProducto = intInput("Ingrese el id del producto a modificar: ")

        producto = veterinaria.getProductoById(idProducto)

        if producto:
            # nuevosDatos = {
            #     "id": producto.getId(),
            #     "nombre": producto.getNombre(),
            #     "precio": producto.getPrecio(),
            #     "stock": producto.getStock()
            # }
            print("\nEdite los campos que desee. Si los deja en blanco no se modifican.")
            nuevoNombre = input("Ingrese nombre de producto: ")
            nuevoPrecio = floatInput("Ingrese precio de producto: ")
            nuevoStock = intInput("Ingrese stock de producto: ")
            nuevosDatos = {
                "id": producto.getId(),
                "nombre": nuevoNombre if nuevoNombre != "" else producto.getNombre(),
                "precio": nuevoPrecio if nuevoPrecio != "" else producto.getPrecio(),
                "stock": nuevoStock if nuevoStock !="" else producto.getStock()
            }


            # for key in nuevosDatos.keys():
            #     if key != "id":
            #         nuevoDato = input(f"Ingrese {key.title()}: ")
            #         if nuevoDato : nuevosDatos[key] = nuevoDato
            
            veterinaria.modificarProducto(nuevosDatos)
            print("Producto modificado con éxito")

    elif opc == 17:
        print("\nEliminar Producto.")
        veterinaria.listarProductos()
        idProducto = intInput("Ingrese el id del producto a eliminar: ")

        producto = veterinaria.getProductoById(idProducto)

        if producto:
            veterinaria.eliminarProducto(producto)
            print("Producto eliminado con éxito.")

    elif opc == 18:
        print("\nNueva Venta.")
        dni = strInput("Ingrese el dni del cliente: ")

        cliente = veterinaria.getClienteByDni(dni)

        if cliente:
            items = []
            op = ""
            while op != "no":
                veterinaria.listarProductos()
                
                idProducto = intInput("Ingrese el id del producto que desea agregar (0 para terminar): ")
                
                if idProducto == 0: break
                
                producto = veterinaria.getProductoById(idProducto)

                cantidad = intInput("Ingrese la cantidad: ")

                if cantidad > producto.getStock():
                    print("No hay stock suficiente")
                    continue
                try:
                    item = Item(producto, cantidad)
                    items.append(item)
                except TypeError as e:
                    print(f"Error {e}")
                
                op = strInput("Desea continuar agregando productos? si/no: ")
                
            try:         
                venta = Venta(cliente, items)
                
                if veterinaria.agregarVenta(venta): 

                    print("Venta agregada con exito")

            except TypeError as e:
                
                print(f"Error {e}")

    elif opc == 19:
        print("\nListado de Ventas.")
        veterinaria.listarVentas()
    
    elif opc == 0:
        print("...Saliendo...")
        exit()