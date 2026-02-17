




class ex3 :
        def leerdatos ( ) :
              millas = input( " millas " )
              return millas 

        def millas_a_km( millas ) :
            km =  millas * 1.609344
            return millas , km 

        def mostrar ( millas , km  ) : 
            print( f"Millas = { millas }" )
            print( f"Kilómetros (km) = { km:.5f } " )