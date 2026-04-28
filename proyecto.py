# ============================================
# SISTEMA INTELIGENTE DE ACTIVIDAD FÍSICA
# ============================================

import time
import random
import statistics
import datetime
import math
import os
import turtle

# Arreglos (punto 13)
historial = []
niveles = []
fechas = []

# ============================================
# ANIMACIÓN INICIO - PERSONA CORRIENDO CON PERRO
# ============================================

def animacion_inicio():
    pantalla = turtle.Screen()
    pantalla.bgcolor("#0a0a1a")
    pantalla.title("Sistema Inteligente de Actividad Física")
    pantalla.setup(width=700, height=500)
    pantalla.tracer(0)

    fondo = turtle.Turtle()
    fondo.hideturtle()
    fondo.speed(0)
    fondo.penup()
    fondo.color("white")
    for _ in range(60):
        fondo.goto(random.randint(-340, 340), random.randint(20, 230))
        fondo.dot(random.choice([1, 1, 2]))

    fondo.color("#FFFACD")
    fondo.goto(260, 180)
    fondo.dot(35)
    fondo.color("#0a0a1a")
    fondo.goto(272, 185)
    fondo.dot(30)

    fondo.color("#1a3a1a")
    fondo.goto(-350, -80)
    fondo.pendown()
    fondo.fillcolor("#1a3a1a")
    fondo.begin_fill()
    for _ in range(2):
        fondo.forward(700)
        fondo.right(90)
        fondo.forward(170)
        fondo.right(90)
    fondo.end_fill()
    fondo.penup()
    fondo.color("#2d5a2d")
    fondo.goto(-350, -80)
    fondo.pendown()
    fondo.width(3)
    fondo.forward(700)
    fondo.width(1)
    fondo.color("#3a7a3a")
    for x in range(-340, 350, 15):
        fondo.penup()
        fondo.goto(x, -80)
        fondo.pendown()
        fondo.goto(x + 3, -65)

    pantalla.update()

    titulo = turtle.Turtle()
    titulo.hideturtle()
    titulo.penup()
    titulo.color("#00FFFF")
    titulo.goto(0, 210)
    titulo.write("⚡ SISTEMA INTELIGENTE DE ACTIVIDAD FÍSICA ⚡",
                 align="center", font=("Arial", 13, "bold"))
    pantalla.update()

    def dibujar_persona(t, cx, cy, fase):
        t.penup(); t.color("#FFD700")
        t.goto(cx, cy + 45); t.pendown(); t.dot(18)
        t.penup(); t.color("#0a0a1a")
        t.goto(cx - 4, cy + 48); t.dot(3)
        t.goto(cx + 4, cy + 48); t.dot(3)
        t.color("#FF4444")
        t.goto(cx - 4, cy + 43); t.pendown()
        t.setheading(-60); t.circle(5, 120)
        t.penup(); t.color("#FF6600")
        t.goto(cx, cy + 35); t.pendown()
        t.width(5); t.setheading(270); t.forward(35)
        t.width(3); t.color("#FFD700")
        if fase == 0:
            t.penup(); t.goto(cx, cy + 25); t.pendown(); t.setheading(40); t.forward(22)
            t.penup(); t.goto(cx, cy + 25); t.pendown(); t.setheading(220); t.forward(22)
        else:
            t.penup(); t.goto(cx, cy + 25); t.pendown(); t.setheading(140); t.forward(22)
            t.penup(); t.goto(cx, cy + 25); t.pendown(); t.setheading(320); t.forward(22)
        t.width(4); t.color("#4444FF")
        if fase == 0:
            t.penup(); t.goto(cx, cy); t.pendown(); t.setheading(230); t.forward(20); t.setheading(280); t.forward(18)
            t.penup(); t.goto(cx, cy); t.pendown(); t.setheading(310); t.forward(20); t.setheading(260); t.forward(15)
        else:
            t.penup(); t.goto(cx, cy); t.pendown(); t.setheading(250); t.forward(20); t.setheading(280); t.forward(18)
            t.penup(); t.goto(cx, cy); t.pendown(); t.setheading(290); t.forward(20); t.setheading(260); t.forward(15)
        t.width(1)

    def dibujar_perro(t, cx, cy, fase):
        t.penup(); t.width(2); t.color("#C68642")
        t.goto(cx - 15, cy + 8); t.pendown()
        t.fillcolor("#C68642"); t.begin_fill()
        t.setheading(0); t.forward(30)
        t.setheading(90); t.forward(12)
        t.setheading(180); t.forward(30)
        t.setheading(270); t.forward(12)
        t.end_fill()
        t.penup(); t.goto(cx + 15, cy + 14); t.pendown()
        t.fillcolor("#C68642"); t.begin_fill(); t.circle(10); t.end_fill()
        t.penup(); t.color("#8B4513")
        t.goto(cx + 22, cy + 12); t.pendown()
        t.fillcolor("#8B4513"); t.begin_fill(); t.circle(5); t.end_fill()
        t.penup(); t.color("black")
        t.goto(cx + 26, cy + 17); t.dot(4)
        t.goto(cx + 19, cy + 20); t.dot(3)
        t.color("#8B4513"); t.goto(cx + 13, cy + 24); t.pendown()
        t.setheading(230); t.forward(10); t.setheading(350); t.forward(8)
        t.penup(); t.color("#C68642"); t.width(3)
        t.goto(cx - 15, cy + 14); t.pendown()
        if fase == 0:
            t.setheading(130); t.forward(14); t.setheading(160); t.forward(8)
        else:
            t.setheading(150); t.forward(14); t.setheading(120); t.forward(8)
        t.width(3); t.color("#8B4513")
        if fase == 0:
            t.penup(); t.goto(cx + 8, cy + 8); t.pendown(); t.setheading(240); t.forward(14)
            t.penup(); t.goto(cx + 2, cy + 8); t.pendown(); t.setheading(300); t.forward(14)
            t.penup(); t.goto(cx - 8, cy + 8); t.pendown(); t.setheading(260); t.forward(14)
            t.penup(); t.goto(cx - 14, cy + 8); t.pendown(); t.setheading(220); t.forward(14)
        else:
            t.penup(); t.goto(cx + 8, cy + 8); t.pendown(); t.setheading(300); t.forward(14)
            t.penup(); t.goto(cx + 2, cy + 8); t.pendown(); t.setheading(240); t.forward(14)
            t.penup(); t.goto(cx - 8, cy + 8); t.pendown(); t.setheading(220); t.forward(14)
            t.penup(); t.goto(cx - 14, cy + 8); t.pendown(); t.setheading(260); t.forward(14)
        t.width(1)

    def dibujar_correa(t, px, py, dx, dy):
        t.penup(); t.color("#AAAAAA"); t.width(2)
        t.goto(px - 5, py + 15); t.pendown()
        t.goto(dx + 20, dy + 14); t.width(1)

    runner = turtle.Turtle(); runner.hideturtle(); runner.speed(0)
    dog = turtle.Turtle(); dog.hideturtle(); dog.speed(0)
    leash = turtle.Turtle(); leash.hideturtle(); leash.speed(0)
    sparks = turtle.Turtle(); sparks.hideturtle(); sparks.speed(0)

    x_pos = -320
    fase = 0
    pasos = 0

    while x_pos < 360:
        runner.clear(); dog.clear(); leash.clear(); sparks.clear()
        sparks.penup(); sparks.width(1)
        for offset in [15, 30, 45]:
            alpha_x = x_pos - offset
            if -350 < alpha_x < 350:
                sparks.color(random.choice(["#FFFFFF", "#AAFFFF", "#FFFF88"]))
                sparks.goto(alpha_x, -60 + random.randint(-4, 4)); sparks.pendown()
                sparks.goto(alpha_x - random.randint(8, 20), -60 + random.randint(-4, 4)); sparks.penup()
        dibujar_correa(leash, x_pos, -80, x_pos - 55, -80)
        dibujar_perro(dog, x_pos - 55, -80, fase)
        dibujar_persona(runner, x_pos, -80, fase)
        pantalla.update()
        time.sleep(0.07)
        pasos += 1
        if pasos % 3 == 0:
            fase = 1 - fase
        x_pos += 8

    final = turtle.Turtle(); final.hideturtle(); final.penup()
    final.color("#00FF88"); final.goto(0, -150)
    final.write("¡Listo para entrenar! 💪", align="center", font=("Arial", 14, "bold"))
    final.color("white"); final.goto(0, -178)
    final.write("Haz clic para comenzar...", align="center", font=("Arial", 10, "normal"))
    pantalla.update()
    pantalla.exitonclick()


# ============================================
# ANIMACIÓN RESULTADO - PESA (solo MEDIA o ALTA)
# ============================================

def animacion_pesa(nivel):
    if nivel == "BAJA":
        return

    pantalla = turtle.Screen()
    pantalla.bgcolor("#0a0a1a")
    pantalla.title("¡Excelente entrenamiento!")
    pantalla.setup(width=500, height=400)
    pantalla.tracer(0)

    t = turtle.Turtle(); t.hideturtle(); t.speed(0)

    def dibujar_pesa(cx, cy, escala=1.0):
        t.clear()
        t.penup(); t.color("#C0C0C0")
        t.goto(cx - int(60 * escala), cy - int(8 * escala)); t.pendown()
        t.fillcolor("#C0C0C0"); t.begin_fill()
        for _ in range(2):
            t.forward(int(120 * escala)); t.left(90)
            t.forward(int(16 * escala)); t.left(90)
        t.end_fill()
        for lado in [-1, 1]:
            ox = cx + lado * int(63 * escala) if lado == 1 else cx - int(85 * escala)
            t.penup(); t.color("#FF4400")
            t.goto(ox, cy - int(28 * escala)); t.pendown()
            t.fillcolor("#FF4400"); t.begin_fill()
            for _ in range(2):
                t.forward(int(22 * escala)); t.left(90)
                t.forward(int(56 * escala)); t.left(90)
            t.end_fill()

    msg = turtle.Turtle(); msg.hideturtle(); msg.penup()
    if nivel == "ALTA":
        msg.color("#00FF88"); texto = "¡NIVEL ALTO! ¡Increíble! 🔥"
    else:
        msg.color("#FFD700"); texto = "¡NIVEL MEDIO! ¡Buen trabajo! 💪"
    msg.goto(0, 150)
    msg.write(texto, align="center", font=("Arial", 16, "bold"))

    for i in range(18):
        offset_y = int(20 * math.sin(i * math.pi / 3))
        escala = 1.0 + 0.08 * math.sin(i * math.pi / 3)
        dibujar_pesa(0, offset_y, escala)
        pantalla.update()
        time.sleep(0.1)

    confeti = turtle.Turtle(); confeti.hideturtle(); confeti.speed(0)
    colores = ["#FF0000", "#FFD700", "#00FF00", "#00FFFF", "#FF00FF", "#FF6600"]
    for _ in range(40):
        confeti.penup(); confeti.color(random.choice(colores))
        confeti.goto(random.randint(-230, 230), random.randint(-150, 180))
        confeti.dot(random.randint(4, 9))

    pantalla.update()
    cierre = turtle.Turtle(); cierre.hideturtle(); cierre.penup()
    cierre.color("white"); cierre.goto(0, -170)
    cierre.write("Haz clic para continuar...", align="center", font=("Arial", 10, "normal"))
    pantalla.update()
    pantalla.exitonclick()


# ============================================
# FUNCIONES BUILT-IN VISIBLES (punto 10)
# ============================================

def mostrar_tipos(minutos, dias):
    """Muestra los tipos de datos usados — punto 6"""
    # int
    total: int = minutos * dias
    # float: calorías estimadas
    calorias: float = round(total * 5.5, 2)
    # bool: cumple recomendación mínima OMS
    cumple_oms: bool = total >= 150
    # str: mensaje
    estado: str = "Activo" if cumple_oms else "Insuficiente"

    print("\n--- TIPOS DE DATOS ---")
    print(f"Total (int):        {total} minutos")
    print(f"Calorías (float):   {calorias} kcal aprox.")
    print(f"Cumple OMS (bool):  {cumple_oms}")
    print(f"Estado (str):       {estado}")

    return calorias, cumple_oms


def evaluar_con_logicos(minutos, dias):
    """Operadores aritméticos, comparación y lógicos — punto 8"""
    total = minutos * dias          # aritmético *
    diferencia = total - 150        # aritmético -
    porcentaje = (total / 300) * 100  # aritmético / y *
    porcentaje = round(porcentaje, 1)  # función built-in round (punto 10)

    # Operadores de comparación y lógicos (punto 8)
    es_bueno = total >= 150 and total <= 420     # and
    es_extremo = total < 50 or total > 500       # or
    no_sedentario = not (total < 100)            # not

    print("\n--- ANÁLISIS DETALLADO ---")
    print(f"Minutos x Días:     {minutos} x {dias} = {total}")
    print(f"Diferencia vs OMS:  {total} - 150 = {diferencia} min")
    print(f"% de meta máxima:   {porcentaje}%")
    print(f"Rango saludable:    {es_bueno}   (total >= 150 and total <= 420)")
    print(f"Nivel extremo:      {es_extremo}  (total < 50 or total > 500)")
    print(f"No sedentario:      {no_sedentario}  (not total < 100)")

    return total


# ============================================
# FUNCIONES NUEVAS (punto 16)
# ============================================

def imc_recomendacion(peso: float, altura: float) -> str:
    """Función nueva 1: calcula IMC y da recomendación"""
    try:
        if peso <= 0 or altura <= 0:
            return "Datos inválidos"
        imc: float = round(peso / (altura ** 2), 2)
        print(f"\n🏋️  IMC calculado: {imc}")
        if imc < 18.5:
            categoria = "Bajo peso — aumenta la ingesta calórica"
        elif imc < 25.0:
            categoria = "Normal — ¡mantén el ritmo!"
        elif imc < 30.0:
            categoria = "Sobrepeso — incrementa actividad cardio"
        else:
            categoria = "Obesidad — consulta a un especialista"
        return categoria
    except:
        return "Error al calcular IMC"


def racha_activa() -> int:
    """Función nueva 2: cuenta semanas consecutivas en nivel MEDIA o ALTA"""
    try:
        racha: int = 0
        for n in niveles:           # for (punto 9) + len built-in implícito
            if n == "MEDIA" or n == "ALTA":   # or (punto 8)
                racha += 1
            else:
                racha = 0
        return racha
    except:
        return 0


def meta_semanal(objetivo: int = 300) -> str:
    """Función nueva 3: compara promedio del historial contra una meta"""
    try:
        if len(historial) == 0:     # len built-in (punto 10)
            return "Sin datos aún"
        prom: float = round(statistics.mean(historial), 1)  # float + mean
        diferencia: int = objetivo - int(prom)
        cumple: bool = prom >= objetivo                      # bool (punto 6)
        if cumple:
            return f"✅ Meta cumplida. Promedio {prom} min >= {objetivo} min"
        else:
            return f"⚠️  Te faltan {diferencia} min/semana para alcanzar {objetivo} min"
    except:
        return "Error al calcular meta"


# ============================================
# FUNCIONES DEL SISTEMA
# ============================================

def animacion():
    print("\nSimulación de entrenamiento...\n")
    time.sleep(1)
    ancho = 40
    for i in range(ancho):          # for + range built-in (punto 10)
        os.system("cls" if os.name == "nt" else "clear")
        linea = " " * i + "🏃‍♂️"
        print(linea)
        print("_" * ancho)
        time.sleep(0.05)
    print("\n🏁 Entrenamiento completado\n")
    time.sleep(1)


def pedir_numero(mensaje, minimo, maximo):
    while True:                     # while (punto 9)
        try:
            valor = int(input(mensaje))   # int, input built-in (punto 10)
            if minimo <= valor <= maximo:
                return valor
            else:
                print("Valor fuera de rango.")
        except:
            print("Error: Ingresa un número válido.")


def calcular_nivel(minutos, dias):
    total = minutos * dias          # operador * (punto 8)
    if total < 150:                 # if/else + comparación (puntos 7 y 8)
        nivel = "BAJA"
    elif total <= 300:
        nivel = "MEDIA"
    else:
        nivel = "ALTA"
    return total, nivel


def recomendacion(nivel):
    if nivel == "BAJA":             # == comparación (punto 8)
        return "Debes aumentar tu actividad."
    elif nivel == "MEDIA":
        return "Buen trabajo, sigue así."
    else:
        return "Excelente condición física."


def promedio():
    try:
        return round(statistics.mean(historial), 2)   # round built-in (punto 10)
    except:
        return 0


def mejor():
    try:
        return max(historial)       # max built-in (punto 10)
    except:
        return 0


def peor():
    try:
        return min(historial)       # min built-in (punto 10)
    except:
        return 0


def motivacion():
    frases = [
        "¡Sigue adelante!",
        "No te rindas 💪",
        "Disciplina diaria",
        "Eres fuerte",
        "Vamos con todo"
    ]
    return random.choice(frases)


def guardar(total, nivel):
    try:
        historial.append(total)
        niveles.append(nivel)
        fechas.append(datetime.datetime.now().strftime("%d/%m/%Y"))
    except:
        print("Error al guardar datos")


def mostrar_historial():
    print("\n===== HISTORIAL =====")
    for i in range(len(historial)):    # for + range + len (puntos 9 y 10)
        print(f"Semana {i+1}: {historial[i]} min | {niveles[i]} | {fechas[i]}")


def grafica():
    print("\n📊 PROGRESO DE ACTIVIDAD FÍSICA\n")
    if len(historial) == 0:
        print("No hay datos.")
        return
    for i, valor in enumerate(historial):   # enumerate built-in (punto 10)
        barras = "💪" * (valor // 20)        # // operador aritmético (punto 8)
        print(f"Semana {i+1}: {barras} ({valor} min)")


# ============================================
# PROGRAMA PRINCIPAL
# ============================================

def main():
    animacion_inicio()

    print("======================================")
    print(" SISTEMA INTELIGENTE DE ACTIVIDAD FÍSICA ")
    print("======================================")

    # Datos IMC una sola vez al inicio (función nueva 1)
    try:
        print("\n--- DATOS CORPORALES ---")
        peso = float(input("Tu peso en kg (ej. 65.5): "))      # float (punto 6)
        altura = float(input("Tu altura en metros (ej. 1.70): "))
        resultado_imc = imc_recomendacion(peso, altura)
        print(f"Recomendación IMC: {resultado_imc}")
    except:
        print("Datos corporales omitidos.")

    continuar = "s"

    while continuar == "s":         # while (punto 9)
        try:
            minutos = pedir_numero("Minutos por día (1-300): ", 1, 300)
            dias = pedir_numero("Días por semana (1-7): ", 1, 7)

            animacion()

            # Tipos de datos (punto 6)
            calorias, cumple_oms = mostrar_tipos(minutos, dias)

            # Operadores lógicos y aritméticos (punto 8)
            total = evaluar_con_logicos(minutos, dias)

            total, nivel = calcular_nivel(minutos, dias)
            mensaje = recomendacion(nivel)

            guardar(total, nivel)

            print("\n===== RESULTADO =====")
            print("Total semanal:", total)
            print("Nivel:", nivel)
            print(f"Calorías aprox.: {calorias} kcal")
            print(f"Cumple OMS:      {cumple_oms}")
            print("Recomendación:", mensaje)
            print("Motivación:", motivacion())

            # Función nueva 2: racha
            racha = racha_activa()
            print(f"Racha activa:    {racha} semana(s) consecutivas")

            animacion_pesa(nivel)

            continuar = input("\n¿Continuar? (s/n): ").lower()

            if continuar not in ["s", "n"]:
                print("Opción no válida.")
                break

        except:
            print("Error general en el sistema.")

    mostrar_historial()

    print("\n===== ESTADÍSTICAS =====")
    print("Promedio:", promedio())
    print("Mejor semana:", mejor())
    print("Peor semana:", peor())

    # Función nueva 3: meta semanal
    print(meta_semanal())

    grafica()


# Ejecutar
main()