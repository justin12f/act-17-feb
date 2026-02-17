            






class Ex2 : 
        def leerdatos ( ) : 

            password = input ( "password" )
            
            palabra = input( "Contraseña:" )


            return palabra , password 

            
        def Ex2 ( palabra , password , intentos  ) :     
            
            intentos = 0
            while palabra != password:
            
                intentos += 1
                if intentos == 5:
                    print( "Excediste las oportunidades" )
                    break