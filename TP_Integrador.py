print("-- CAJA DE KIOSCO --")
while True:
    nombre = input("Ingrese nombre del cliente: ")
    if nombre.isalpha():
        break
    else:
        print("Error: solo letras.")


while True:
    cantidad = input("Ingrese cantidad de productos: ")
    if cantidad.isdigit() and int(cantidad) > 0:
        cantidad = int(cantidad)
        break
    else:
        print("Error: ingrese un número válido mayor a 0.")

total_sin_desc = 0
total_con_desc = 0


for i in range(cantidad):
   
    while True:
        precio = input(f"Producto {i+1} - Precio: ")
        if precio.isdigit():
            precio = int(precio)
            break
        else:
            print("Error: precio inválido.")

    total_sin_desc += precio

  
    while True:
        descuento = input("¿Tiene descuento? (S/N): ").lower()
        if descuento == "s" or descuento == "n":
            break
        else:
            print("Error: ingrese S o N.")

    if descuento == "s":
        precio_final = precio * 0.9
    else:
        precio_final = precio

    total_con_desc += precio_final


ahorro = total_sin_desc - total_con_desc
promedio = total_con_desc / cantidad

print("\n--RESULTADOS--")
print(f"Total sin descuentos: ${total_sin_desc}")
print(f"Total con descuentos: ${total_con_desc:.2f}")
print(f"Ahorro: ${ahorro:.2f}")
print(f"Promedio por producto: ${promedio:.2f}")
      

print("--Acceso al Campus y Menu Seguro--")


usuario_correcto = "alumno"
clave_correcta = "python123"

intentos = 0
acceso = False

while intentos < 3:
    print(f"\nIntento {intentos+1}/3")
    usuario = input("Usuario: ")
    clave = input("Clave: ")

    if usuario == usuario_correcto and clave == clave_correcta:
        print("Acceso concedido.")
        acceso = True
        break
    else:
        print("Error: credenciales inválidas.")
        intentos += 1

if not acceso:
    print("Cuenta bloqueada.")

while acceso:
    print("\n1) Estado  2) Cambiar clave  3) Mensaje  4) Salir")

    opcion = input("Opción: ")

    if not opcion.isdigit():
        print("Error: ingrese un número válido.")
        continue

    opcion = int(opcion)

    if opcion < 1 or opcion > 4:
        print("Error: opción fuera de rango.")
        continue

    if opcion == 1:
        print("Inscripto")

    elif opcion == 2:
        while True:
            nueva = input("Nueva clave: ")
            
            if len(nueva) < 6:
                print("Error: mínimo 6 caracteres.")
                continue

            confirmar = input("Confirmar clave: ")

            if nueva == confirmar:
                clave_correcta = nueva
                print("Clave cambiada correctamente.")
                break
            else:
                print("Error: las claves no coinciden.")

    elif opcion == 3:
        print("Seguí adelante, vas bien")

    elif opcion == 4:
        print("Saliendo del sistema...")
        break


print("--Agenda de Turnos con Nombres--")


lunes1 = ""
lunes2 = ""
lunes3 = ""
lunes4 = ""

martes1 = ""
martes2 = ""
martes3 = ""

while True:
    operador = input("Ingrese nombre del operador: ")
    if operador.isalpha():
        break
    else:
        print("Error: solo letras.")

while True:
    print("\n1) Reservar turno")
    print("2) Cancelar turno")
    print("3) Ver agenda del día")
    print("4) Ver resumen")
    print("5) Salir")

    opcion = input("Opción: ")

    if not opcion.isdigit():
        print("Error: número inválido.")
        continue

    opcion = int(opcion)

    if opcion == 1:
        dia = input("Día (1=Lunes, 2=Martes): ")

        if not dia.isdigit() or int(dia) not in [1, 2]:
            print("Error: día inválido.")
            continue

        dia = int(dia)
        while True:
            nombre = input("Nombre del paciente: ")
            if nombre.isalpha():
                break
            else:
                print("Error: solo letras.")

        if dia == 1:
            if nombre == lunes1 or nombre == lunes2 or nombre == lunes3 or nombre == lunes4:
                print("Error: ya existe ese nombre en Lunes.")
            else:
                if lunes1 == "":
                    lunes1 = nombre
                elif lunes2 == "":
                    lunes2 = nombre
                elif lunes3 == "":
                    lunes3 = nombre
                elif lunes4 == "":
                    lunes4 = nombre
                else:
                    print("No hay turnos disponibles en Lunes.")

        elif dia == 2:
            if nombre == martes1 or nombre == martes2 or nombre == martes3:
                print("Error: ya existe ese nombre en Martes.")
            else:
                if martes1 == "":
                    martes1 = nombre
                elif martes2 == "":
                    martes2 = nombre
                elif martes3 == "":
                    martes3 = nombre
                else:
                    print("No hay turnos disponibles en Martes.")

    elif opcion == 2:
        dia = input("Día (1=Lunes, 2=Martes): ")

        if not dia.isdigit() or int(dia) not in [1, 2]:
            print("Error: día inválido.")
            continue

        dia = int(dia)

        while True:
            nombre = input("Nombre a cancelar: ")
            if nombre.isalpha():
                break
            else:
                print("Error: solo letras.")

        if dia == 1:
            if lunes1 == nombre:
                lunes1 = ""
            elif lunes2 == nombre:
                lunes2 = ""
            elif lunes3 == nombre:
                lunes3 = ""
            elif lunes4 == nombre:
                lunes4 = ""
            else:
                print("No encontrado.")

        elif dia == 2:
            if martes1 == nombre:
                martes1 = ""
            elif martes2 == nombre:
                martes2 = ""
            elif martes3 == nombre:
                martes3 = ""
            else:
                print("No encontrado.")

    elif opcion == 3:
        dia = input("Día (1=Lunes, 2=Martes): ")

        if not dia.isdigit() or int(dia) not in [1, 2]:
            print("Error: día inválido.")
            continue

        dia = int(dia)

        if dia == 1:
            print("\n--- Lunes ---")
            print("Turno 1:", lunes1 if lunes1 != "" else "(libre)")
            print("Turno 2:", lunes2 if lunes2 != "" else "(libre)")
            print("Turno 3:", lunes3 if lunes3 != "" else "(libre)")
            print("Turno 4:", lunes4 if lunes4 != "" else "(libre)")

        else:
            print("\n--- Martes ---")
            print("Turno 1:", martes1 if martes1 != "" else "(libre)")
            print("Turno 2:", martes2 if martes2 != "" else "(libre)")
            print("Turno 3:", martes3 if martes3 != "" else "(libre)")

    elif opcion == 4:
        ocupados_lunes = 0
        ocupados_martes = 0

        if lunes1 != "": ocupados_lunes += 1
        if lunes2 != "": ocupados_lunes += 1
        if lunes3 != "": ocupados_lunes += 1
        if lunes4 != "": ocupados_lunes += 1

        if martes1 != "": ocupados_martes += 1
        if martes2 != "": ocupados_martes += 1
        if martes3 != "": ocupados_martes += 1

        print("\n--- RESUMEN ---")
        print(f"Lunes: {ocupados_lunes} ocupados, {4 - ocupados_lunes} libres")
        print(f"Martes: {ocupados_martes} ocupados, {3 - ocupados_martes} libres")

        if ocupados_lunes > ocupados_martes:
            print("Día con más turnos: Lunes")
        elif ocupados_martes > ocupados_lunes:
            print("Día con más turnos: Martes")
        else:
            print("Empate entre días")

    elif opcion == 5:
        print("Sistema cerrado.")
        break

    else:
        print("Error: opción inválida.")


print("--Escape Room: La Boveda--")

energia = 100
tiempo = 12
cerraduras_abiertas = 0
alarma = False
codigo_parcial = ""
racha_forzar = 0

while True:
    nombre = input("Nombre del agente: ")
    if nombre.isalpha():
        break
    else:
        print("Error: solo letras.")

while energia > 0 and tiempo > 0 and cerraduras_abiertas < 3:

    print("\n--- ESTADO ---")
    print(f"Energía: {energia} | Tiempo: {tiempo} | Cerraduras abiertas: {cerraduras_abiertas}")
    print("1) Forzar cerradura")
    print("2) Hackear panel")
    print("3) Descansar")

    opcion = input("Opción: ")

    if not opcion.isdigit():
        print("Error: ingrese número.")
        continue

    opcion = int(opcion)

    if opcion not in [1, 2, 3]:
        print("Error: opción inválida.")
        continue

    if opcion == 1:
        energia -= 20
        tiempo -= 2
        racha_forzar += 1

        if racha_forzar == 3:
            alarma = True
            print("¡La cerradura se trabó! Alarma activada.")
            continue

        if energia < 40:
            while True:
                riesgo = input("Riesgo (1-3): ")
                if riesgo.isdigit() and int(riesgo) in [1, 2, 3]:
                    riesgo = int(riesgo)
                    break
                else:
                    print("Error.")

            if riesgo == 3:
                alarma = True
                print("¡Se activó la alarma!")

        if not alarma:
            cerraduras_abiertas += 1
            print("Abriste una cerradura.")

    elif opcion == 2:
        energia -= 10
        tiempo -= 3
        racha_forzar = 0

        print("Hackeando...")
        for i in range(4):
            print("Progreso...")
            codigo_parcial += "A"

        if len(codigo_parcial) >= 8 and cerraduras_abiertas < 3:
            cerraduras_abiertas += 1
            print("¡Se abrió una cerradura automáticamente!")

    elif opcion == 3:
        energia += 15
        if energia > 100:
            energia = 100

        tiempo -= 1
        racha_forzar = 0

        if alarma:
            energia -= 10
            print("La alarma te desgasta (-10 energía extra).")

    if alarma and tiempo <= 3 and cerraduras_abiertas < 3:
        print("Sistema bloqueado por alarma. PERDISTE.")
        break

if cerraduras_abiertas == 3:
    print(f"\nVICTORIA, {nombre} abrió la bóveda.")
elif energia <= 0 or tiempo <= 0:
    print("\nDERROTA: te quedaste sin recursos.")


print("--Escape Room:La Arena del Gladiador--")
      

print("--- BIENVENIDO A LA ARENA ---")

while True:
    nombre = input("Nombre del Gladiador: ")
    if nombre.isalpha():
        break
    else:
        print("Error: Solo se permiten letras.")

vida_jugador = 100
vida_enemigo = 100
pociones = 3

ataque_base = 15
ataque_enemigo = 12

juego_activo = True

print("\n=== INICIO DEL COMBATE ===")

while vida_jugador > 0 and vida_enemigo > 0:

    print("\n=== NUEVO TURNO ===")
    print(f"{nombre} (HP: {vida_jugador}) vs Enemigo (HP: {vida_enemigo}) | Pociones: {pociones}")

    print("1) Ataque Pesado")
    print("2) Ráfaga Veloz")
    print("3) Curar")

    opcion = input("Opción: ")

    if not opcion.isdigit():
        print("Error: Ingrese un número válido.")
        continue

    opcion = int(opcion)

    if opcion not in [1, 2, 3]:
        print("Error: opción inválida.")
        continue

    if opcion == 1:
        daño = ataque_base

        if vida_enemigo < 20:
            daño = ataque_base * 1.5
            print("¡Golpe crítico!")

        vida_enemigo -= daño
        print(f"¡Atacaste al enemigo por {daño} de daño!")

    elif opcion == 2:
        print(">> ¡Inicias una ráfaga de golpes!")
        for i in range(3):
            vida_enemigo -= 5
            print("> Golpe conectado por 5 de daño")

    elif opcion == 3:
        if pociones > 0:
            vida_jugador += 30
            pociones -= 1
            print("Te curaste 30 puntos.")
        else:
            print("¡No quedan pociones!")

    if vida_enemigo > 0:
        vida_jugador -= ataque_enemigo
        print(f"¡El enemigo te atacó por {ataque_enemigo} de daño!")

if vida_jugador > 0:
    print(f"\n¡VICTORIA! {nombre} ha ganado la batalla.")
else:
    print("\nDERROTA. Has caído en combate.")