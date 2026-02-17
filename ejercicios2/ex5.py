



class ex5 : 
        def leerdatos ( ) : 
              galones = input ( "galones" )
              return galones 


        def galones_a_litros( galones ):
            litros = galones * 3.7854
            return galones ,  litros 

        def mostrar ( galones , litros ) : 
            print( f"Galones =  { galones }" )
            print( f"Litros (L) = { litros }" )