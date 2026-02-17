        

class Ex4 :

    def leerdatos ( ) : 
        n=int(input("Profundidad del pozo(pulg)="))
        u=int(input("Energía(pulg/min)="))
        d = 1
        ascenso=0
        tiempo  = 0

        return u , n , d 

    def Ex4 ( u , n , d  ) : 
        while True:
            ascenso += u #desplazamiento hacia arriba
            tiempo += 1  #Tiempo de ascenso
            if ascenso >= n:  #Si llegó a la cima sale del ciclo
                break
            ascenso -= d #Desplazamiento hacia abajo
            tiempo += 1  #Tiempo de descanso

        return ascenso , tiempo 

    def mostrar ( ascenso , tiempo ) : 
        print( f" ascenso  { ascenso } tiempo { tiempo } " )

