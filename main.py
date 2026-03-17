print("hola, soy la calculadora geometrica ")

#menu
entrada = ""
while entrada != "10":
    entrada = input("selecciona un numero: \n" \
    "1. triangulo\n" \
    "2. circulo\n" \
    "3. rectangulo\n" \
    "4. trapecio\n" \
    "5. cilindro\n" \
    "6. esfera\n" \
    "7. piramide\n" \
    "8. cono\n" \
    "9. triangulo rectangulo\n" \
    "10. salir\n" \
    "")
    if entrada == "1":
        entrada_triangulo = input("selecciona un numero:\n" \
        "1. area\n"\
        "2. perimetro\n" \
        "3. angulos\n" \
        "" )
        if entrada_triangulo == "1":
            base = float(input("base (float): "))
            altura = float(input("altura (float): "))
            area = (base * altura)/2
            print("resultado", area)

        elif entrada_triangulo == "2":
            lado_a = float(input("lado (float): "))
            lado_b = float(input("lado_b (float): "))
            lado_c = float(input("lado_c (float): "))
            perimetro = (lado_a + lado_b + lado_c)
            print("resultado", perimetro)
        
        elif entrada_triangulo == "3":
            angulo_1 = float(input("angulo_1 (float): "))
            angulo_2 = float(input("angulo (float): "))
            suma_angulos = 180-(angulo_1 + angulo_2)
            print("resultado", suma_angulos)
            
    elif entrada == "2":
        entrada_circulo = input("seleciona un numero:\n" \
        "1. area\n" \
        "2. perimetro\n" \
        "3. radio\n" \
        "")
        if entrada_circulo == "1":
            radio = float(input("radio (float): "))
            area = (3.1416 * (radio**2))
            print("resultado", area)

        elif entrada_circulo == "2":
            diametro = float(input("diametro (float): "))
            perimetro = (3.1416 * diametro)
            print("resultado", perimetro)

        elif entrada_circulo == "3":
            diametro = float(input("diametro (float): "))
            radio = (diametro /2)
            print("resultado", radio)



    elif entrada == "3":
        entrada_rectangulo = input("selecciona un numero:\n" \
        "1. area\n" \
        "2. perimetro\n" \
        "3. base\n" \
        "")
        if entrada_rectangulo == "1":
            base = float(input("base (float): "))
            altura = float(input("altura (float): "))
            area = (base * altura)
            print("resultado", area)

        elif entrada_rectangulo == "2":
            base = float(input("base (float): "))
            altura = float(input("altura (float): "))
            perimetro = 2* (base + altura)
            print("resultado", perimetro)

        elif entrada_rectangulo == "3":
            area = float(input("area (float): "))
            altura = float(input("altura (float): "))
            base = (area / altura)
            print("resultado", base)

    elif entrada == "4":
        entrada_trapecio = input("selecciona un numero:\n" \
        "1. area\n" \
        "2. perimetro\n" \
        "3. altura\n" \
        "")
        if entrada_trapecio == "1":
            base_mayor = float(input("base_mayor (float): "))
            base_menor = float(input("base_menor (float): "))
            altura = float(input("altura (float): "))
            area = (base_mayor + base_menor)*altura/2
            print("resultado", area)

        elif entrada_trapecio == "2":
            lado_a = float(input("lado_a (float): "))
            lado_b = float(input("lado_b (float): "))
            lado_c = float(input("lado_c (float): "))
            lado_d = float(input("lado_d (float): "))
            perimetro = (lado_a + lado_b + lado_c + lado_d)
            print("resultado", perimetro)

        elif entrada_trapecio == "3":
            area = float(input("area (float): "))
            base_mayor = float(input("base_mayor (float): "))
            base_menor = float(input("base_menor (float): "))
            altura = (2 * area)/(base_mayor + base_menor)
            print("resultado", altura)

    elif entrada == "5":
        entrada_cilindro = input("selecciona un numero:\n" \
        "1. volumen\n" \
        "2. area_base\n" \
        "3. altura\n" \
        "")
        if entrada_cilindro == "1":
            radio = float(input("radio (float): "))
            altura = float(input("altura (float): "))
            volumen = (3.1416 * (radio**2) * altura)
            print("resultado", volumen)

        elif entrada_cilindro == "2":
            radio = float(input("radio (float): "))
            area_base = (3.1416 * (radio**2))
            print("resultado", area_base)

        elif entrada_cilindro == "3":
            volumen = float(input("volumen (float): "))
            radio = float(input("radio (float): "))
            altura = volumen/(3.1416 * (radio**2))
            print("resultado", volumen)
    
    elif entrada == "6":    
        entrada_esfera = input("selecciona un numero:\n" \
        "1. volumen\n" \
        "2. area_superficial\n" \
        "3. radio\n" \
        "")
        if entrada_esfera == "1":
            radio = float(input("radio (float): "))
            volumen = 4/3 * (3.1416 * radio**3)
            print("resultado", volumen)

        elif entrada_esfera == "2":
            radio = float(input("radio (float): "))
            area_superficial = 4 * (3.1416 * radio**2)
            print("resuktado", area_superficial)

        elif entrada_esfera == "3":
            diametro = float(input("diametro (float): "))
            radio = (diametro/2)
            print("resultado", diametro)

    elif entrada == "7":
        entrada_piramide = input("selecciona un numero:\n" \
        "1. volumen\n" \
        "2. area_lateral\n" \
        "3. area_total\n" \
        "")
        if entrada_piramide == "1":
            area_base = float(input("area_base (float): "))
            altura = float(input("altura (float): "))
            volumen = (1/3 * area_base * altura)
            print("resultado", volumen)

        elif entrada_piramide == "2":
            perimetro_base = float(input("perimetro_base (float): "))
            apotema_piramide = float(input("apotema_piramide (float): "))
            area_lateral = (perimetro_base * apotema_piramide)/2
            print("resultado", area_lateral)

        elif entrada_piramide == "3":
            area_base = float(input("area_base (float): "))
            area_lateral = float(input("area_lateral (float): "))
            area_total = (area_base + area_lateral)
            print("resultado", area_total)

    elif entrada == "8":
        entrada_cono = input("selecciona un numero:\n" \
        "1. volumen\n" \
        "2. area_lateral\n" \
        "3. area_total\n" \
        "")
        if entrada_cono == "1":
            radio = float(input("radio: "))
            altura = float(input("altura: "))
            volumen = (1/3 * 3.1416 * (radio**2) * altura)
            print("resultado", volumen)

        elif entrada_cono == "2":
            radio = float(input("radio: "))
            generatriz = float(input("generatriz: "))
            area_lateral = (3.1416 * radio * generatriz)
            print("resutado", area_lateral)

        elif entrada_cono == "3":
            radio = float(input("radio: "))
            generatriz = float(input("generatriz: "))
            area_total = 3.1416 * radio * (radio * generatriz)
            print("resultado", area_total)

    elif entrada == "9":
        entrada_triangulo_rectangulo = input ("selecciona un numero:\n" \
        "1. area\n" \
        "2. perimetro\n" \
        "3. teorema_pitagoras\n" \
        "")
        if entrada_triangulo_rectangulo == "1":
            cateto_opuesto = float(input("cateto_opuesto: "))
            cateto_adyacente = float(input("cateto_adyacente: "))
            area = (cateto_opuesto * cateto_adyacente)/2
            print("resultado", area)

        elif entrada_triangulo_rectangulo == "2":
            lado_a = float(input("lado_a: "))
            lado_b = float(input("lado_b: "))
            lado_c = float(input("lado_c: "))
            perimetro = (lado_a + lado_b + lado_c)
            print("resutado", perimetro)

        elif entrada_triangulo_rectangulo == "3":
            lado_a = float(input("lado_a: "))
            lado_b = float(input("lado_b: "))
            teorema_pitagoras = ((lado_a**2) + (lado_b**2))**(1/2)
            print("resultado", teorema_pitagoras)

    elif entrada == "10":
        print("Gracias por utilizar la calculadora")
    
    else:
        print("opcion no valido")
