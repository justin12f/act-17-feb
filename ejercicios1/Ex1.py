            
import math


class Ex1 :
    
        def leerdatos ( ) : 



            
            x = float(input("x="))
            tolerancia = float(input("Tolerancia="))

            return x , tolerancia


        def Ex1 ( x, tolerancia  ) : 
            while True:
                valorReal = math.sin(x)
                k = 0
                aprox = 0
                aprox += ((-1)**k*x**(2*k+1))/math.factorial(2*k+1)
                k += 1
                error = math.fabs((valorReal - aprox)/valorReal) * 100
                if error < tolerancia:
                    break

            return valorReal , aprox , error
        
        def mostrar ( valorReal , aprox , error ) : 
            print("Valor real = ", valorReal)
            print("Aproximación = ", aprox)
            print("Error = ",error)