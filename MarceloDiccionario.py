def carrito_compras():
    carrito = {}  
    
    while True:
        producto = raw_input("Ingrese el nombre del producto (o 'fin' para terminar): ").strip()
        
        if producto.lower() == "fin":
            break
        
        try:
            precio = float(raw_input("Ingrese el precio de '" + producto + "': "))
        except ValueError:
            print "⚠️ Precio inválido. Intente nuevamente."
            continue
        
        carrito[producto] = precio
    
   
    print "\n🛒 Carrito de compras:"
    total = 0
    for item, precio in carrito.items():
        tupla = (item, precio)  
        print "- %s: $%.2f" % (tupla[0], tupla[1])
        total += precio
    
    print "\n💰 Total de la compra: $%.2f" % total



carrito_compras()

