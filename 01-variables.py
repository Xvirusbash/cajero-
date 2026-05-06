saldo=2000
print ("1. Ingreso de dinero")
print("2. Retiro de dinero")
print("3. Mostrar dinero")
print("4. Salir")

seleccion = float  (input("Elija una de las opciones..."))

if seleccion==1:
    ingreso = float(input("Dinero a ingresar: "))
    saldo += ingreso
    print(f"Nuevo saldo en la cuenta es : {saldo}")
elif seleccion==2:
    salida = float(input("Dinero a retirar :"))
    if salida>saldo:
        print("Saldo insuficiente..")
    else:
        saldo-=salida
        print(f"Tu saldo restante es : {saldo}")
elif seleccion==3:
    print(f"Tu saldo actual es {saldo}")
elif seleccion==4:
    print("Haz salido del menu: FIN")
else:
    seleccion<5
    print("Numero invalido, intente de nuevo")
    