# ============================================
# ADÁN - IMPORTACIONES, VARIABLES Y BASES DE DATOS
# ============================================
import tkinter as tk
from tkinter import messagebox, ttk
import sqlite3
import csv
import hashlib
import random
import statistics
import datetime
import os

historial = []
niveles = []
fechas = []
usuarios = {"Giovani": hashlib.sha256("1234".encode()).hexdigest()}
usuario_activo = ""


def crear_base_datos_actividad():
    try:
        conn = sqlite3.connect("actividad_fisica.db")
        cursor = conn.cursor()
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS registros (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                fecha TEXT,
                minutos INTEGER,
                nivel TEXT,
                calorias REAL
            )
        """)
        conn.commit()
        conn.close()
    except Exception as e:
        print(f"Error: {e}")

def crear_base_datos_usuarios():
    try:
        conn = sqlite3.connect("usuarios.db")
        cursor = conn.cursor()
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS usuarios (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                usuario TEXT UNIQUE,
                contrasena TEXT,
                fecha_registro TEXT
            )
        """)
        conn.commit()
        conn.close()
    except Exception as e:
        print(f"Error: {e}")

def crear_base_datos_metas():
    try:
        conn = sqlite3.connect("metas.db")
        cursor = conn.cursor()
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS metas (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                fecha TEXT,
                objetivo_minutos INTEGER,
                objetivo_calorias REAL,
                cumplida INTEGER
            )
        """)
        conn.commit()
        conn.close()
    except Exception as e:
        print(f"Error: {e}")

def guardar_en_db_actividad(fecha, minutos, nivel, calorias):
    try:
        conn = sqlite3.connect("actividad_fisica.db")
        cursor = conn.cursor()
        cursor.execute("INSERT INTO registros (fecha, minutos, nivel, calorias) VALUES (?, ?, ?, ?)",
                       (fecha, minutos, nivel, calorias))
        conn.commit()
        conn.close()
    except Exception as e:
        print(f"Error: {e}")

def guardar_en_db_usuarios(usuario, contrasena):
    try:
        conn = sqlite3.connect("usuarios.db")
        cursor = conn.cursor()
        cursor.execute("INSERT INTO usuarios (usuario, contrasena, fecha_registro) VALUES (?, ?, ?)",
                       (usuario, contrasena, datetime.datetime.now().strftime("%d/%m/%Y %H:%M")))
        conn.commit()
        conn.close()
    except Exception as e:
        print(f"Error: {e}")

def guardar_en_db_metas(fecha, objetivo_minutos, objetivo_calorias, cumplida):
    try:
        conn = sqlite3.connect("metas.db")
        cursor = conn.cursor()
        cursor.execute("INSERT INTO metas (fecha, objetivo_minutos, objetivo_calorias, cumplida) VALUES (?, ?, ?, ?)",
                       (fecha, objetivo_minutos, objetivo_calorias, cumplida))
        conn.commit()
        conn.close()
    except Exception as e:
        print(f"Error: {e}")

def exportar_csv():
    try:
        conn = sqlite3.connect("actividad_fisica.db")
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM registros")
        filas = cursor.fetchall()
        conn.close()
        archivo_csv = "actividad_fisica.csv"
        with open(archivo_csv, "w", newline="", encoding="utf-8") as archivo:
            escritor = csv.writer(archivo)
            escritor.writerow(["ID", "Fecha", "Minutos", "Nivel", "Calorias"])
            escritor.writerows(filas)
        try:
            os.startfile(archivo_csv)
            messagebox.showinfo("Exito", "Archivo CSV generado y abierto en Excel.")
        except:
            messagebox.showinfo("Exito", f"Archivo CSV generado: {archivo_csv}")
    except Exception as e:
        messagebox.showerror("Error", f"Error al exportar CSV: {e}")

# ============================================
# GIOVANI - GUARDAR DATOS, SEGURIDAD Y FUNCIONES
# ============================================

def encriptar(contrasena):
    return hashlib.sha256(contrasena.encode()).hexdigest()

def calcular_nivel(minutos, dias):
    total = minutos * dias
    if total < 150:
        nivel = "BAJA"
    elif total <= 300:
        nivel = "MEDIA"
    else:
        nivel = "ALTA"
    return total, nivel

def imc_recomendacion(peso, altura):
    try:
        if peso <= 0 or altura <= 0:
            return "Error: Los valores deben ser mayores a 0"
        if peso > 300:
            return "Error: Peso maximo permitido: 300 kg"
        if altura > 2.5:
            return "Error: Altura maxima permitida: 2.5 m"
        imc = round(peso / (altura ** 2), 2)
        if imc < 18.5:
            return f"IMC: {imc} - Bajo peso: aumenta la ingesta calorica"
        elif imc < 25.0:
            return f"IMC: {imc} - Normal: manten el ritmo!"
        elif imc < 30.0:
            return f"IMC: {imc} - Sobrepeso: incrementa actividad cardio"
        else:
            return f"IMC: {imc} - Obesidad: consulta a un especialista"
    except:
        return "Error al calcular IMC"

def recomendacion(nivel):
    if nivel == "BAJA":
        return "Debes aumentar tu actividad."
    elif nivel == "MEDIA":
        return "Buen trabajo, sigue asi."
    else:
        return "Excelente condicion fisica."

def motivacion():
    frases = ["Sigue adelante!", "No te rindas", "Disciplina diaria", "Eres fuerte", "Vamos con todo"]
    return random.choice(frases)

def racha_activa():
    racha = 0
    for n in niveles:
        if n == "MEDIA" or n == "ALTA":
            racha += 1
        else:
            racha = 0
    return racha

def meta_semanal(objetivo=300):
    if len(historial) == 0:
        return "Sin datos aun"
    prom = round(statistics.mean(historial), 1)
    diferencia = objetivo - int(prom)
    cumple = prom >= objetivo
    if cumple:
        return f"Meta cumplida. Promedio {prom} min >= {objetivo} min"
    else:
        return f"Te faltan {diferencia} min/semana para alcanzar {objetivo} min"

def promedio():
    try:
        return round(statistics.mean(historial), 2)
    except:
        return 0

def mejor():
    try:
        return max(historial)
    except:
        return 0

def peor():
    try:
        return min(historial)
    except:
        return 0

def validar_rango_while(valor_str, minimo, maximo):
    """
    Funcion que usa while para validar que un valor este dentro de un rango.
    Retorna el valor entero validado o None si es invalido.
    """
    intentos = 3
    while intentos > 0:
        try:
            valor = int(valor_str)
            if minimo <= valor <= maximo:
                return valor
            else:
                intentos -= 1
        except:
            intentos -= 1
    return None

# ============================================
# ORLANDO - LOGIN Y REGISTRO
# ============================================

class VentanaLogin:
    def __init__(self, root):
        self.root = root
        self.root.title("Login - Actividad Fisica")
        self.root.configure(bg="#0d1117")
        self.root.state("zoomed")
        self.root.resizable(True, True)

        # Frame principal centrado
        main_frame = tk.Frame(root, bg="#0d1117")
        main_frame.place(relx=0.5, rely=0.5, anchor="center")

        # ===== CANVAS CON LOGO DE ACTIVIDAD FISICA =====
        canvas = tk.Canvas(main_frame, width=200, height=180, bg="#0d1117", highlightthickness=0)
        canvas.pack(pady=(0, 15))

        # Dibujar persona corriendo (stick figure animado)
        # Cabeza
        canvas.create_oval(85, 20, 115, 50, fill="#00E5FF", outline="#00E5FF", width=2)
        # Cuerpo
        canvas.create_line(100, 50, 100, 100, fill="#00E5FF", width=4)
        # Brazo izquierdo (adelante)
        canvas.create_line(100, 65, 70, 50, fill="#00E5FF", width=4)
        # Brazo derecho (atras)
        canvas.create_line(100, 65, 130, 80, fill="#00E5FF", width=4)
        # Pierna izquierda (corriendo adelante)
        canvas.create_line(100, 100, 75, 130, fill="#00E5FF", width=4)
        canvas.create_line(75, 130, 60, 120, fill="#00E5FF", width=4)
        # Pierna derecha (atras)
        canvas.create_line(100, 100, 125, 130, fill="#00E5FF", width=4)
        canvas.create_line(125, 130, 145, 140, fill="#00E5FF", width=4)

        # Mancuerna en la mano derecha
        canvas.create_line(125, 75, 155, 70, fill="#FFD700", width=5)
        canvas.create_oval(150, 60, 165, 80, fill="#FFD700", outline="#FFD700")
        canvas.create_oval(115, 65, 130, 85, fill="#FFD700", outline="#FFD700")

        # Linea de movimiento (efecto velocidad)
        canvas.create_line(30, 145, 170, 145, fill="#444", width=2, dash=(5, 5))
        canvas.create_line(40, 155, 160, 155, fill="#333", width=1, dash=(3, 7))

        # Titulo
        tk.Label(main_frame, text="SISTEMA DE ACTIVIDAD FISICA",
                 font=("Arial", 22, "bold"), bg="#0d1117", fg="#00E5FF").pack(pady=10)
        tk.Label(main_frame, text="Registra tu progreso, alcanza tus metas",
                 font=("Arial", 11), bg="#0d1117", fg="#888").pack(pady=(0, 20))

        # Frame del formulario
        frame = tk.Frame(main_frame, bg="#161b22", padx=40, pady=30, relief="ridge", bd=2)
        frame.pack(pady=10, padx=20, fill="both", expand=True)

        tk.Label(frame, text="Usuario:", font=("Arial", 12), bg="#161b22", fg="white").pack(anchor="w")
        self.entry_usuario = tk.Entry(frame, font=("Arial", 12), width=28, bg="#0d1117", fg="white", 
                                       insertbackground="white", relief="flat", highlightthickness=1,
                                       highlightbackground="#444", highlightcolor="#00E5FF")
        self.entry_usuario.pack(pady=5, fill="x", ipady=5)

        tk.Label(frame, text="Contrasena:", font=("Arial", 12), bg="#161b22", fg="white").pack(anchor="w", pady=(15,0))
        self.entry_contrasena = tk.Entry(frame, font=("Arial", 12), width=28, show="*", bg="#0d1117", fg="white",
                                          insertbackground="white", relief="flat", highlightthickness=1,
                                          highlightbackground="#444", highlightcolor="#00E5FF")
        self.entry_contrasena.pack(pady=5, fill="x", ipady=5)

        btn_frame = tk.Frame(frame, bg="#161b22")
        btn_frame.pack(pady=20)
        tk.Button(btn_frame, text="Iniciar Sesion", font=("Arial", 11, "bold"),
                  bg="#00E5FF", fg="#0d1117", width=14, height=1, command=self.iniciar_sesion,
                  cursor="hand2", relief="flat", activebackground="#00FFFF", activeforeground="#0d1117").pack(side="left", padx=5)
        tk.Button(btn_frame, text="Registrar", font=("Arial", 11),
                  bg="#FFD700", fg="#0d1117", width=12, height=1, command=self.registrar,
                  cursor="hand2", relief="flat", activebackground="#FFE44D", activeforeground="#0d1117").pack(side="left", padx=5)
        self.intentos = 3

    def centrar_ventana(self):
        pass
    def iniciar_sesion(self):
        global usuario_activo
        usuario = self.entry_usuario.get().strip()
        contrasena = self.entry_contrasena.get().strip()
        if usuario in usuarios and usuarios[usuario] == encriptar(contrasena):
            usuario_activo = usuario
            messagebox.showinfo("Bienvenido", f"Bienvenido, {usuario}!")
            self.root.destroy()
            self.abrir_ventana_principal()
        else:
            self.intentos -= 1
            if self.intentos > 0:
                messagebox.showerror("Error", f"Datos incorrectos. Intentos: {self.intentos}")
            else:
                messagebox.showerror("Acceso Denegado", "Demasiados intentos fallidos.")
                self.root.destroy()
    def registrar(self):
        ventana_reg = tk.Toplevel(self.root)
        ventana_reg.title("Registro")
        ventana_reg.geometry("300x220")
        ventana_reg.configure(bg="#1a1a2e")
        ventana_reg.resizable(True, True)
        ventana_reg.transient(self.root)
        ventana_reg.grab_set()
        tk.Label(ventana_reg, text="Nuevo Usuario:", font=("Arial", 10), bg="#1a1a2e", fg="white").pack(pady=(15,3))
        entry_nuevo_usuario = tk.Entry(ventana_reg, font=("Arial", 10), width=20)
        entry_nuevo_usuario.pack()
        tk.Label(ventana_reg, text="Nueva Contrasena:", font=("Arial", 10), bg="#1a1a2e", fg="white").pack(pady=(10,3))
        entry_nueva_contrasena = tk.Entry(ventana_reg, font=("Arial", 10), width=20, show="*")
        entry_nueva_contrasena.pack()
        def guardar_registro():
            nuevo_usuario = entry_nuevo_usuario.get().strip()
            nueva_contrasena = entry_nueva_contrasena.get().strip()
            if not nuevo_usuario or not nueva_contrasena:
                messagebox.showerror("Error", "Completa todos los campos.")
                return
            if nuevo_usuario in usuarios:
                messagebox.showerror("Error", "Ese usuario ya existe.")
                return
            usuarios[nuevo_usuario] = encriptar(nueva_contrasena)
            guardar_en_db_usuarios(nuevo_usuario, encriptar(nueva_contrasena))
            messagebox.showinfo("Exito", f"Usuario '{nuevo_usuario}' registrado.")
            ventana_reg.destroy()
        tk.Button(ventana_reg, text="Registrar", font=("Arial", 10, "bold"),
                  bg="#00FF88", fg="#1a1a2e", width=12, command=guardar_registro).pack(pady=15)
    def abrir_ventana_principal(self):
        root = tk.Tk()
        app = VentanaPrincipal(root)
        root.mainloop()

# ============================================
# JAIRO - VENTANA PRINCIPAL
# ============================================

class VentanaPrincipal:
    def __init__(self, root):
        self.root = root
        self.root.title("Actividad Fisica")
        self.root.geometry("550x580")
        self.root.configure(bg="#0a0a1a")
        self.root.resizable(True, True)
        self.centrar_ventana()
        tk.Label(root, text="ACTIVIDAD FISICA",
                 font=("Arial", 14, "bold"), bg="#0a0a1a", fg="#00FFFF").pack(pady=8)
        self.frame_principal = tk.Frame(root, bg="#1a1a2e", padx=15, pady=15)
        self.frame_principal.pack(padx=15, pady=8, fill="both", expand=True)
        self.mostrar_datos_corporales()
    def centrar_ventana(self):
        self.root.update_idletasks()
        width = self.root.winfo_width()
        height = self.root.winfo_height()
        x = (self.root.winfo_screenwidth() // 2) - (width // 2)
        y = (self.root.winfo_screenheight() // 2) - (height // 2)
        self.root.geometry(f'{width}x{height}+{x}+{y}')
    def mostrar_datos_corporales(self):
        for widget in self.frame_principal.winfo_children():
            widget.destroy()
        tk.Label(self.frame_principal, text="DATOS CORPORALES", font=("Arial", 12, "bold"),
                 bg="#1a1a2e", fg="#FFD700").pack(pady=5)
        frame_peso = tk.Frame(self.frame_principal, bg="#1a1a2e")
        frame_peso.pack(pady=3, fill="x")
        tk.Label(frame_peso, text="Peso (kg):", font=("Arial", 10), bg="#1a1a2e", fg="white", width=12, anchor="e").pack(side="left")
        self.entry_peso = tk.Entry(frame_peso, font=("Arial", 10), width=15)
        self.entry_peso.pack(side="left", padx=8)
        frame_altura = tk.Frame(self.frame_principal, bg="#1a1a2e")
        frame_altura.pack(pady=3, fill="x")
        tk.Label(frame_altura, text="Altura (m):", font=("Arial", 10), bg="#1a1a2e", fg="white", width=12, anchor="e").pack(side="left")
        self.entry_altura = tk.Entry(frame_altura, font=("Arial", 10), width=15)
        self.entry_altura.pack(side="left", padx=8)
        frame_genero = tk.Frame(self.frame_principal, bg="#1a1a2e")
        frame_genero.pack(pady=5, fill="x")
        tk.Label(frame_genero, text="Genero:", font=("Arial", 10), bg="#1a1a2e", fg="white", width=12, anchor="e").pack(side="left")
        self.genero_var = tk.StringVar(value="Masculino")
        tk.Radiobutton(frame_genero, text="Masculino", variable=self.genero_var, value="Masculino",
                       bg="#1a1a2e", fg="white", selectcolor="#444", font=("Arial", 9)).pack(side="left", padx=3)
        tk.Radiobutton(frame_genero, text="Femenino", variable=self.genero_var, value="Femenino",
                       bg="#1a1a2e", fg="white", selectcolor="#444", font=("Arial", 9)).pack(side="left", padx=3)
        self.label_imc = tk.Label(self.frame_principal, text="", font=("Arial", 10, "bold"),
                                   bg="#1a1a2e", fg="#00FF88", wraplength=400)
        self.label_imc.pack(pady=5)
        tk.Button(self.frame_principal, text="Calcular IMC", font=("Arial", 10, "bold"),
                  bg="#00FFFF", fg="#1a1a2e", width=15, command=self.calcular_imc).pack(pady=5)
        tk.Frame(self.frame_principal, bg="#444", height=2).pack(fill="x", pady=8)
        tk.Label(self.frame_principal, text="MENU", font=("Arial", 12, "bold"),
                 bg="#1a1a2e", fg="#FFD700").pack(pady=5)
        btn_frame = tk.Frame(self.frame_principal, bg="#1a1a2e")
        btn_frame.pack(pady=5)
        tk.Button(btn_frame, text="Registrar Actividad", font=("Arial", 11, "bold"),
                  bg="#00FF88", fg="#1a1a2e", width=22, height=2,
                  command=self.abrir_registro_actividad).pack(pady=3)
        tk.Button(btn_frame, text="Formularios", font=("Arial", 11, "bold"),
                  bg="#FFD700", fg="#1a1a2e", width=22, height=2,
                  command=self.abrir_formularios).pack(pady=3)
        tk.Button(btn_frame, text="Historial y Estadisticas", font=("Arial", 11, "bold"),
                  bg="#4444FF", fg="white", width=22, height=2,
                  command=self.abrir_historial).pack(pady=3)
        tk.Button(btn_frame, text="Salir", font=("Arial", 11, "bold"),
                  bg="#FF4444", fg="white", width=22, height=2,
                  command=self.salir).pack(pady=3)
    def calcular_imc(self):
        try:
            peso = float(self.entry_peso.get())
            altura = float(self.entry_altura.get())
            if peso <= 0 or altura <= 0:
                messagebox.showerror("Error", "Los valores deben ser mayores a 0")
                return
            if peso > 300:
                messagebox.showerror("Error", "Peso maximo: 300 kg")
                return
            if altura > 2.5:
                messagebox.showerror("Error", "Altura maxima: 2.5 m")
                return
            resultado = imc_recomendacion(peso, altura)
            genero = self.genero_var.get()
            self.label_imc.config(text=f"{resultado} | Genero: {genero}")
        except ValueError:
            messagebox.showerror("Error", "Ingresa valores numericos validos.")
    def abrir_registro_actividad(self):
        VentanaRegistroActividad(self.root)
    def abrir_formularios(self):
        VentanaFormularios(self.root)
    def abrir_historial(self):
        VentanaHistorial(self.root)
    def salir(self):
        if messagebox.askyesno("Salir", f"Cerrar sesion, {usuario_activo}?"):
            exportar_csv()
            messagebox.showinfo("Despedida", f"Hasta pronto, {usuario_activo}!")
            self.root.destroy()

# ============================================
# TADEO - ACTIVIDADES, FORMULARIOS E HISTORIAL
# ============================================

class VentanaRegistroActividad:
    def __init__(self, parent):
        self.ventana = tk.Toplevel(parent)
        self.ventana.title("Registrar Actividad")
        self.ventana.geometry("500x600")
        self.ventana.configure(bg="#0a0a1a")
        self.ventana.resizable(True, True)
        self.ventana.transient(parent)
        self.ventana.grab_set()
        self.centrar_ventana()
        tk.Label(self.ventana, text="REGISTRAR ACTIVIDAD",
                 font=("Arial", 13, "bold"), bg="#0a0a1a", fg="#00FF88").pack(pady=10)
        frame = tk.Frame(self.ventana, bg="#1a1a2e", padx=15, pady=15)
        frame.pack(padx=15, pady=8, fill="both", expand=True)
        tk.Label(frame, text="Minutos por dia (1-300):", font=("Arial", 10),
                 bg="#1a1a2e", fg="white").pack(anchor="w")
        self.entry_minutos = tk.Entry(frame, font=("Arial", 10), width=25)
        self.entry_minutos.pack(pady=3, fill="x")
        tk.Label(frame, text="Dias por semana (1-7):", font=("Arial", 10),
                 bg="#1a1a2e", fg="white").pack(anchor="w", pady=(8,0))
        self.entry_dias = tk.Entry(frame, font=("Arial", 10), width=25)
        self.entry_dias.pack(pady=3, fill="x")
        tk.Label(frame, text="Tipo de ejercicio:", font=("Arial", 10),
                 bg="#1a1a2e", fg="white").pack(anchor="w", pady=(8,0))
        self.combo_tipo = ttk.Combobox(frame, font=("Arial", 10), width=23, state="readonly")
        self.combo_tipo['values'] = ("Caminar", "Correr", "Natacion", "Ciclismo", "Gimnasio", "Yoga", "Otro")
        self.combo_tipo.current(0)
        self.combo_tipo.pack(pady=3, fill="x")
        frame_check = tk.Frame(frame, bg="#1a1a2e")
        frame_check.pack(pady=5, fill="x")
        tk.Label(frame_check, text="Opciones:", font=("Arial", 10), bg="#1a1a2e", fg="white").pack(anchor="w")
        self.check_calentamiento = tk.BooleanVar()
        tk.Checkbutton(frame_check, text="Incluir calentamiento", variable=self.check_calentamiento,
                       bg="#1a1a2e", fg="white", selectcolor="#444", font=("Arial", 9)).pack(anchor="w")
        self.check_estiramiento = tk.BooleanVar()
        tk.Checkbutton(frame_check, text="Incluir estiramiento", variable=self.check_estiramiento,
                       bg="#1a1a2e", fg="white", selectcolor="#444", font=("Arial", 9)).pack(anchor="w")
        tk.Button(frame, text="Calcular y Analizar", font=("Arial", 11, "bold"),
                  bg="#00FF88", fg="#1a1a2e", width=20, command=self.calcular).pack(pady=10)
        self.frame_resultados = tk.Frame(frame, bg="#0d1b2a", padx=10, pady=10, relief="ridge", bd=2)
        self.frame_resultados.pack(fill="both", expand=True, pady=5)
        scrollbar = tk.Scrollbar(self.frame_resultados)
        scrollbar.pack(side="right", fill="y")
        self.text_resultados = tk.Text(self.frame_resultados, font=("Courier", 9), bg="#0d1b2a", fg="#00FF88",
                                        height=10, width=50, yscrollcommand=scrollbar.set, wrap="word")
        self.text_resultados.pack(fill="both", expand=True)
        scrollbar.config(command=self.text_resultados.yview)
        self.text_resultados.insert("1.0", "Los resultados apareceran aqui...")
        self.text_resultados.config(state="disabled")
        self.btn_guardar = tk.Button(frame, text="GUARDAR REGISTRO", font=("Arial", 12, "bold"),
                                      bg="#4444FF", fg="white", width=25, height=2, command=self.guardar_registro, state="disabled")
        self.btn_guardar.pack(pady=10)
        self.resultado_calculado = None
    def centrar_ventana(self):
        self.ventana.update_idletasks()
        width = self.ventana.winfo_width()
        height = self.ventana.winfo_height()
        x = (self.ventana.winfo_screenwidth() // 2) - (width // 2)
        y = (self.ventana.winfo_screenheight() // 2) - (height // 2)
        self.ventana.geometry(f'{width}x{height}+{x}+{y}')
    def calcular(self):
        try:
            minutos = int(self.entry_minutos.get())
            dias = int(self.entry_dias.get())
            if not (1 <= minutos <= 300):
                messagebox.showerror("Error", "Minutos: 1-300")
                return
            if not (1 <= dias <= 7):
                messagebox.showerror("Error", "Dias: 1-7")
                return
            total = minutos * dias
            calorias = round(total * 5.5, 2)
            cumple_oms = total >= 150
            estado = "Activo" if cumple_oms else "Insuficiente"
            diferencia = total - 150
            porcentaje = round((total / 300) * 100, 1)
            es_bueno = total >= 150 and total <= 420
            es_extremo = total < 50 or total > 500
            no_sedentario = not (total < 100)
            cumple_oms_texto = "SI cumple OMS (>=150 min)" if cumple_oms else "NO cumple OMS (<150 min)"
            rango_saludable_texto = "Dentro rango saludable" if es_bueno else "Fuera rango saludable"
            nivel_extremo_texto = "Nivel EXTREMO" if es_extremo else "Nivel moderado"
            no_sedentario_texto = "Activo (>=100 min)" if no_sedentario else "Sedentario (<100 min)"
            total_calc, nivel = calcular_nivel(minutos, dias)
            mensaje_rec = recomendacion(nivel)
            tipo_ejercicio = self.combo_tipo.get()
            calentamiento = "SI" if self.check_calentamiento.get() else "NO"
            estiramiento = "SI" if self.check_estiramiento.get() else "NO"
            resultado_texto = f"=== TIPOS DE DATOS ===\n"
            resultado_texto += f"Total (int):      {total} min\n"
            resultado_texto += f"Calorias (float): {calorias} kcal\n"
            resultado_texto += f"Cumple OMS:       {cumple_oms_texto}\n"
            resultado_texto += f"Estado:           {estado}\n\n"
            resultado_texto += f"=== ANALISIS DETALLADO ===\n"
            resultado_texto += f"Minutos x Dias:   {minutos} x {dias} = {total}\n"
            resultado_texto += f"Diferencia OMS:   {total} - 150 = {diferencia} min\n"
            resultado_texto += f"% meta maxima:    {porcentaje}%\n"
            resultado_texto += f"Rango saludable:  {rango_saludable_texto}\n"
            resultado_texto += f"Nivel extremo:    {nivel_extremo_texto}\n"
            resultado_texto += f"No sedentario:    {no_sedentario_texto}\n\n"
            resultado_texto += f"=== RESULTADO ===\n"
            resultado_texto += f"Total semanal:    {total} min\n"
            resultado_texto += f"Nivel:            {nivel}\n"
            resultado_texto += f"Calorias:         {calorias} kcal\n"
            resultado_texto += f"Tipo:             {tipo_ejercicio}\n"
            resultado_texto += f"Calentamiento:    {calentamiento}\n"
            resultado_texto += f"Estiramiento:     {estiramiento}\n"
            resultado_texto += f"Recomendacion:    {mensaje_rec}\n"
            resultado_texto += f"Motivacion:       {motivacion()}"
            self.text_resultados.config(state="normal")
            self.text_resultados.delete("1.0", tk.END)
            self.text_resultados.insert("1.0", resultado_texto)
            self.text_resultados.config(state="disabled")
            self.resultado_calculado = {
                "total": total,
                "nivel": nivel,
                "calorias": calorias,
                "minutos": minutos,
                "dias": dias,
                "tipo": tipo_ejercicio
            }
            self.btn_guardar.config(state="normal")
        except ValueError:
            messagebox.showerror("Error", "Ingresa valores numericos validos.")
    def guardar_registro(self):
        if self.resultado_calculado:
            total = self.resultado_calculado["total"]
            nivel = self.resultado_calculado["nivel"]
            calorias = self.resultado_calculado["calorias"]
            historial.append(total)
            niveles.append(nivel)
            fechas.append(datetime.datetime.now().strftime("%d/%m/%Y"))
            fecha_hoy = datetime.datetime.now().strftime("%d/%m/%Y")
            guardar_en_db_actividad(fecha_hoy, total, nivel, calorias)
            guardar_en_db_metas(fecha_hoy, 300, 1650, 1 if total >= 300 else 0)
            messagebox.showinfo("Exito", f"Registro guardado!\nNivel: {nivel}\nTotal: {total} min")
            self.ventana.destroy()

class VentanaFormularios:
    def __init__(self, parent):
        self.ventana = tk.Toplevel(parent)
        self.ventana.title("Formularios")
        self.ventana.geometry("400x350")
        self.ventana.configure(bg="#0a0a1a")
        self.ventana.resizable(True, True)
        self.ventana.transient(parent)
        self.ventana.grab_set()
        self.centrar_ventana()
        tk.Label(self.ventana, text="FORMULARIOS",
                 font=("Arial", 14, "bold"), bg="#0a0a1a", fg="#FFD700").pack(pady=15)
        frame = tk.Frame(self.ventana, bg="#1a1a2e", padx=15, pady=15)
        frame.pack(padx=15, pady=8, fill="both", expand=True)
        tk.Button(frame, text="Formulario de IMC", font=("Arial", 11, "bold"),
                  bg="#00FFFF", fg="#1a1a2e", width=25, height=2,
                  command=self.abrir_imc).pack(pady=10)
        tk.Button(frame, text="Formulario Avanzado", font=("Arial", 11, "bold"),
                  bg="#FF6600", fg="white", width=25, height=2,
                  command=self.abrir_avanzado).pack(pady=10)
        tk.Button(frame, text="Volver", font=("Arial", 11, "bold"),
                  bg="#FF4444", fg="white", width=25, height=2,
                  command=self.ventana.destroy).pack(pady=10)
    def centrar_ventana(self):
        self.ventana.update_idletasks()
        width = self.ventana.winfo_width()
        height = self.ventana.winfo_height()
        x = (self.ventana.winfo_screenwidth() // 2) - (width // 2)
        y = (self.ventana.winfo_screenheight() // 2) - (height // 2)
        self.ventana.geometry(f'{width}x{height}+{x}+{y}')
    def abrir_imc(self):
        VentanaIMC(self.ventana)
    def abrir_avanzado(self):
        VentanaAvanzado(self.ventana)

class VentanaIMC:
    def __init__(self, parent):
        self.ventana = tk.Toplevel(parent)
        self.ventana.title("Formulario de IMC")
        self.ventana.geometry("450x500")
        self.ventana.configure(bg="#f0f0f0")
        self.ventana.resizable(True, True)
        self.ventana.transient(parent)
        self.ventana.grab_set()
        self.centrar_ventana()
        tk.Label(self.ventana, text="FORMULARIO DE IMC",
                 font=("Arial", 14, "bold"), bg="#f0f0f0", fg="#1a1a2e").pack(pady=15)
        frame = tk.Frame(self.ventana, bg="white", padx=25, pady=25, relief="ridge", bd=2)
        frame.pack(padx=20, pady=10, fill="both", expand=True)
        tk.Label(frame, text="Peso (kg):", font=("Arial", 11), bg="white").pack(anchor="w")
        self.entry_peso = tk.Entry(frame, font=("Arial", 11), width=25)
        self.entry_peso.pack(pady=5, fill="x")
        tk.Label(frame, text="Altura (m):", font=("Arial", 11), bg="white").pack(anchor="w", pady=(15,0))
        self.entry_altura = tk.Entry(frame, font=("Arial", 11), width=25)
        self.entry_altura.pack(pady=5, fill="x")
        self.label_resultado = tk.Label(frame, text="", font=("Arial", 11, "bold"),
                                         bg="white", fg="#00FF88", justify="left", wraplength=350)
        self.label_resultado.pack(pady=15)
        tk.Button(frame, text="Calcular IMC", font=("Arial", 12, "bold"),
                  bg="#00FFFF", fg="#1a1a2e", width=20, height=2, command=self.calcular).pack(pady=10)
    def centrar_ventana(self):
        self.ventana.update_idletasks()
        width = self.ventana.winfo_width()
        height = self.ventana.winfo_height()
        x = (self.ventana.winfo_screenwidth() // 2) - (width // 2)
        y = (self.ventana.winfo_screenheight() // 2) - (height // 2)
        self.ventana.geometry(f'{width}x{height}+{x}+{y}')
    def calcular(self):
        try:
            peso = float(self.entry_peso.get())
            altura = float(self.entry_altura.get())
            if peso <= 0 or altura <= 0:
                messagebox.showerror("Error", "Los valores deben ser mayores a 0")
                return
            if peso > 300:
                messagebox.showerror("Error", "Peso maximo: 300 kg")
                return
            if altura > 2.5:
                messagebox.showerror("Error", "Altura maxima: 2.5 m")
                return
            imc = round(peso / (altura ** 2), 2)
            if imc < 18.5:
                categoria = "Bajo peso"
                ideal = False
                color = "#FF6600"
            elif imc < 25.0:
                categoria = "Normal"
                ideal = True
                color = "#00FF88"
            elif imc < 30.0:
                categoria = "Sobrepeso"
                ideal = False
                color = "#FFD700"
            else:
                categoria = "Obesidad"
                ideal = False
                color = "#FF4444"
            peso_ideal_min = round(18.5 * (altura ** 2), 1)
            peso_ideal_max = round(24.9 * (altura ** 2), 1)
            if ideal:
                texto = f"IMC: {imc}\nCategoria: {categoria}\nEstas en tu peso ideal."
            else:
                texto = f"IMC: {imc}\nCategoria: {categoria}\nNo estas en tu peso ideal.\nPeso ideal: {peso_ideal_min} - {peso_ideal_max} kg"
            self.label_resultado.config(text=texto, fg=color)
        except ValueError:
            messagebox.showerror("Error", "Ingresa valores numericos validos.")

class VentanaAvanzado:
    def __init__(self, parent):
        self.ventana = tk.Toplevel(parent)
        self.ventana.title("Formulario Avanzado")
        self.ventana.geometry("450x450")
        self.ventana.configure(bg="#f0f0f0")
        self.ventana.resizable(True, True)
        self.ventana.transient(parent)
        self.ventana.grab_set()
        self.centrar_ventana()
        tk.Label(self.ventana, text="FORMULARIO AVANZADO",
                 font=("Arial", 13, "bold"), bg="#f0f0f0", fg="#1a1a2e").pack(pady=12)
        frame = tk.Frame(self.ventana, bg="white", padx=15, pady=15, relief="ridge", bd=2)
        frame.pack(padx=15, pady=8, fill="both", expand=True)
        tk.Label(frame, text="Selecciona ejercicio:", font=("Arial", 10), bg="white").pack(anchor="w")
        self.listbox_ejercicios = tk.Listbox(frame, font=("Arial", 10), height=4, width=25)
        self.listbox_ejercicios.pack(pady=3, fill="x")
        ejercicios = ["Caminar", "Correr", "Natacion", "Ciclismo", "Gimnasio"]
        for ej in ejercicios:
            self.listbox_ejercicios.insert(tk.END, ej)
        tk.Label(frame, text="Duracion (min):", font=("Arial", 10), bg="white").pack(anchor="w", pady=(8,0))
        self.spin_duracion = tk.Spinbox(frame, from_=1, to=300, font=("Arial", 10), width=10)
        self.spin_duracion.pack(pady=3)
        group = tk.LabelFrame(frame, text="Opciones", font=("Arial", 9, "bold"),
                              bg="white", padx=8, pady=8)
        group.pack(pady=8, fill="x")
        self.check_intenso = tk.BooleanVar()
        tk.Checkbutton(group, text="Entrenamiento intenso", variable=self.check_intenso,
                       bg="white", font=("Arial", 9)).pack(anchor="w")
        self.check_dieta = tk.BooleanVar()
        tk.Checkbutton(group, text="Seguir dieta", variable=self.check_dieta,
                       bg="white", font=("Arial", 9)).pack(anchor="w")
        self.label_resultado = tk.Label(frame, text="", font=("Arial", 10, "bold"),
                                         bg="white", fg="#00720F")
        self.label_resultado.pack(pady=8)
        tk.Button(frame, text="Calcular", font=("Arial", 11, "bold"),
                  bg="#FF6600", fg="white", width=18, command=self.calcular).pack(pady=3)
    def centrar_ventana(self):
        self.ventana.update_idletasks()
        width = self.ventana.winfo_width()
        height = self.ventana.winfo_height()
        x = (self.ventana.winfo_screenwidth() // 2) - (width // 2)
        y = (self.ventana.winfo_screenheight() // 2) - (height // 2)
        self.ventana.geometry(f'{width}x{height}+{x}+{y}')
    def calcular(self):
        try:
            seleccion = self.listbox_ejercicios.curselection()
            if not seleccion:
                messagebox.showwarning("Atencion", "Selecciona un ejercicio de la lista.")
                return
            ejercicio = self.listbox_ejercicios.get(seleccion[0])
            duracion = int(self.spin_duracion.get())
            intenso = "SI" if self.check_intenso.get() else "NO"
            dieta = "SI" if self.check_dieta.get() else "NO"
            calorias = duracion * 8 if self.check_intenso.get() else duracion * 5
            resultado = f"Ejercicio: {ejercicio}\nDuracion: {duracion} min\nIntenso: {intenso}\nDieta: {dieta}\nCalorias: {calorias} kcal"
            self.label_resultado.config(text=resultado)
        except:
            messagebox.showerror("Error", "Error en el calculo.")

class VentanaHistorial:
    def __init__(self, parent):
        self.ventana = tk.Toplevel(parent)
        self.ventana.title("Historial")
        self.ventana.geometry("500x550")
        self.ventana.configure(bg="#0a0a1a")
        self.ventana.resizable(True, True)
        self.ventana.transient(parent)
        self.ventana.grab_set()
        self.centrar_ventana()
        tk.Label(self.ventana, text="HISTORIAL Y ESTADISTICAS",
                 font=("Arial", 13, "bold"), bg="#0a0a1a", fg="#4444FF").pack(pady=10)
        frame = tk.Frame(self.ventana, bg="#1a1a2e", padx=15, pady=15)
        frame.pack(padx=15, pady=8, fill="both", expand=True)
        tk.Label(frame, text="HISTORIAL", font=("Arial", 11, "bold"),
                 bg="#1a1a2e", fg="#FFD700").pack(anchor="w")
        self.listbox_historial = tk.Listbox(frame, font=("Courier", 9), bg="#0d1b2a",
                                             fg="#00FF88", height=6, width=60)
        self.listbox_historial.pack(pady=3, fill="x")
        tk.Label(frame, text="ESTADISTICAS", font=("Arial", 11, "bold"),
                 bg="#1a1a2e", fg="#FFD700").pack(anchor="w", pady=(10,0))
        self.label_estadisticas = tk.Label(frame, text="", font=("Courier", 10),
                                            bg="#1a1a2e", fg="white", justify="left")
        self.label_estadisticas.pack(pady=3, fill="x")
        tk.Label(frame, text="PROGRESO", font=("Arial", 11, "bold"),
                 bg="#1a1a2e", fg="#FFD700").pack(anchor="w", pady=(10,0))
        self.text_grafica = tk.Text(frame, font=("Courier", 9), bg="#0d1b2a",
                                     fg="#FFD700", height=5, width=50)
        self.text_grafica.pack(pady=3, fill="both", expand=True)
        self.actualizar_datos()
    def centrar_ventana(self):
        self.ventana.update_idletasks()
        width = self.ventana.winfo_width()
        height = self.ventana.winfo_height()
        x = (self.ventana.winfo_screenwidth() // 2) - (width // 2)
        y = (self.ventana.winfo_screenheight() // 2) - (height // 2)
        self.ventana.geometry(f'{width}x{height}+{x}+{y}')
    def actualizar_datos(self):
        self.listbox_historial.delete(0, tk.END)
        if len(historial) == 0:
            self.listbox_historial.insert(tk.END, "No hay registros aun.")
        else:
            for i in range(len(historial)):
                self.listbox_historial.insert(tk.END, f"Semana {i+1}: {historial[i]} min | {niveles[i]} | {fechas[i]}")
        stats_texto = f"""
Promedio:     {promedio()} min
Mejor:        {mejor()} min
Peor:         {peor()} min
{meta_semanal()}
Racha:        {racha_activa()} semana(s)
        """
        self.label_estadisticas.config(text=stats_texto)
        grafica_texto = ""
        if len(historial) == 0:
            grafica_texto = "No hay datos para mostrar."
        else:
            for i, valor in enumerate(historial):
                barras = "*" * (valor // 20)
                grafica_texto += f"Semana {i+1}: {barras} ({valor} min)\n"
        self.text_grafica.delete("1.0", tk.END)
        self.text_grafica.insert("1.0", grafica_texto)

crear_base_datos_actividad()
crear_base_datos_usuarios()
crear_base_datos_metas()

root = tk.Tk()
app = VentanaLogin(root)
root.mainloop()
