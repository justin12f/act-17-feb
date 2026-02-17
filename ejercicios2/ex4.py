



class ex4 : 
    def leerdatos ( ) : 
        fahrenheit = input ( " fahrenheit ")
        return fahrenheit



    def fahrenheit_a_centigrados( fahrenheit ):
        centigrados =  ( fahrenheit - 32 ) * 5 / 9
        return  fahrenheit , centigrados
  

    def mostrar ( fahrenheit , centigrados ) : 
        print(f"Grados Fahrenheit = { fahrenheit }")
        print(f"Grados Centígrados (C) = { centigrados }")