class Atributo():
    def __init__(self,nombre,precio,marca):
        self.nombre=nombre
        self.precio=precio
        self.marca=marca

        def __str__(self):
            return f"articulo: {self.nombre} Precio: {self.precio} Marca: {self.marca}"
        
        articulo1= Articulo("Sueter",50000,"Polo")
        articulo2= Articulo("cuaderno",3000,"Norma")
        articulo3= Articulo("Pantalon",90000,"Koaj")

        print(articulo1)
        print(articulo2)
        print(articulo3)

        class Electronico(Articulo):
            def __init__(self,nombre,precio,marca,garantia=6):
                super().__init__(nombre,precio,marca)
                self.garantia=garantia

        def __str__(self):
            return f"Electronico: {self.nombre} Precio: {self.precio} Marca: {self.marca} Garantia: {self.garantia}meses"
        
        computador= Electronico("Pc",1500000,"lenovo",12)

        print(computador)

        
        


        
        pass
    pass