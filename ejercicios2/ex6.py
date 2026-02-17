class ex6 : 
    def leerdatos ( ) : 
        num1 = input( " num1 " )
        num2 = input( " num2 " )

        return num1 , num2 


    def calcular_distancia( num1, num2 ):
        if num1 > num2:
            distancia =  num1 - num2
        else:
            distancia =  num2 - num1


        return distancia 
    



    def mostrar ( distancia  ) : 
        print( distancia )
        