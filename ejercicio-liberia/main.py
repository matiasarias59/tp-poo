""" ----------------- Utils ----------------- """

def strInput(msj : str) -> str:
    while True:
        try:
            txt = input(msj).strip()

            if txt:
                return txt 
            else: 
                raise ValueError("No se puede ingresar texto vacío")
        except ValueError as e:
            print(f"Ocurrió un error: {e}")    

"""-------------------------------------------"""



class Book:
    def __init__(self, title, author, isbn):
        self.__title = title
        self.__author = author
        self.__isbn = isbn
        self.__isAvilable = True
    
    def getIsbn(self) -> str:
        return self.__isbn
    
    def getState(self) -> bool:
        return self.__isAvilable
    
    def setState(self):
        self.__isAvilable = not self.__isAvilable
    
    def __str__(self):
        state = "Disponible" if self.__isAvilable else "Prestado"
        return (f"Titulo: {self.__title} - Autor: {self.__author} - ISBN: {self.__isbn} - Estado: {state}")

class Member:
    def __init__(self, dni, name, lastName):
        self.__dni = dni
        self.__name = name
        self.__lastName = lastName
        self.__books = []

    def getDni(self) -> str:
        return self.__dni

    def takeBook(self, book: Book):
        
        book.setState()
        self.__books.append(book)

    def returnBook(self, book: Book) -> bool :

        self.__books.remove(book)

        book.setState()

        return book.getState()

    def includeBook(self, book: Book) -> bool:
        
        try:
            if self.__books.index(book): return True    
        except ValueError:
            return False
        
    def showBookList(self):

        for book in self.__books:
            print(book)

    def __str__(self):
        return (f"{self.__name.title()} {self.__lastName.title()} - DNI: {self.__dni}")

class Bookshop: 
    def __init__(self):
        
        self.__members = [
            Member("30111222","carlos","garcia"),
            Member("30123456","marcelo","lopez")
        ]

        self.__books = [ 
            Book('Cien años de soledad','Gabriel García Márquez','123456789'),
            Book('El señor de los anillos','J.R.R. Tolkie','123456780'),
            Book('1984','George Orwell','123456788')
            ]

    def findBookByIsbn(self, isbn : str) -> Book:
        
        for book in self.__books:
            if book.getIsbn() == isbn:
                return book
            

    def addBook(self, book: Book) -> bool:
        
        if self.findBookByIsbn(book.getIsbn()) == None:
            self.__books.append(book)
            return True
        else:
            return False
    
    def showBookList(self, onlyAvailable : bool = False):

        if onlyAvailable:
            for book in self.__books:
                if book.getState():
                    print(book)        
        else: 
            for book in self.__books:
                
                print(book)    
                        
                    

    
    def showBookListWithMember(self):
        for book in self.__books:
                
            if book.getState():

                print(book)    
                
            else:
                print("entre a este else")
                for member in self.__members:
                    if member.includeBook(book): return member

                print(f"{book} a {member}")
            

    def findMemberByDni(self, dni : str) -> Member:

        for member in self.__members:
            if member.getDni() == dni:
                return member
            
    def addMember(self, member : Member) -> bool:

        if self.findMemberByDni(member.getDni()) == None:
            self.__members.append(member)
            return True
        else:
            return False

    def showMemberList(self):
        
        for member in self.__members:
            print("\n")
            print(member)
            print("\nLibros prestados:\n")
            member.showBookList()



"""--------------------------------------------------"""
"""----------------Inicio del menu-------------------"""
"""--------------------------------------------------"""

bookshop = Bookshop()

while (True):
    print("""
        Bienvenido a Libreria.
                
        Seleccione la opción del menú

        1 - Registar Libro
        2 - Registrar Miembro
        3 - Prestar Libro
        4 - Devolver Libro
        5 - Consultar Lista Libros
        6 - Consultar Lista Miembros
        0 - Salir   
          """)
    
    try:
        opc = int(input("Ingrese opción:  "))
    except(ValueError):
        print("Ingrese una opción válida.")
    
    match opc: 
        case 1:
            print("REGISTRAR LIBRO")

            """Solicitamos los datos para un nuevo libro"""
            title = strInput("Ingrese el nombre del libro: ") 
            author = strInput("Ingrese el autor del libro: ") 
            isbn = strInput("Ingrese el ISBN del libro: ")
            
            newBook = Book(title, author, isbn) #Instanciamos el nuevo libro

            isCreated = bookshop.addBook(newBook) #Lo agregamos a la libreria
            
            msg = "El libro se ha agregado correctamente." if isCreated else "Parece que no pudimos agregar el libro. Intenta nuevamente."
            
            print(f"\n{msg}")
            input("\nPresione una tecla para continuar...")

        case 2:
            print("REGISTRAR MIEMBRO")

            name = strInput("Ingrese el nombre: ")
            lastName = strInput("Ingrese el Apellido: ")
            dni = strInput("Ingrese el DNI: ")

            newMember = Member(dni, name, lastName)

            isCreated = bookshop.addMember(newMember) #Lo agregamos a la libreria
            
            msg = "El nuevo miembro se ha agregado correctamente." if isCreated else "Parece que no pudimos agregar el miembro. Intenta nuevamente."
            
            print(f"\n{msg}")
            input("\nPresione una tecla para continuar...")

        case 3:
            print("\nPRESTAR LIBRO")
            dni = strInput("\nIngrese el dni del miembro: ")
            member = bookshop.findMemberByDni(dni)

            if member:
                print(member)
                while True:
                    print("\nListado de Libros disponibles:\n")
                    bookshop.showBookList(True)
                    print("\nIngrese el isbn del libro a prestar: ")
                    isbn = strInput("\n--> ")
                    book = bookshop.findBookByIsbn(isbn)
                    if book:
                        member.takeBook(book)
                        print(f"Pedido exitoso.\n{book}")
                        break



        case 4:
            print("DEVOLVER LIBRO")    
            dni = strInput("\nIngrese el dni del miembro: ")
            member = bookshop.findMemberByDni(dni)

            if not member:
                print("El miembro no existe")
                continue
            print(f"\nMiembro: {member}")
            print("\nListado de libros prestados: \n")
            member.showBookList()
            print("\nIngrese el isbn del libro a devolver: ")
            isbn = strInput("\n--> ")
            book = bookshop.findBookByIsbn(isbn)
            if book :
                if member.returnBook(book):
                    print("Libro devuelto correctamente")

            else:
                print("El isbn ingresado no existe")

            
        case 5:
            print("CONSULTAR LISTA DE LIBROS CON ESTADO")
            bookshop.showBookListWithMember()
            input("\nPresione una tecla para continuar...")
        case 6:
            print("CONSULTAR LISTA DE MIEMBROS CON LIBROS")   
            bookshop.showMemberList()
            input("\nPresione una tecla para continuar...")

        case 0:
            print("Hasta luego!")
            exit()