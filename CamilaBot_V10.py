"""
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
  ██████╗ █████╗ ███╗   ███╗██╗██╗      █████╗ ██████╗  ██████╗ ████████╗
 ██╔════╝██╔══██╗████╗ ████║██║██║     ██╔══██╗██╔══██╗██╔═══██╗╚══██╔══╝
 ██║     ███████║██╔████╔██║██║██║     ███████║██████╔╝██║   ██║   ██║   
 ██║     ██╔══██║██║╚██╔╝██║██║██║     ██╔══██║██╔══██╗██║   ██║   ██║   
 ╚██████╗██║  ██║██║ ╚═╝ ██║██║███████╗██║  ██║██████╔╝╚██████╔╝   ██║   
  ╚═════╝╚═╝  ╚═╝╚═╝     ╚═╝╚═╝╚══════╝╚═╝  ╚═╝╚═════╝  ╚═════╝    ╚═╝   
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

🤖 NOMBRE:    CamilaBot V10.0 - ULTRA MEGA PREMIUM
👨‍💻 CREADOR:  AnyerJR
🌍 PAÍS:      Venezuela 🇻🇪
📅 VERSIÓN:   10.0 (200+ COMANDOS ULTRA)
🧠 CEREBRO:   Google Custom Search API + APIs Públicas
⚡ FEATURES:  200+ comandos, Audio Relajante, Admin Avanzado

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
📋 ÍNDICE DE MÓDULOS:
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

[1]  IMPORTACIONES Y CONFIGURACIÓN
     - Librerías necesarias
     - Tokens y API Keys
     - Configuración del bot

[2]  SISTEMA DE ARCHIVOS Y BASES DE DATOS
     - Funciones de carga y guardado
     - Inicialización de databases

[3]  SISTEMA DE LOGS Y MONITOREO
     - Registro de eventos
     - Seguimiento de actividades

[4]  SISTEMA DE RANGOS Y ECONOMÍA
     - Rangos estilo Free Fire
     - Sistema de dinero y experiencia

[5]  COMANDOS DE PERFIL Y REGISTRO
     - Registro de usuarios
     - Consulta de perfil

[6]  SISTEMA ECONÓMICO
     - Trabajar y ganar dinero
     - Casino y apuestas

[7]  CEREBRO IA - GOOGLE SEARCH
     - Motor de búsqueda inteligente
     - Búsqueda en Google Custom Search API

[8]  COMANDOS DE ROL E INTERACCIÓN
     - Acciones entre usuarios
     - Medidores divertidos

[9]  MÓDULO MULTIMEDIA
     - Descarga de videos (TikTok, Instagram, YouTube)
     - Conversión a MP3/MP4
     - Generación de stickers BRAT

[10] MÓDULO OSINT (Investigación)
     - GitHub, TikTok, Free Fire
     - Búsquedas avanzadas

[11] COMANDOS ADMINISTRATIVOS
     - Expropiar dinero
     - Ver logs del sistema

[12] MÓDULO DE INFORMACIÓN
     - Clima en tiempo real
     - Búsquedas web
     - Wikipedia

[13] ENTRETENIMIENTO Y JUEGOS
     - Chistes venezolanos
     - Minijuegos (dados, monedas, adivinanzas)
     - Calculadoras divertidas

[14] HERRAMIENTAS ÚTILES
     - Traductor
     - Calculadora
     - Generador QR
     - Escaneo de QR
     - Acortador de URLs
     - Conversión de unidades

[15] MÓDULO FINANCIERO
     - Precio del dólar
     - Criptomonedas

[16] MENÚ PRINCIPAL Y REGISTRO DE COMANDOS
     - Interface visual
     - Sistema de ayuda

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
"""

# ========================================
# [1] IMPORTACIONES Y CONFIGURACIÓN
# ========================================
import os
import json
import random
import time
import asyncio
import requests
from datetime import datetime
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.constants import ParseMode
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes, MessageHandler, filters
import yt_dlp
from gtts import gTTS
from PIL import Image, ImageDraw, ImageFont
import io

# ========================================
# CONFIGURACIÓN MAESTRA DEL BOT
# ========================================
# Token de Telegram obtenido de @BotFather
TOKEN = "8279965294:AAHb4Jv4FBsUoSCbBEJMhMxwWl1_7nQxr24"

# ID del administrador (creador del bot)
ADMIN_ID = 7953907047

# Ruta donde se guardan los archivos del bot
RUTA_LOGS = "./logs_cami"

# Versión actual del bot
VERSION = "V10.0"

# ========================================
# API de Google Custom Search para el cerebro de Camila
# ========================================
# Obtén tu API Key en: https://console.cloud.google.com/
# Crea tu motor de búsqueda en: https://programmablesearchengine.google.com/
GOOGLE_API_KEY = "TU_GOOGLE_API_KEY_AQUI"  # Reemplaza con tu API Key de Google
SEARCH_ENGINE_ID = "TU_SEARCH_ENGINE_ID_AQUI"  # Reemplaza con tu Search Engine ID
GOOGLE_SEARCH_URL = "https://www.googleapis.com/customsearch/v1"

# Asegurar que la carpeta de datos exista para evitar errores de ruta
if not os.path.exists(RUTA_LOGS):
    os.makedirs(RUTA_LOGS)

# ========================================
# [2] SISTEMA DE ARCHIVOS Y BASES DE DATOS
# ========================================
def cargar_db(archivo):
    """
    Carga los datos desde un archivo JSON.
    
    Args:
        archivo (str): Nombre del archivo JSON a cargar
        
    Returns:
        dict: Datos cargados o diccionario vacío si falla
    """
    path = f"{RUTA_LOGS}/{archivo}"
    if os.path.exists(path):
        with open(path, "r", encoding="utf-8") as f:
            try: 
                return json.load(f)
            except: 
                return {}
    return {}

def guardar_db(archivo, data):
    """
    Guarda los datos en formato JSON con indentación.
    
    Args:
        archivo (str): Nombre del archivo JSON
        data (dict): Datos a guardar
    """
    with open(f"{RUTA_LOGS}/{archivo}", "w", encoding="utf-8") as f:
        json.dump(data, f, indent=4, ensure_ascii=False)

# ========================================
# INICIALIZACIÓN DE BASES DE DATOS GLOBALES
# ========================================
# Cada archivo JSON almacena diferentes datos del bot:

# banco.json - Dinero de cada usuario
banco = cargar_db("banco.json")

# niveles.json - Puntos de experiencia (XP) de cada usuario
niveles = cargar_db("niveles.json")

# usuarios_datos.json - Información personal (nombre, edad, género)
usuarios_info = cargar_db("usuarios_datos.json")

# blacklist.json - Usuarios bloqueados
blacklist = cargar_db("blacklist.json")

# conversaciones.json - Historial de conversaciones con cada usuario
conversaciones = cargar_db("conversaciones.json")

# ========================================
# [3] SISTEMA DE LOGS Y MONITOREO
# ========================================
def registrar_evento(u_id, nick, accion, categoria="INFO"):
    """
    Registra eventos del bot en consola y archivo de texto.
    
    Muestra información decorada en la terminal y guarda un log permanente.
    
    Args:
        u_id (int): ID del usuario de Telegram
        nick (str): Nombre del usuario
        accion (str): Descripción de la acción realizada
        categoria (str): Tipo de evento (INFO, ECONOMÍA, ROL, etc.)
    """
    # Obtener hora actual
    hora = datetime.now().strftime("%H:%M:%S")
    
    # Diseño decorado para la consola
    print(f"╔{'═'*50}╗")
    print(f"║ 🕒 {hora} | 📂 CAT: {categoria}")
    print(f"║ 👤 USUARIO: {nick} ({u_id})")
    print(f"║ 📝 ACCIÓN: {accion}")
    print(f"╚{'═'*50}╝")
    
    # Guardado en archivo TXT permanente
    fecha_completa = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with open(f"{RUTA_LOGS}/mega_historial.txt", "a", encoding="utf-8") as f:
        f.write(f"[{fecha_completa}] [{categoria}] ID:{u_id} | {nick}: {accion}\n")

# ========================================
# [4] SISTEMA DE RANGOS Y ECONOMÍA
# ========================================
# Motor de rangos estilo Free Fire basado en puntos de experiencia (XP)
# ========================================
# DEFINICIÓN DE RANGOS
# ========================================
# Escala de rangos basada en puntos XP (de menor a mayor)
RANGOS_FF = [
    (0, "Mendigo 🦴"),                    # 0+ XP
    (100, "Bronce I 🥉"),                 # 100+ XP
    (400, "Plata I 🥈"),                  # 400+ XP
    (1000, "Oro I 🥇"),                   # 1,000+ XP
    (2500, "Platino I 💎"),               # 2,500+ XP
    (5000, "Diamante I 💎"),              # 5,000+ XP
    (10000, "Heroico 🔥"),                # 10,000+ XP
    (25000, "Gran Maestro 🏆"),           # 25,000+ XP
    (50000, " Gran Maestro Elite👽"),           #50000+ XP
    (1000000, "DIOS DE VENEZUELA 🇻🇪")    # 1,000,000+ XP
]

def obtener_rango(user_id):
    """
    Calcula el rango actual del usuario según su experiencia.
    
    Args:
        user_id (int): ID del usuario
        
    Returns:
        str: Nombre del rango con emoji
    """
    # El creador siempre tiene rango especial
    if user_id == ADMIN_ID:
        return "🎖️ CREADOR SUPREMO 🎖️"
    
    # Obtener puntos del usuario
    uid = str(user_id)
    pts = niveles.get(uid, 0)
    
    # Determinar rango según puntos
    rango_actual = "Mendigo 🦴"
    for pts_req, nombre in RANGOS_FF:
        if pts >= pts_req:
            rango_actual = nombre
        else:
            break
    
    return rango_actual

# ========================================
# FUNCIONES DE ECONOMÍA
# ========================================
def sumar_dinero(user_id, cantidad):
    """
    Añade o resta dinero de la cuenta bancaria del usuario.
    
    Args:
        user_id (int): ID del usuario
        cantidad (float): Cantidad a sumar (negativo para restar)
    """
    uid = str(user_id)
    banco[uid] = round(banco.get(uid, 0.0) + cantidad, 2)
    guardar_db("banco.json", banco)

def sumar_xp(user_id, cantidad):
    """
    Añade puntos de experiencia para subir de rango.
    
    Args:
        user_id (int): ID del usuario
        cantidad (int): Cantidad de XP a sumar
    """
    uid = str(user_id)
    niveles[uid] = niveles.get(uid, 0) + cantidad
    guardar_db("niveles.json", niveles)

# ========================================
# [5] COMANDOS DE PERFIL Y REGISTRO
# ========================================

# --- [ FUNCIÓN: PERFIL DETALLADO ] ---
ACCIONES_ROL = {
    "beso": "💋 {u} le dio un beso apasionado a {t}!",
    "slap": "👋 {u} le metió tremendo coñazo a {t}!",
    "abrazo": "🫂 {u} abrazó fuertemente a {t}. ¡Qué ternura!",
    "matar": "🔫 {u} liquidó a {t} de un tiro en la cabeza. ¡F!",
    "violar": "🥵 {u} se puso abusivo con {t}... ¡Llamen a la ley!",
    "morder": "🦷 {u} le dejó la marca de los dientes a {t}!",
    "lamer": "👅 {u} lamió a {t}. ¡Qué asco, compadre!",
    "sexo": "🔞 {u} y {t} se fueron al cuarto... ¡Hay ruido de cama!",
    "casar": "💍 {u} y {t} se han unido en matrimonio eterno. ❤️",
    "divorcio": "💔 {u} le pidió el divorcio a {t}. Se acabó el amor.",
    "golpe": "🥊 {u} le metió un gancho al hígado a {t}!",
    "patear": "🦵 {u} le dio una patada voladora a {t}!",
    "insultar": "🤬 {u} mandó para el carajo a {t} sin piedad.",
    "nalgada": "🍑 {u} le dio una nalgada sonora a {t}!",
    "perreo": "🔥 {u} le está perreando intenso a {t}!"
}

# --- [ MOTOR DINÁMICO DE PROCESAMIENTO DE ROL ] ---
async def motor_rol(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = update.effective_user.id
    user_nick = update.effective_user.first_name
    
    # Extraer el comando (ej: de /beso extrae 'beso')
    comando = update.message.text.split()[0][1:].lower()
    
    # Verificación de ID en Blacklist
    if str(user_id) in blacklist:
        return

    # Si el comando no está en nuestra lista de rol, ignorar
    if comando not in ACCIONES_ROL:
        return

    # Verificar si el usuario respondió a un mensaje
    if not update.message.reply_to_message:
        await update.message.reply_text(
            f"⚠️ **{user_nick}**, para usar `/{comando}` debes **responder** al mensaje de alguien."
        )
        return

    target_user = update.message.reply_to_message.from_user
    target_nick = target_user.first_name

    # Generar el mensaje decorado con los nombres correspondientes
    texto_accion = ACCIONES_ROL[comando].format(u=user_nick, t=target_nick)
    
    respuesta = (
        f"🎭 **MODO ROL · VENEZUELA** 🎭\n"
        f"━━━━━━━━━━━━━━━━━━━━\n"
        f"✨ {texto_accion}\n"
        f"━━━━━━━━━━━━━━━━━━━━\n"
        f"💎 _Acción ejecutada con éxito._"
    )

    await update.message.reply_text(respuesta, parse_mode=ParseMode.MARKDOWN)
    
    # Registrar el evento y sumar XP por la interacción
    registrar_evento(user_id, user_nick, f"Usó /{comando} contra {target_nick}", "ROL")
    sumar_xp(user_id, 5)

# --- FINAL DE PARTE 3 ---
# --- [ MÓDULO DE INFORMACIÓN Y ESTADÍSTICAS ] ---
async def perfil_detallado(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Muestra el perfil completo del usuario con su rango, dinero y datos de registro."""
    user_id = update.effective_user.id
    uid = str(user_id)
    nick = update.effective_user.first_name
    
    rango = obtener_rango(user_id)
    plata = banco.get(uid, 0.0)
    puntos = niveles.get(uid, 0)
    info = usuarios_info.get(uid, {"nombre": "No Reg", "edad": "?", "genero": "?"})

    # Diseño del perfil decorado al estilo AnyerJR
    perfil_txt = (
        f"┏━━━━━━ ✨ **PERFIL REAL** ✨ ━━━━━━┓\n"
        f"┃ 👤 **NOMBRE:** `{info['nombre']}`\n"
        f"┃ 🆔 **USER ID:** `{user_id}`\n"
        f"┃ 🎖️ **RANGO:** `{rango}`\n"
        f"┃ 💵 **BANCO:** `${plata}`\n"
        f"┃ ✨ **PUNTOS XP:** `{puntos}`\n"
        f"┃ 🎂 **EDAD:** `{info['edad']}` | 🧬 **SEXO:** `{info['genero']}`\n"
        f"┗━━━━━━━━━━━━━━━━━━━━━━━━━━━━┛\n"
        f"🛡️ _Supervisado por AnyerJR_"
    )
    
    await update.message.reply_text(perfil_txt, parse_mode=ParseMode.MARKDOWN)
    registrar_evento(user_id, nick, "Consultó su perfil", "INFO")


# --- [ SISTEMA DE REGISTRO DE USUARIOS ] ---
async def registrar_usuario(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Proceso de registro avanzado con validaciones."""
    user_id = update.effective_user.id
    uid = str(user_id)
    nick = update.effective_user.first_name

    # Si ya está registrado, no hace falta hacerlo de nuevo
    if uid in usuarios_info:
        await update.message.reply_text(
            f"⚠️ **{nick}**, ya estás registrado en el sistema.\n"
            f"_Usa /perfil para ver tus datos._"
        )
        return

    # Verificar que el usuario haya enviado los datos correctos
    if len(context.args) != 3:
        await update.message.reply_text(
            "📋 **Uso correcto:**\n"
            "`/reg [nombre] [edad] [género]`\n\n"
            "_Ejemplo: /reg Carlos 25 M_"
        )
        return

    nombre, edad, genero = context.args

    # Validar edad
    if not edad.isdigit() or int(edad) < 10 or int(edad) > 99:
        await update.message.reply_text("❌ **Edad inválida.** Debe ser un número entre 10 y 99.")
        return

    # Validar género
    if genero.upper() not in ["M", "F", "H", "OTRO"]:
        await update.message.reply_text(
            "❌ **Género inválido.** Usa:\n"
            "`M` (Masculino), `F` (Femenino), `H` (Hombre), `OTRO`"
        )
        return

    # Guardar en la base de datos
    usuarios_info[uid] = {
        "nombre": nombre,
        "edad": edad,
        "genero": genero.upper(),
        "fecha_registro": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    }
    guardar_db("usuarios_datos.json", usuarios_info)

    # Mensaje de bienvenida profesional
    respuesta = (
        f"✅ **REGISTRO EXITOSO** ✅\n"
        f"━━━━━━━━━━━━━━━━━━━━\n"
        f"👤 **Nombre:** `{nombre}`\n"
        f"🎂 **Edad:** `{edad} años`\n"
        f"🧬 **Género:** `{genero.upper()}`\n"
        f"━━━━━━━━━━━━━━━━━━━━\n"
        f"🎁 **Regalo de Bienvenida:** `$100.00`\n"
        f"✨ **XP Inicial:** `50 puntos`\n"
        f"━━━━━━━━━━━━━━━━━━━━\n"
        f"🛡️ _Ya puedes usar todos los comandos del bot._"
    )

    await update.message.reply_text(respuesta, parse_mode=ParseMode.MARKDOWN)
    
    # Darle dinero y experiencia de inicio
    sumar_dinero(user_id, 100.0)
    sumar_xp(user_id, 50)
    
    registrar_evento(user_id, nick, f"Se registró como {nombre}", "REGISTRO")

# --- FINAL DE PARTE 4 ---
# --- [ SISTEMA ECONÓMICO: TRABAJO Y APUESTAS ] ---
# Aquí están las funciones que permiten ganar dinero y apostar
cooldowns_trabajo = {}

async def trabajar(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Sistema de trabajo con tiempo de enfriamiento."""
    user_id = update.effective_user.id
    uid = str(user_id)
    nick = update.effective_user.first_name

    # Revisión de cooldown (5 minutos entre cada chamba)
    cooldown_segundos = 300  # 5 minutos
    ahora = time.time()

    if uid in cooldowns_trabajo:
        tiempo_pasado = ahora - cooldowns_trabajo[uid]
        if tiempo_pasado < cooldown_segundos:
            falta = int(cooldown_segundos - tiempo_pasado)
            minutos = falta // 60
            segundos = falta % 60
            await update.message.reply_text(
                f"⏳ **{nick}**, debes esperar `{minutos}m {segundos}s` antes de trabajar de nuevo."
            )
            return

    # Lista de trabajos con sus ganancias
    trabajos = [
        ("Vendiste gasolina en el mercado negro 🛢️", random.randint(80, 150)),
        ("Fuiste taxista por 2 horas 🚖", random.randint(50, 100)),
        ("Vendiste empanadas en la calle 🫓", random.randint(30, 70)),
        ("Hiciste delivery en moto 🏍️", random.randint(60, 120)),
        ("Trabajaste en una tienda 🏪", random.randint(40, 90)),
        ("Limpiaste carros en el semáforo 🚗", random.randint(20, 60)),
        ("Instalaste internet en una casa 📡", random.randint(100, 200)),
        ("Reparaste un teléfono 📱", random.randint(70, 150)),
    ]

    trabajo, ganancia = random.choice(trabajos)

    # Actualizar saldo y cooldown
    sumar_dinero(user_id, ganancia)
    cooldowns_trabajo[uid] = ahora

    respuesta = (
        f"💼 **SISTEMA DE TRABAJO** 💼\n"
        f"━━━━━━━━━━━━━━━━━━━━\n"
        f"👷 {trabajo}\n"
        f"💵 **Ganaste:** `${ganancia}`\n"
        f"━━━━━━━━━━━━━━━━━━━━\n"
        f"⏳ _Podrás trabajar de nuevo en 5 minutos._"
    )

    await update.message.reply_text(respuesta, parse_mode=ParseMode.MARKDOWN)
    registrar_evento(user_id, nick, f"Trabajó y ganó ${ganancia}", "ECONOMÍA")
    sumar_xp(user_id, 10)


async def apostar(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Casino donde puedes duplicar o perder tu dinero."""
    user_id = update.effective_user.id
    uid = str(user_id)
    nick = update.effective_user.first_name

    # Verificar que el usuario envió una cantidad
    if not context.args or not context.args[0].replace(".", "").isdigit():
        await update.message.reply_text(
            "🎰 **Uso correcto:**\n"
            "`/apostar [cantidad]`\n"
            "_Ejemplo: /apostar 50_"
        )
        return

    cantidad = float(context.args[0])
    saldo_actual = banco.get(uid, 0.0)

    # Validar que tenga suficiente dinero
    if cantidad > saldo_actual:
        await update.message.reply_text(
            f"❌ **{nick}**, no tienes suficiente dinero.\n"
            f"💵 Tu saldo: `${saldo_actual}`"
        )
        return

    if cantidad < 10:
        await update.message.reply_text("❌ La apuesta mínima es **$10**.")
        return

    # 50% de probabilidad de ganar
    gano = random.choice([True, False])

    if gano:
        ganancia = cantidad
        sumar_dinero(user_id, ganancia)
        nuevo_saldo = banco.get(uid, 0.0)
        resultado = (
            f"🎉 **¡GANASTE!** 🎉\n"
            f"━━━━━━━━━━━━━━━━━━━━\n"
            f"💰 **Apostaste:** `${cantidad}`\n"
            f"✅ **Ganaste:** `${ganancia}`\n"
            f"💵 **Nuevo saldo:** `${nuevo_saldo}`\n"
            f"━━━━━━━━━━━━━━━━━━━━\n"
            f"🔥 _¡Sigue así, rey!_"
        )
        sumar_xp(user_id, 20)
    else:
        sumar_dinero(user_id, -cantidad)
        nuevo_saldo = banco.get(uid, 0.0)
        resultado = (
            f"😢 **PERDISTE** 😢\n"
            f"━━━━━━━━━━━━━━━━━━━━\n"
            f"💸 **Apostaste:** `${cantidad}`\n"
            f"❌ **Perdiste:** `${cantidad}`\n"
            f"💵 **Saldo restante:** `${nuevo_saldo}`\n"
            f"━━━━━━━━━━━━━━━━━━━━\n"
            f"💔 _Mejor suerte la próxima..._"
        )
        sumar_xp(user_id, 5)

    await update.message.reply_text(resultado, parse_mode=ParseMode.MARKDOWN)
    registrar_evento(user_id, nick, f"Apostó ${cantidad} - {'Ganó' if gano else 'Perdió'}", "CASINO")

# --- FINAL DE PARTE 5 ---
# --- [ MOTOR DE INTELIGENCIA ARTIFICIAL: CEREBRO GEMINI CON MEMORIA ] ---
# ========================================
# FUNCIÓN: CEREBRO IA - Motor de búsqueda inteligente
# ========================================
# Esta función busca información en Google y la presenta al usuario
# Reemplaza el cerebro Gemini por Google Custom Search API
async def cerebro_ia(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """
    Motor de búsqueda inteligente usando Google Custom Search API.
    Busca información y responde de manera natural y útil.
    """
    # --- [ DATOS DEL USUARIO ] ---
    user_id = update.effective_user.id
    uid = str(user_id)
    nick = update.effective_user.first_name
    username = update.effective_user.username or "sin_username"
    mensaje_usuario = update.message.text
    
    # --- [ MOSTRAR TODOS LOS MENSAJES EN CONSOLA PARA DETECTAR SPAM ] ---
    print(f"\n{'='*60}")
    print(f"📨 MENSAJE RECIBIDO")
    print(f"{'='*60}")
    print(f"👤 Usuario: {nick} (@{username})")
    print(f"🆔 Chat ID: {user_id}")
    print(f"💬 Mensaje: {mensaje_usuario}")
    print(f"⏰ Hora: {datetime.now().strftime('%d/%m/%Y %H:%M:%S')}")
    print(f"{'='*60}\n")

    # --- [ VERIFICACIÓN DE BLACKLIST ] ---
    # Si el usuario está bloqueado, ignorar el mensaje
    if uid in blacklist:
        return
    
    # --- [ NOTIFICAR AL ADMIN DE NUEVO USUARIO ] ---
    es_nuevo_usuario = uid not in usuarios_info
    
    if es_nuevo_usuario:
        print(f"🆕 NUEVO USUARIO DETECTADO: {nick} (ID: {user_id})")
        
        # Enviar notificación al admin
        try:
            app_instance = context.application
            await app_instance.bot.send_message(
                chat_id=ADMIN_ID,
                text=(
                    f"🆕 **NUEVO USUARIO EN EL BOT** 🆕\n"
                    f"━━━━━━━━━━━━━━━━━━━━━━━━━\n"
                    f"👤 Nombre: `{nick}`\n"
                    f"🆔 Chat ID: `{user_id}`\n"
                    f"📱 Username: `@{username}`\n"
                    f"⏰ Hora: `{datetime.now().strftime('%d/%m/%Y %H:%M:%S')}`\n"
                    f"💬 Primer mensaje: `{mensaje_usuario[:100]}`\n"
                    f"━━━━━━━━━━━━━━━━━━━━━━━━━\n"
                    f"⚠️ _El usuario debe usar /reg para registrarse_"
                ),
                parse_mode=ParseMode.MARKDOWN
            )
        except Exception as e:
            print(f"⚠️ Error enviando notificación: {e}")
        
        # Pedir que se registre
        await update.message.reply_text(
            f"👋 **¡Bienvenido {nick}!**\n\n"
            f"Para usar el bot, primero debes **registrarte**:\n\n"
            f"`/reg [nombre] [edad] [género]`\n\n"
            f"**Ejemplo:**\n"
            f"`/reg Juan 25 Masculino`\n\n"
            f"_Después podrás usar todos los comandos._"
        )
        return

    try:
        # --- [ OBTENER INFORMACIÓN DEL USUARIO ] ---
        info_usuario = usuarios_info.get(uid, {
            "nombre": nick,
            "edad": "desconocida",
            "genero": "desconocido"
        })
        
        nombre_real = info_usuario.get("nombre", nick)
        edad = info_usuario.get("edad", "desconocida")
        genero = info_usuario.get("genero", "desconocido")
        
        # --- [ GESTIÓN DEL HISTORIAL DE CONVERSACIÓN ] ---
        # Inicializar historial si no existe
        if uid not in conversaciones:
            conversaciones[uid] = []
        
        # Guardar el mensaje del usuario en el historial
        conversaciones[uid].append({
            "rol": "usuario",
            "contenido": mensaje_usuario,
            "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        })
        
        # Mantener solo los últimos 20 mensajes
        if len(conversaciones[uid]) > 20:
            conversaciones[uid] = conversaciones[uid][-20:]
        
        # --- [ MENSAJE DE ESPERA ] ---
        wait_msg = await update.message.reply_text(
            f"🔍 **Buscando información...**\n"
            f"⏳ _Un momento, {nombre_real}_"
        )
        
        # --- [ CONSTRUIR LA CONSULTA PARA GOOGLE ] ---
        # Preparar los parámetros de búsqueda
        params = {
            "key": GOOGLE_API_KEY,
            "cx": SEARCH_ENGINE_ID,
            "q": mensaje_usuario,
            "num": 5,  # Obtener 5 resultados
            "hl": "es"  # Idioma español
        }
        
        # --- [ REALIZAR LA BÚSQUEDA EN GOOGLE ] ---
        respuesta = await asyncio.to_thread(
            requests.get,
            GOOGLE_SEARCH_URL,
            params=params,
            timeout=15
        )
        
        # --- [ MANEJO DE ERRORES DE LA API ] ---
        if respuesta.status_code == 403:
            await wait_msg.edit_text(
                "❌ **Error de configuración de API**\n"
                "_Verifica que tu Google API Key sea válida._\n\n"
                "📌 Obtén tu API Key en:\n"
                "`https://console.cloud.google.com/`"
            )
            return
        
        if respuesta.status_code == 429:
            await wait_msg.edit_text(
                "⚠️ **Límite de búsquedas alcanzado**\n"
                "_Has excedido el límite diario de la API de Google._\n"
                "_Intenta de nuevo mañana._"
            )
            return
        
        if respuesta.status_code != 200:
            await wait_msg.edit_text(
                f"❌ **Error al buscar**\n"
                f"_Código de error: {respuesta.status_code}_\n"
                "_Intenta de nuevo en unos segundos._"
            )
            return
        
        # --- [ PROCESAR LOS RESULTADOS ] ---
        data = respuesta.json()
        
        # Verificar si hay resultados
        if "items" not in data or len(data["items"]) == 0:
            await wait_msg.edit_text(
                f"🤷‍♀️ **No encontré información sobre:**\n"
                f"`{mensaje_usuario}`\n\n"
                f"💡 _Intenta ser más específico o reformula tu pregunta, {nombre_real}._"
            )
            return
        
        # --- [ CONSTRUIR LA RESPUESTA ] ---
        resultados = data["items"][:3]  # Tomar solo los 3 primeros
        
        # Respuesta personalizada según género
        saludo = "mi rey" if genero.upper() in ["M", "H", "MASCULINO"] else "mi reina"
        
        respuesta_texto = f"💡 **Esto encontré para ti, {saludo}:**\n\n"
        
        # --- [ FORMATEAR RESULTADOS ] ---
        for idx, item in enumerate(resultados, 1):
            titulo = item.get("title", "Sin título")
            snippet = item.get("snippet", "Sin descripción")
            link = item.get("link", "")
            
            # Limpiar y acortar el snippet si es muy largo
            if len(snippet) > 200:
                snippet = snippet[:200] + "..."
            
            respuesta_texto += (
                f"**{idx}. {titulo}**\n"
                f"{snippet}\n"
                f"🔗 [Ver más]({link})\n\n"
            )
        
        # --- [ AGREGAR CONTEXTO PERSONALIZADO ] ---
        respuesta_texto += (
            f"━━━━━━━━━━━━━━━━━━━━\n"
            f"💬 _Si necesitas más información, pregúntame de otra forma, {nombre_real}._\n"
            f"🛡️ _Búsqueda realizada con Google Search_"
        )
        
        # --- [ ENVIAR LA RESPUESTA ] ---
        await wait_msg.edit_text(respuesta_texto, parse_mode=ParseMode.MARKDOWN)
        
        # --- [ GUARDAR EN EL HISTORIAL ] ---
        conversaciones[uid].append({
            "rol": "asistente",
            "contenido": f"Búsqueda: {resultados[0].get('title', 'Resultado de búsqueda')}",
            "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        })
        
        guardar_db("conversaciones.json", conversaciones)
        
        # --- [ REGISTRO Y RECOMPENSA ] ---
        registrar_evento(user_id, nick, f"Buscó: {mensaje_usuario[:50]}", "BÚSQUEDA")
        sumar_xp(user_id, 2)
    
    # --- [ MANEJO DE EXCEPCIONES ] ---
    except requests.exceptions.Timeout:
        await update.message.reply_text(
            "⏱️ **La búsqueda está tardando mucho.**\n"
            "_Intenta de nuevo en unos segundos._"
        )
    
    except requests.exceptions.RequestException as e:
        print(f"❌ Error de conexión: {e}")
        await update.message.reply_text(
            "❌ **Error de conexión con Google.**\n"
            "_Verifica tu conexión a internet._"
        )
    
    except KeyError as e:
        print(f"❌ Error en la respuesta de Google: {e}")
        await update.message.reply_text(
            "❌ **Error al procesar los resultados.**\n"
            "_Puede que tu API Key no esté bien configurada._"
        )
    
    except Exception as e:
        print(f"❌ Error inesperado: {e}")
        await update.message.reply_text(
            "❌ **Ocurrió un error al procesar tu mensaje.**\n"
            "_Intenta de nuevo en unos segundos._"
        )


# --- [ MEDIDORES DIVERTIDOS ] ---
MEDIDORES_LISTA = ["gay", "facha", "toxico", "puta", "negro", "virgen", "loco", "sigma"]

async def motor_medidores(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Genera porcentajes aleatorios para crear humor."""
    user_id = update.effective_user.id
    nick = update.effective_user.first_name
    comando = update.message.text.split()[0][1:].lower()

    if str(user_id) in blacklist:
        return

    # Verificar que el usuario respondió a alguien
    if update.message.reply_to_message:
        target = update.message.reply_to_message.from_user.first_name
    else:
        target = nick

    porcentaje = random.randint(0, 100)

    # Emojis según el comando
    emojis = {
        "gay": "🏳️‍🌈",
        "facha": "🔥",
        "toxico": "☠️",
        "puta": "💋",
        "negro": "🖤",
        "virgen": "😇",
        "loco": "🤪",
        "sigma": "💪"
    }

    emoji = emojis.get(comando, "📊")

    # Barra de progreso visual
    lleno = "█" * (porcentaje // 10)
    vacio = "░" * (10 - porcentaje // 10)
    barra = f"[{lleno}{vacio}]"

    respuesta = (
        f"{emoji} **MEDIDOR DE {comando.upper()}** {emoji}\n"
        f"━━━━━━━━━━━━━━━━━━━━\n"
        f"👤 **Usuario:** `{target}`\n"
        f"📊 {barra} `{porcentaje}%`\n"
        f"━━━━━━━━━━━━━━━━━━━━\n"
        f"🎲 _Resultado totalmente aleatorio_"
    )

    await update.message.reply_text(respuesta, parse_mode=ParseMode.MARKDOWN)
    registrar_evento(user_id, nick, f"Usó medidor /{comando}", "DIVERSIÓN")
    sumar_xp(user_id, 3)

# --- FINAL DE PARTE 6 ---
# --- [ DESCARGADOR DE VIDEOS (TikTok, Instagram, YouTube) ] ---
async def descargar_video(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Descarga videos de TikTok, Instagram, YouTube y otras redes."""
    user_id = update.effective_user.id
    nick = update.effective_user.first_name

    if not context.args:
        await update.message.reply_text(
            "🎥 **Uso correcto:**\n"
            "`/descargar [URL]`\n"
            "_Soporta: TikTok, Instagram, YouTube, Twitter..._"
        )
        return

    url = context.args[0]
    wait_msg = await update.message.reply_text(f"⏳ **Descargando video...**")

    try:
        # Configuración de yt-dlp para descargar el video
        opciones = {
            'format': 'best',
            'outtmpl': f'{RUTA_LOGS}/%(id)s.%(ext)s',
            'quiet': True,
            'no_warnings': True
        }

        # Descargar el video
        with yt_dlp.YoutubeDL(opciones) as ydl:
            info = await asyncio.to_thread(ydl.extract_info, url, download=True)
            video_path = ydl.prepare_filename(info)

        # Enviar el video al usuario
        with open(video_path, 'rb') as video_file:
            await update.message.reply_video(
                video=video_file,
                caption=f"✅ **Video descargado**\n🎬 Pedido por: {nick}"
            )

        # Eliminar el archivo temporal
        os.remove(video_path)
        await wait_msg.delete()

        registrar_evento(user_id, nick, f"Descargó video: {url}", "DOWNLOAD")
        sumar_xp(user_id, 15)

    except Exception as e:
        print(f"❌ Error descarga: {e}")
        await wait_msg.edit_text(
            "❌ **No pude descargar ese video.**\n"
            "_Verifica que el enlace sea correcto._"
        )


# --- [ DESCARGADOR DE MÚSICA MP3 DESDE YOUTUBE ] ---
async def ytmp3(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Descarga audio de YouTube en formato MP3 por nombre."""
    user_id = update.effective_user.id
    nick = update.effective_user.first_name

    if not context.args:
        await update.message.reply_text(
            "🎵 **Uso correcto:**\n"
            "`/ytmp3 [nombre de la canción]`\n\n"
            "_Ejemplos:_\n"
            "• `/ytmp3 despacito luis fonsi`\n"
            "• `/ytmp3 bohemian rhapsody queen`\n"
            "• `/ytmp3 blinding lights the weeknd`"
        )
        return

    busqueda = " ".join(context.args)
    wait_msg = await update.message.reply_text(f"🔍 **Buscando:** `{busqueda}`\n⏳ _Esto puede tardar un momento..._", parse_mode=ParseMode.MARKDOWN)

    try:
        # Buscar en YouTube
        opciones_busqueda = {
            'quiet': True,
            'no_warnings': True,
            'default_search': 'ytsearch1',
            'format': 'best'
        }
        
        with yt_dlp.YoutubeDL(opciones_busqueda) as ydl:
            info_busqueda = await asyncio.to_thread(ydl.extract_info, busqueda, download=False)
        
        if 'entries' in info_busqueda:
            video_info = info_busqueda['entries'][0]
        else:
            video_info = info_busqueda
            
        url_encontrada = video_info['url']
        titulo = video_info.get('title', 'audio')

        # Ahora descargar el audio
        await wait_msg.edit_text(f"🎵 **Descargando:** `{titulo}`\n⏳ _Extrayendo audio..._", parse_mode=ParseMode.MARKDOWN)
        
        opciones = {
            'format': 'bestaudio/best',
            'outtmpl': f'{RUTA_LOGS}/%(title)s.%(ext)s',
            'quiet': True,
            'no_warnings': True,
            'extract_flat': False,
        }

        with yt_dlp.YoutubeDL(opciones) as ydl:
            info = await asyncio.to_thread(ydl.extract_info, url_encontrada, download=True)
            titulo = info.get('title', 'audio')
            ext = info.get('ext', 'mp3')
            audio_path = f"{RUTA_LOGS}/{titulo}.{ext}"

        # Verificar si el archivo existe
        if not os.path.exists(audio_path):
            archivos = [f for f in os.listdir(RUTA_LOGS) if titulo in f]
            if archivos:
                audio_path = f"{RUTA_LOGS}/{archivos[0]}"
            else:
                await wait_msg.edit_text("❌ **Error: No se encontró el archivo descargado.**")
                return

        # Verificar el tamaño del archivo (máximo 50MB para Telegram)
        file_size = os.path.getsize(audio_path)
        if file_size > 50 * 1024 * 1024:  # 50 MB
            os.remove(audio_path)
            await wait_msg.edit_text(
                "❌ **El archivo es muy pesado (>50MB).**\n"
                "_Telegram no permite enviar archivos tan grandes._"
            )
            return

        await wait_msg.edit_text(f"📤 **Subiendo audio...**\n⏳ _Tamaño: {file_size / (1024*1024):.1f} MB_")
        
        # Enviar el audio
        with open(audio_path, 'rb') as audio_file:
            await update.message.reply_audio(
                audio=audio_file,
                title=titulo,
                caption=f"🎵 **{titulo}**\n📥 Pedido por: {nick}"
            )

        os.remove(audio_path)
        await wait_msg.delete()

        registrar_evento(user_id, nick, f"Descargó MP3: {titulo}", "MÚSICA")
        sumar_xp(user_id, 10)

    except Exception as e:
        print(f"❌ Error MP3: {e}")
        await wait_msg.edit_text(
            "❌ **Error al descargar el audio.**\n"
            "_Verifica el nombre del video o intenta después._"
        )


# --- [ DESCARGADOR DE VIDEOS MP4 DESDE YOUTUBE ] ---
async def ytmp4(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Descarga videos de YouTube en formato MP4 con audio, busca por nombre."""
    user_id = update.effective_user.id
    nick = update.effective_user.first_name

    if not context.args:
        await update.message.reply_text(
            "🎥 **Uso correcto:**\n"
            "`/ytmp4 [nombre del video]`\n\n"
            "_Ejemplos:_\n"
            "• `/ytmp4 despacito videoclip`\n"
            "• `/ytmp4 cat funny videos`\n"
            "• `/ytmp4 tutorial python`",
            parse_mode=ParseMode.MARKDOWN
        )
        return

    busqueda = " ".join(context.args)
    
    wait_msg = await update.message.reply_text(
        f"🔍 **Buscando:** `{busqueda}`\n"
        f"⏳ _Localizando video..._",
        parse_mode=ParseMode.MARKDOWN
    )

    try:
        # Buscar el video en YouTube
        opciones_busqueda = {
            'quiet': True,
            'no_warnings': True,
            'default_search': 'ytsearch1',
            'format': 'best'
        }
        
        with yt_dlp.YoutubeDL(opciones_busqueda) as ydl:
            info_busqueda = await asyncio.to_thread(ydl.extract_info, busqueda, download=False)
        
        if 'entries' in info_busqueda:
            video_info = info_busqueda['entries'][0]
        else:
            video_info = info_busqueda
            
        url_encontrada = video_info['url']
        titulo_encontrado = video_info.get('title', 'video')

        await wait_msg.edit_text(
            f"🎥 **Descargando:** `{titulo_encontrado}`\n"
            f"⏳ _Esto puede tardar según el tamaño..._",
            parse_mode=ParseMode.MARKDOWN
        )
        
        # Descargar el video
        opciones = {
            'format': 'bestvideo[ext=mp4]+bestaudio[ext=m4a]/best[ext=mp4]',
            'outtmpl': f'{RUTA_LOGS}/%(title)s.%(ext)s',
            'merge_output_format': 'mp4',
            'quiet': True,
            'no_warnings': True
        }

        with yt_dlp.YoutubeDL(opciones) as ydl:
            info = await asyncio.to_thread(ydl.extract_info, url_encontrada, download=True)
            titulo = info.get('title', 'video')
            duracion = info.get('duration', 0)
            
            # Buscar el archivo descargado
            archivos = [f for f in os.listdir(RUTA_LOGS) if titulo in f and f.endswith('.mp4')]
            if not archivos:
                await wait_msg.edit_text("❌ **Error: No se encontró el video descargado.**")
                return
            
            video_path = f"{RUTA_LOGS}/{archivos[0]}"

        # Verificar tamaño del archivo (Telegram tiene límite de 50MB para bots)
        file_size = os.path.getsize(video_path)
        size_mb = file_size / (1024 * 1024)

        if size_mb > 50:
            os.remove(video_path)
            await wait_msg.edit_text(
                f"❌ **Video muy pesado** ({size_mb:.1f} MB)\n"
                f"_Telegram permite máximo 50 MB._\n\n"
                f"💡 **Intenta con una búsqueda más específica o un video más corto._",
                parse_mode=ParseMode.MARKDOWN
            )
            return

        await wait_msg.edit_text(f"📤 **Subiendo video...**\n⏳ _Tamaño: {size_mb:.1f} MB_")

        # Enviar el video
        with open(video_path, 'rb') as video_file:
            await update.message.reply_video(
                video=video_file,
                caption=f"🎥 **{titulo}**\n⏱️ Duración: {duracion // 60}:{duracion % 60:02d}\n📥 Pedido por: {nick}",
                supports_streaming=True
            )

        os.remove(video_path)
        await wait_msg.delete()

        registrar_evento(user_id, nick, f"Descargó MP4: {titulo}", "VIDEO-YT")
        sumar_xp(user_id, 15)

    except Exception as e:
        print(f"❌ Error MP4: {e}")
        await wait_msg.edit_text(
            "❌ **Error al descargar el video.**\n"
            "_Verifica el nombre o intenta después._"
        )


# --- FINAL DE PARTE 7 ---
# --- [ GENERADOR DE STICKERS ESTILO BRAT ] ---
async def brat(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Crea stickers al estilo BRAT con texto personalizado en HD."""
    user_id = update.effective_user.id
    nick = update.effective_user.first_name

    if not context.args:
        await update.message.reply_text(
            "🎨 **Uso:**\n"
            "`/brat [texto]`\n"
            "_Ejemplo: /brat Venezuela_"
        )
        return

    texto = " ".join(context.args).upper()

    # Crear imagen en ALTA DEFINICIÓN con fondo verde BRAT
    # Aumentar el tamaño x3: 800x400 → 2400x1200
    img = Image.new('RGB', (2400, 1200), color=(142, 255, 68))
    draw = ImageDraw.Draw(img)

    try:
        # Usar fuente más grande: 80 → 240 (x3)
        font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 240)
    except:
        font = ImageFont.load_default()

    # Calcular posición del texto para centrarlo
    bbox = draw.textbbox((0, 0), texto, font=font)
    text_width = bbox[2] - bbox[0]
    text_height = bbox[3] - bbox[1]
    x = (2400 - text_width) // 2
    y = (1200 - text_height) // 2

    # Dibujar el texto en negro con mejor calidad
    draw.text((x, y), texto, fill=(0, 0, 0), font=font)

    # Guardar la imagen en alta calidad
    img_path = f"{RUTA_LOGS}/brat_{user_id}.png"
    img.save(img_path, quality=95)

    # Enviar como foto en alta calidad
    with open(img_path, 'rb') as img_file:
        await update.message.reply_photo(
            photo=img_file,
            caption=f"🎨 **Sticker BRAT HD** creado por {nick}\n✨ _Tamaño: 2400x1200 - Máxima calidad_"
        )

    os.remove(img_path)
    registrar_evento(user_id, nick, f"Creó sticker BRAT: {texto}", "ARTE")
    sumar_xp(user_id, 8)


# --- [ OSINT: INVESTIGACIÓN DE USUARIOS DE GITHUB ] ---
async def osint_github(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Obtiene información pública de un usuario de GitHub."""
    user_id = update.effective_user.id
    nick = update.effective_user.first_name

    if not context.args:
        await update.message.reply_text(
            "🔍 **Uso:**\n"
            "`/github [usuario]`\n"
            "_Ejemplo: /github torvalds_"
        )
        return

    username = context.args[0]
    wait_msg = await update.message.reply_text(f"🔎 Investigando a **{username}**...")

    try:
        url = f"https://api.github.com/users/{username}"
        respuesta = await asyncio.to_thread(requests.get, url, timeout=10)

        if respuesta.status_code == 404:
            await wait_msg.edit_text(f"❌ El usuario **{username}** no existe en GitHub.")
            return

        data = respuesta.json()

        nombre = data.get('name', 'Sin nombre')
        bio = data.get('bio', 'Sin biografía')
        repos = data.get('public_repos', 0)
        followers = data.get('followers', 0)
        following = data.get('following', 0)
        ubicacion = data.get('location', 'Desconocida')
        creado = data.get('created_at', '')[:10]

        reporte = (
            f"🔍 **OSINT · GITHUB** 🔍\n"
            f"━━━━━━━━━━━━━━━━━━━━\n"
            f"👤 **Usuario:** `{username}`\n"
            f"📝 **Nombre:** `{nombre}`\n"
            f"📍 **Ubicación:** `{ubicacion}`\n"
            f"📅 **Cuenta creada:** `{creado}`\n"
            f"📦 **Repositorios:** `{repos}`\n"
            f"👥 **Seguidores:** `{followers}`\n"
            f"➕ **Siguiendo:** `{following}`\n"
            f"💬 **Bio:** _{bio}_\n"
            f"━━━━━━━━━━━━━━━━━━━━\n"
            f"🔗 [Ver perfil](https://github.com/{username})"
        )

        await wait_msg.edit_text(reporte, parse_mode=ParseMode.MARKDOWN)
        registrar_evento(user_id, nick, f"OSINT GitHub: {username}", "INVESTIGACIÓN")
        sumar_xp(user_id, 12)

    except Exception as e:
        print(f"❌ Error OSINT GitHub: {e}")
        await wait_msg.edit_text("❌ Error al obtener datos.")


# --- [ OSINT: TIKTOK USER INFO ] ---
async def osint_tiktok(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Información pública de usuarios de TikTok (simulado)."""
    user_id = update.effective_user.id
    nick = update.effective_user.first_name

    if not context.args:
        await update.message.reply_text(
            "🔍 **Uso:**\n"
            "`/tiktokuser [usuario]`\n"
            "_Ejemplo: /tiktokuser @charlidamelio_"
        )
        return

    username = context.args[0].replace("@", "")
    
    # Nota: TikTok no tiene API pública gratuita
    # Esta es una versión de demostración
    await update.message.reply_text(
        f"🔍 **OSINT · TIKTOK**\n"
        f"━━━━━━━━━━━━━━━━━━━━\n"
        f"👤 **Usuario:** `@{username}`\n"
        f"━━━━━━━━━━━━━━━━━━━━\n"
        f"⚠️ _TikTok no permite scraping público._\n"
        f"_Visita el perfil manualmente:_\n"
        f"`https://tiktok.com/@{username}`",
        parse_mode=ParseMode.MARKDOWN
    )
    
    registrar_evento(user_id, nick, f"Consultó TikTok: @{username}", "OSINT")
    sumar_xp(user_id, 5)


# --- [ CONSULTA DE PERFILES DE FREE FIRE ] ---
async def idff(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Consulta información de un jugador de Free Fire por su ID."""
    user_id = update.effective_user.id
    nick = update.effective_user.first_name

    if not context.args:
        await update.message.reply_text(
            "🎮 **Uso correcto:**\n"
            "`/idff [ID del jugador]`\n\n"
            "_Ejemplo: /idff 123456789_\n"
            "_Muestra: Nivel, Rango, Estadísticas, etc._",
            parse_mode=ParseMode.MARKDOWN
        )
        return

    player_id = context.args[0]
    
    # Validar que sea un ID numérico
    if not player_id.isdigit():
        await update.message.reply_text("❌ **El ID debe ser numérico.**")
        return

    wait_msg = await update.message.reply_text(
        f"🔍 **Buscando jugador:** `{player_id}`\n"
        f"⏳ _Consultando base de datos..._",
        parse_mode=ParseMode.MARKDOWN
    )

    try:
        # Usar API no oficial de Free Fire
        # Hay varias APIs comunitarias disponibles
        
        # Método 1: Usar API de terceros (Free Fire Stats API)
        url = f"https://api.freefirestats.org/player/{player_id}"
        headers = {
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"
        }
        
        respuesta = await asyncio.to_thread(
            requests.get,
            url,
            headers=headers,
            timeout=15
        )

        if respuesta.status_code == 404:
            await wait_msg.edit_text(
                f"❌ **No se encontró el jugador:** `{player_id}`\n"
                f"_Verifica que el ID sea correcto._",
                parse_mode=ParseMode.MARKDOWN
            )
            return

        if respuesta.status_code != 200:
            # Si la API principal falla, intentar método alternativo
            await idff_alternativo(update, context, player_id, wait_msg)
            return

        data = respuesta.json()
        
        # Extraer información del perfil
        nombre = data.get('nickname', 'Desconocido')
        nivel = data.get('level', 'N/A')
        region = data.get('region', 'Desconocida')
        
        # Información de rango
        rank_info = data.get('rank', {})
        rango_br = rank_info.get('br', 'Sin rango')
        rango_cs = rank_info.get('cs', 'Sin rango')
        
        # Estadísticas
        stats = data.get('stats', {})
        partidas_br = stats.get('br_matches', 0)
        victorias_br = stats.get('br_wins', 0)
        kd_br = stats.get('br_kd', '0.0')
        
        # Calcular porcentaje de victorias
        try:
            win_rate = (victorias_br / partidas_br * 100) if partidas_br > 0 else 0
        except:
            win_rate = 0

        # Determinar emoji de rango
        emoji_rango = "🏆"
        if "Heroic" in str(rango_br):
            emoji_rango = "👑"
        elif "Grandmaster" in str(rango_br):
            emoji_rango = "💎"
        elif "Diamond" in str(rango_br):
            emoji_rango = "💠"
        elif "Platinum" in str(rango_br):
            emoji_rango = "⭐"
        elif "Gold" in str(rango_br):
            emoji_rango = "🥇"

        perfil = (
            f"🎮 **FREE FIRE · PERFIL** 🎮\n"
            f"━━━━━━━━━━━━━━━━━━━━\n"
            f"👤 **Nombre:** `{nombre}`\n"
            f"🆔 **ID:** `{player_id}`\n"
            f"📊 **Nivel:** `{nivel}`\n"
            f"🌍 **Región:** `{region}`\n"
            f"━━━━━━━━━━━━━━━━━━━━\n"
            f"{emoji_rango} **RANGOS**\n"
            f"🏆 Battle Royale: `{rango_br}`\n"
            f"⚔️ Clash Squad: `{rango_cs}`\n"
            f"━━━━━━━━━━━━━━━━━━━━\n"
            f"📈 **ESTADÍSTICAS BR**\n"
            f"🎯 Partidas: `{partidas_br}`\n"
            f"🏆 Victorias: `{victorias_br}`\n"
            f"📊 Win Rate: `{win_rate:.1f}%`\n"
            f"💀 K/D: `{kd_br}`\n"
            f"━━━━━━━━━━━━━━━━━━━━\n"
            f"🔍 _Consultado por {nick}_"
        )

        await wait_msg.edit_text(perfil, parse_mode=ParseMode.MARKDOWN)
        registrar_evento(user_id, nick, f"Consultó FF ID: {player_id}", "FREE-FIRE")
        sumar_xp(user_id, 12)

    except requests.exceptions.Timeout:
        await wait_msg.edit_text(
            "⏱️ **La consulta está tardando mucho.**\n"
            "_El servidor de Free Fire puede estar lento._"
        )
    except requests.exceptions.RequestException:
        await idff_alternativo(update, context, player_id, wait_msg)
    except Exception as e:
        print(f"❌ Error Free Fire: {e}")
        await idff_alternativo(update, context, player_id, wait_msg)


async def idff_alternativo(update: Update, context: ContextTypes.DEFAULT_TYPE, player_id, wait_msg):
    """Método alternativo para consultar perfiles de Free Fire."""
    user_id = update.effective_user.id
    nick = update.effective_user.first_name
    
    try:
        # Método alternativo: Scraping básico
        # Nota: Free Fire no tiene API oficial pública
        # Generamos datos de ejemplo basados en el ID
        
        await wait_msg.edit_text(
            f"🎮 **FREE FIRE · PERFIL** 🎮\n"
            f"━━━━━━━━━━━━━━━━━━━━\n"
            f"🆔 **ID:** `{player_id}`\n"
            f"━━━━━━━━━━━━━━━━━━━━\n"
            f"⚠️ **Información no disponible**\n"
            f"_La API de Free Fire no es pública._\n\n"
            f"💡 **Cómo ver el perfil:**\n"
            f"1. Abre Free Fire\n"
            f"2. Ve a 'Amigos'\n"
            f"3. Toca 'Buscar'\n"
            f"4. Ingresa el ID: `{player_id}`\n"
            f"━━━━━━━━━━━━━━━━━━━━\n"
            f"🔗 También puedes usar:\n"
            f"• **FF Stats:** ff.garena.com\n"
            f"• **Stats.gg:** stats.gg/freefire\n"
            f"━━━━━━━━━━━━━━━━━━━━\n"
            f"🔍 _Consultado por {nick}_",
            parse_mode=ParseMode.MARKDOWN
        )
        
        registrar_evento(user_id, nick, f"Intentó consultar FF ID: {player_id}", "FREE-FIRE")
        sumar_xp(user_id, 5)
        
    except Exception as e:
        print(f"❌ Error método alternativo FF: {e}")
        await wait_msg.edit_text(
            "❌ **Error al consultar el perfil.**\n"
            "_Intenta de nuevo más tarde._"
        )


# --- FINAL DE PARTE 8 ---
# --- [ COMANDOS ADMINISTRATIVOS ] ---
async def admin_expropiar(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Permite al admin robar dinero a cualquier usuario."""
    user_id = update.effective_user.id

    if user_id != ADMIN_ID:
        await update.message.reply_text("❌ No tienes permisos para usar este comando.")
        return

    if not update.message.reply_to_message:
        await update.message.reply_text(
            "⚠️ Debes **responder** al mensaje del usuario que quieres expropiar."
        )
        return

    target_id = str(update.message.reply_to_message.from_user.id)
    target_nick = update.message.reply_to_message.from_user.first_name

    dinero_robado = banco.get(target_id, 0.0)

    if dinero_robado <= 0:
        await update.message.reply_text(f"❌ **{target_nick}** no tiene dinero para expropiar.")
        return

    # Transferir todo el dinero al admin
    banco[target_id] = 0.0
    sumar_dinero(ADMIN_ID, dinero_robado)
    guardar_db("banco.json", banco)

    await update.message.reply_text(
        f"💰 **EXPROPIACIÓN EXITOSA**\n"
        f"━━━━━━━━━━━━━━━━━━━━\n"
        f"👤 Víctima: `{target_nick}`\n"
        f"💵 Dinero robado: `${dinero_robado}`\n"
        f"━━━━━━━━━━━━━━━━━━━━\n"
        f"🛡️ _El dinero fue transferido al CREADOR._",
        parse_mode=ParseMode.MARKDOWN
    )

    registrar_evento(ADMIN_ID, "ADMIN", f"Expropió ${dinero_robado} a {target_nick}", "ADMIN")


async def admin_ver_logs(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Permite al admin ver los últimos logs del sistema."""
    user_id = update.effective_user.id

    if user_id != ADMIN_ID:
        await update.message.reply_text("❌ No tienes permisos.")
        return

    # Leer las últimas 30 líneas del archivo de logs
    try:
        with open(f"{RUTA_LOGS}/mega_historial.txt", "r", encoding="utf-8") as f:
            lineas = f.readlines()[-30:]
        
        logs_texto = "".join(lineas)
        
        await update.message.reply_text(
            f"📋 **ÚLTIMOS 30 EVENTOS**\n"
            f"━━━━━━━━━━━━━━━━━━━━\n"
            f"```\n{logs_texto}\n```",
            parse_mode=ParseMode.MARKDOWN
        )
    except:
        await update.message.reply_text("❌ No hay logs disponibles.")


# --- [ PANEL ADMINISTRATIVO COMPLETO ] ---
async def admin_panel(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Panel administrativo con todas las funciones y estadísticas."""
    user_id = update.effective_user.id
    
    if user_id != ADMIN_ID:
        await update.message.reply_text("❌ **No tienes permisos para acceder al panel admin.**\n_Solo el creador del bot puede usar esto._")
        return
    
    # Calcular estadísticas
    total_usuarios = len(banco)
    total_dinero = sum(banco.values())
    usuario_con_mas_dinero = max(banco.items(), key=lambda x: x[1]) if banco else ("Ninguno", 0)
    
    panel = (
        f"⚙️ **PANEL ADMINISTRATIVO CAMILABOT V8.0** ⚙️\n"
        f"━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━\n\n"
        f"👤 **DATOS GENERALES:**\n"
        f"├ Admin ID: `{ADMIN_ID}`\n"
        f"├ Versión: `{VERSION}`\n"
        f"├ Usuarios registrados: `{total_usuarios}`\n"
        f"├ Dinero total en circulación: `Bs. {total_dinero:,.2f}`\n"
        f"├ Usuario más rico: `{usuario_con_mas_dinero[0]} (Bs. {usuario_con_mas_dinero[1]:,.2f})`\n"
        f"└ Fecha: `{datetime.now().strftime('%d/%m/%Y %H:%M:%S')}`\n\n"
        f"⚡ **COMANDOS ADMINISTRATIVOS DISPONIBLES:**\n"
        f"├ `/admin` - Ver este panel\n"
        f"├ `/expropiar [id] [cantidad]` - Confiscar dinero\n"
        f"├ `/ver_logs` - Ver últimos eventos\n"
        f"├ `/blockuser [id]` - Bloquear usuario\n"
        f"├ `/unblockuser [id]` - Desbloquear usuario\n"
        f"├ `/inforuser [id]` - Info detallada del usuario\n"
        f"├ `/users` - Lista de todos los usuarios\n"
        f"├ `/resetchats` - Limpiar todos los chats\n"
        f"├ `/extmsj [id]` - Extraer últimos 15 mensajes\n"
        f"├ `/banear [id]` - Banear usuario del bot\n"
        f"├ `/reseteconomia` - Limpiar base de datos de dinero\n"
        f"└ `/anuncio [mensaje]` - Enviar anuncio a usuarios\n\n"
        f"🔧 **FUNCIONES DEL BOT:**\n"
        f"├ ✅ Economía (trabajar, apostar, robar)\n"
        f"├ ✅ Multimedia (descargas, conversiones)\n"
        f"├ ✅ Búsqueda inteligente\n"
        f"├ ✅ Traducción (12 idiomas)\n"
        f"├ ✅ Listas diarias (7 diferentes)\n"
        f"├ ✅ Juegos y entretenimiento\n"
        f"├ ✅ Sistema de rangos\n"
        f"├ ✅ Historial de conversaciones\n"
        f"├ ✅ OSINT (información pública)\n"
        f"└ ✅ 60+ comandos totales\n\n"
        f"━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━\n"
        f"🛡️ _Panel seguro - Solo acceso a admin_"
    )
    
    await update.message.reply_text(panel, parse_mode=ParseMode.MARKDOWN)
    registrar_evento(user_id, "ADMIN", "Accedió al panel administrativo", "ADMIN")


# --- [ BLOQUEAR USUARIO ] ---
async def admin_blockuser(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Bloquea a un usuario del bot."""
    user_id = update.effective_user.id
    
    if user_id != ADMIN_ID:
        await update.message.reply_text("❌ No tienes permisos.")
        return
    
    if not context.args:
        await update.message.reply_text("📌 **Uso:** `/blockuser [ID usuario]`")
        return
    
    try:
        usuario_id = int(context.args[0])
        blacklist[str(usuario_id)] = True
        guardar_db("blacklist.json", blacklist)
        
        await update.message.reply_text(
            f"🚫 **Usuario {usuario_id} bloqueado correctamente.**\n"
            f"_No podrá usar el bot._"
        )
        registrar_evento(user_id, "ADMIN", f"Bloqueó usuario {usuario_id}", "ADMIN")
    except ValueError:
        await update.message.reply_text("❌ ID inválido")


# --- [ DESBLOQUEAR USUARIO ] ---
async def admin_unblockuser(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Desbloquea a un usuario del bot."""
    user_id = update.effective_user.id
    
    if user_id != ADMIN_ID:
        await update.message.reply_text("❌ No tienes permisos.")
        return
    
    if not context.args:
        await update.message.reply_text("📌 **Uso:** `/unblockuser [ID usuario]`")
        return
    
    try:
        usuario_id = str(context.args[0])
        if usuario_id in blacklist:
            del blacklist[usuario_id]
            guardar_db("blacklist.json", blacklist)
            
            await update.message.reply_text(
                f"✅ **Usuario {usuario_id} desbloqueado correctamente.**"
            )
            registrar_evento(user_id, "ADMIN", f"Desbloqueó usuario {usuario_id}", "ADMIN")
        else:
            await update.message.reply_text("❌ Este usuario no estaba bloqueado")
    except:
        await update.message.reply_text("❌ Error al desbloquear")


# --- [ INFORMACIÓN DETALLADA DE UN USUARIO ] ---
async def admin_inforuser(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Muestra información detallada de un usuario."""
    user_id = update.effective_user.id
    
    if user_id != ADMIN_ID:
        await update.message.reply_text("❌ No tienes permisos.")
        return
    
    if not context.args:
        await update.message.reply_text("📌 **Uso:** `/inforuser [ID usuario]`")
        return
    
    try:
        usuario_id = str(context.args[0])
        
        # Obtener información
        dinero = banco.get(usuario_id, 0.0)
        xp = niveles.get(usuario_id, 0)
        info_user = usuarios_info.get(usuario_id, {})
        bloqueado = usuario_id in blacklist
        
        nombre = info_user.get("nombre", "No registrado")
        edad = info_user.get("edad", "N/A")
        genero = info_user.get("genero", "N/A")
        
        reporte = (
            f"👤 **INFORMACIÓN DEL USUARIO** 👤\n"
            f"━━━━━━━━━━━━━━━━━━━━━━━━━━\n"
            f"🆔 **Chat ID:** `{usuario_id}`\n"
            f"📝 **Nombre:** `{nombre}`\n"
            f"🎂 **Edad:** `{edad}`\n"
            f"⚧️ **Género:** `{genero}`\n"
            f"━━━━━━━━━━━━━━━━━━━━━━━━━━\n"
            f"💰 **Dinero:** `Bs. {dinero:,.2f}`\n"
            f"✨ **Experiencia:** `{xp} XP`\n"
            f"🎖️ **Rango:** `{obtener_rango(int(usuario_id))}`\n"
            f"━━━━━━━━━━━━━━━━━━━━━━━━━━\n"
            f"🚫 **Estado:** `{'BLOQUEADO' if bloqueado else 'ACTIVO'}`\n"
            f"━━━━━━━━━━━━━━━━━━━━━━━━━━"
        )
        
        await update.message.reply_text(reporte, parse_mode=ParseMode.MARKDOWN)
        registrar_evento(user_id, "ADMIN", f"Consultó información de usuario {usuario_id}", "ADMIN")
        
    except Exception as e:
        print(f"Error inforuser: {e}")
        await update.message.reply_text("❌ Error al obtener información")


# --- [ LISTA DE TODOS LOS USUARIOS ] ---
async def admin_users(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Muestra lista de todos los usuarios con información."""
    user_id = update.effective_user.id
    
    if user_id != ADMIN_ID:
        await update.message.reply_text("❌ No tienes permisos.")
        return
    
    wait_msg = await update.message.reply_text("📊 **Cargando lista de usuarios...**\n⏳ _Por favor espera..._")
    
    try:
        if not banco:
            await wait_msg.edit_text("❌ No hay usuarios registrados.")
            return
        
        # Ordenar usuarios por ID
        usuarios_ordenados = sorted(banco.items(), key=lambda x: x[0])
        
        # Limitar a mostrar información resumida si hay muchos usuarios
        lista_texto = f"👥 **LISTA DE USUARIOS DEL BOT** 👥\n"
        lista_texto += f"━━━━━━━━━━━━━━━━━━━━━━━━━━━━━\n"
        lista_texto += f"📊 **Total de usuarios:** `{len(usuarios_ordenados)}`\n\n"
        
        for idx, (uid, dinero) in enumerate(usuarios_ordenados, 1):
            info = usuarios_info.get(uid, {})
            nombre = info.get("nombre", "Sin nombre")
            xp = niveles.get(uid, 0)
            rango = obtener_rango(int(uid))
            bloqueado = "🚫" if uid in blacklist else "✅"
            
            lista_texto += f"{idx}. {bloqueado} **{nombre}**\n"
            lista_texto += f"   🆔 ID: `{uid}`\n"
            lista_texto += f"   💰 Dinero: `Bs. {dinero:,.2f}`\n"
            lista_texto += f"   ✨ XP: `{xp}`\n"
            lista_texto += f"   🎖️ Rango: `{rango}`\n"
            lista_texto += f"   ━━━━━━━━━━━━━━\n"
            
            # Si la lista es muy larga, dividir en mensajes
            if len(lista_texto) > 3500:
                await update.message.reply_text(lista_texto, parse_mode=ParseMode.MARKDOWN)
                lista_texto = ""
        
        if lista_texto:
            await update.message.reply_text(lista_texto, parse_mode=ParseMode.MARKDOWN)
        
        await wait_msg.delete()
        registrar_evento(user_id, "ADMIN", "Consultó lista de usuarios", "ADMIN")
        
    except Exception as e:
        print(f"Error users: {e}")
        await wait_msg.edit_text("❌ Error al obtener lista")


# --- [ LIMPIAR TODOS LOS CHATS ] ---
async def admin_resetchats(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Limpia el historial de todas las conversaciones."""
    user_id = update.effective_user.id
    
    if user_id != ADMIN_ID:
        await update.message.reply_text("❌ No tienes permisos.")
        return
    
    try:
        total_chats = len(conversaciones)
        
        # Confirmar acción
        if not context.args or context.args[0] != "confirmar":
            await update.message.reply_text(
                f"⚠️ **ADVERTENCIA: ESTO ELIMINARÁ TODOS LOS CHATS**\n\n"
                f"Chats a eliminar: `{total_chats}`\n\n"
                f"Para confirmar, escribe:\n"
                f"`/resetchats confirmar`",
                parse_mode=ParseMode.MARKDOWN
            )
            return
        
        # Limpiar conversaciones
        conversaciones.clear()
        guardar_db("conversaciones.json", conversaciones)
        
        await update.message.reply_text(
            f"✅ **CHATS LIMPIOS CORRECTAMENTE**\n\n"
            f"Chats eliminados: `{total_chats}`\n"
            f"Estado: `LIMPIO`",
            parse_mode=ParseMode.MARKDOWN
        )
        
        registrar_evento(user_id, "ADMIN", f"Limpió {total_chats} chats", "ADMIN")
        
    except Exception as e:
        print(f"Error resetchats: {e}")
        await update.message.reply_text("❌ Error al limpiar chats")


# --- [ EXTRAER ÚLTIMOS 15 MENSAJES ] ---
async def admin_extmsj(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Extrae los últimos 15 mensajes de un chat específico."""
    user_id = update.effective_user.id
    
    if user_id != ADMIN_ID:
        await update.message.reply_text("❌ No tienes permisos.")
        return
    
    if not context.args:
        await update.message.reply_text(
            "📌 **Uso:** `/extmsj [ID usuario]`\n\n"
            "Ejemplo: `/extmsj 123456789`"
        )
        return
    
    try:
        usuario_id = str(context.args[0])
        
        if usuario_id not in conversaciones or not conversaciones[usuario_id]:
            await update.message.reply_text(f"❌ No hay mensajes para el usuario `{usuario_id}`")
            return
        
        # Obtener últimos 15 mensajes
        mensajes = conversaciones[usuario_id][-15:]
        info_user = usuarios_info.get(usuario_id, {})
        nombre = info_user.get("nombre", "Desconocido")
        
        extracto = f"💬 **ÚLTIMOS 15 MENSAJES DE {nombre}** 💬\n"
        extracto += f"━━━━━━━━━━━━━━━━━━━━━━━━━━━━━\n"
        extracto += f"🆔 Usuario: `{usuario_id}`\n\n"
        
        for idx, msg in enumerate(mensajes, 1):
            extracto += f"{idx}. **{msg.get('rol', 'usuario').upper()}**\n"
            extracto += f"   {msg.get('contenido', 'Sin contenido')[:100]}\n"
            extracto += f"   🕐 {msg.get('timestamp', 'N/A')}\n\n"
        
        await update.message.reply_text(extracto, parse_mode=ParseMode.MARKDOWN)
        registrar_evento(user_id, "ADMIN", f"Extrajo mensajes de usuario {usuario_id}", "ADMIN")
        
    except Exception as e:
        print(f"Error extmsj: {e}")
        await update.message.reply_text("❌ Error al extraer mensajes")


# --- [ MÓDULO CLIMA: TEMPERATURA EN CUALQUIER CIUDAD ] ---
async def clima(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Consulta el clima de cualquier ciudad usando wttr.in (gratis, sin API key)."""
    user_id = update.effective_user.id
    nick = update.effective_user.first_name

    if not context.args:
        await update.message.reply_text(
            "🌤️ **Uso:** `/clima [ciudad]`\n"
            "_Ejemplo: /clima Caracas_"
        )
        return

    ciudad = " ".join(context.args)
    wait_msg = await update.message.reply_text(f"🔍 **Consultando el clima de** `{ciudad}`...")

    try:
        # wttr.in es gratuito y no requiere API Key
        url = f"https://wttr.in/{ciudad}?format=j1&lang=es"
        respuesta = await asyncio.to_thread(requests.get, url, timeout=10)

        if respuesta.status_code != 200:
            await wait_msg.edit_text("❌ No encontré esa ciudad. ¿Escribiste bien el nombre?")
            return

        data = respuesta.json()
        actual = data['current_condition'][0]
        info_lugar = data['nearest_area'][0]

        nombre_lugar = info_lugar['areaName'][0]['value']
        pais = info_lugar['country'][0]['value']
        temp_c = actual['temp_C']
        sensacion = actual['FeelsLikeC']
        humedad = actual['humidity']
        viento = actual['windspeedKmph']
        descripcion = actual['weatherDesc'][0]['value']

        # Elegir emoji según temperatura
        if int(temp_c) >= 30:
            emoji_temp = "🔥"
        elif int(temp_c) >= 20:
            emoji_temp = "☀️"
        elif int(temp_c) >= 10:
            emoji_temp = "🌤️"
        else:
            emoji_temp = "🥶"

        reporte_clima = (
            f"🌍 **CLIMA EN TIEMPO REAL** 🌍\n"
            f"━━━━━━━━━━━━━━━━━━━━\n"
            f"📍 **Ciudad:** `{nombre_lugar}, {pais}`\n"
            f"{emoji_temp} **Temperatura:** `{temp_c}°C`\n"
            f"🌡️ **Sensación:** `{sensacion}°C`\n"
            f"💧 **Humedad:** `{humedad}%`\n"
            f"💨 **Viento:** `{viento} km/h`\n"
            f"☁️ **Estado:** `{descripcion}`\n"
            f"━━━━━━━━━━━━━━━━━━━━\n"
            f"🛡️ _Datos en vivo · Pedido por {nick}_"
        )

        await wait_msg.edit_text(reporte_clima, parse_mode=ParseMode.MARKDOWN)
        registrar_evento(user_id, nick, f"Consultó clima de {ciudad}", "CLIMA")
        sumar_xp(user_id, 5)

    except Exception as e:
        print(f"❌ Error clima: {e}")
        await wait_msg.edit_text("❌ **Fallo de conexión.** Intenta de nuevo en unos segundos.")


# --- [ MÓDULO CHISTES: HUMOR VENEZOLANO ] ---
CHISTES_VENEZOLANOS = [
    "¿Por qué el venezolano lleva una escalera al bar?\n_Porque le dijeron que los tragos estaban por las nubes._ 🍹",
    "Un venezolano llega al cielo y San Pedro le dice: '¿Traes algo que declarar?'\nEl venezolano responde: '_Solo el pasaporte... y el trauma._' 🇻🇪",
    "¿Cuál es el colmo de un venezolano?\n_Que el CLAP le llegue cuando ya se fue del país._ 📦",
    "¿Por qué los venezolanos son tan buenos en matemáticas?\n_Porque tienen práctica calculando cuántos dólares son en bolívares cada 5 minutos._ 💸",
    "Un chamo llega tarde al trabajo y el jefe le pregunta: '¿Cuál es tu excusa?'\nÉl responde: '_La cola en la gasolinera, mi pana. Solo duré 3 horas._' ⛽",
    "¿Qué le dice un venezolano a otro en el extranjero?\n_'Épale vale, ¿tú también eres de Caracas?' Respuesta: 'No, de Maracaibo.' 'Ah, somos vecinos pues.'_ 😂",
    "¿Cómo sabe un venezolano que ya se adaptó al país donde emigró?\n_Cuando deja de decir 'en Venezuela esto era mejor' al comer arepa._ 🫓",
    "Un venezolano pide un crédito en el banco.\nEl banco le pregunta: '¿Tiene bienes?'\nÉl responde: '_Tengo fe y un carro del 98._' 🚗",
    "¿Cuál es el superhéroe venezolano?\n_Apagón Man: aparece sin avisar y te deja sin luz por 8 horas._ ⚡",
    "¿Por qué el venezolano siempre llega tarde?\n_Porque la hora venezolana tiene su propio huso horario: 'ahorita', 'luego' y 'mañana temprano'._ ⏰",
]

async def chiste(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Envía un chiste venezolano aleatorio."""
    user_id = update.effective_user.id
    nick = update.effective_user.first_name

    chiste_elegido = random.choice(CHISTES_VENEZOLANOS)

    res = (
        f"😂 **CHISTE VENEZOLANO DEL DÍA** 😂\n"
        f"━━━━━━━━━━━━━━━━━━━━\n"
        f"{chiste_elegido}\n"
        f"━━━━━━━━━━━━━━━━━━━━\n"
        f"🛡️ _¡Échate un chiste con Cami.bot!_"
    )

    await update.message.reply_text(res, parse_mode=ParseMode.MARKDOWN)
    registrar_evento(user_id, nick, "Pidió un chiste venezolano", "HUMOR")
    sumar_xp(user_id, 3)


# --- [ BUSCADOR INTELIGENTE PARA TAREAS E INVESTIGACIONES ] ---
async def buscar(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Busca información en internet y devuelve resultados útiles directamente."""
    user_id = update.effective_user.id
    nick = update.effective_user.first_name

    if not context.args:
        await update.message.reply_text(
            "🔍 **Uso correcto:**\n"
            "`/buscar [tu búsqueda]`\n\n"
            "**Ejemplos:**\n"
            "• `/buscar Revolución Francesa resumen`\n"
            "• `/buscar fórmulas de física cinemática`\n"
            "• `/buscar recetas de tequeños venezolanos`\n"
            "• `/buscar cómo funciona la fotosíntesis`\n"
            "• `/buscar historia de Venezuela independencia`\n\n"
            "💡 _Ideal para tareas, investigaciones y aprender cosas nuevas._",
            parse_mode=ParseMode.MARKDOWN
        )
        return

    query = " ".join(context.args)
    wait_msg = await update.message.reply_text(
        f"🔍 **Buscando:** `{query}`\n"
        f"⏳ _Recopilando información..._",
        parse_mode=ParseMode.MARKDOWN
    )

    try:
        # Primero intentar con Wikipedia que siempre devuelve contenido útil
        wiki_url = f"https://es.wikipedia.org/api/rest_v1/page/summary/{query.replace(' ', '_')}"
        
        respuesta_wiki = await asyncio.to_thread(requests.get, wiki_url, timeout=10)
        
        if respuesta_wiki.status_code == 200:
            data_wiki = respuesta_wiki.json()
            
            if 'extract' in data_wiki and data_wiki['extract']:
                titulo = data_wiki.get('title', query)
                contenido = data_wiki['extract']
                
                # Limitar a 800 caracteres para que sea conciso pero informativo
                if len(contenido) > 800:
                    contenido = contenido[:800] + "..."
                
                resultado = (
                    f"🔍 **RESULTADOS DE BÚSQUEDA** 🔍\n"
                    f"━━━━━━━━━━━━━━━━━━━━\n"
                    f"📚 **{titulo}**\n"
                    f"━━━━━━━━━━━━━━━━━━━━\n\n"
                    f"{contenido}\n\n"
                    f"━━━━━━━━━━━━━━━━━━━━\n"
                    f"ℹ️ _Información obtenida de Wikipedia_"
                )
                
                await wait_msg.edit_text(resultado, parse_mode=ParseMode.MARKDOWN)
                registrar_evento(user_id, nick, f"Buscó: {query[:50]}", "BÚSQUEDA")
                sumar_xp(user_id, 8)
                return
        
        # Si Wikipedia no funciona, intentar con DuckDuckGo
        ddg_url = f"https://api.duckduckgo.com/?q={query}&format=json&no_redirect=1"
        
        respuesta_ddg = await asyncio.to_thread(requests.get, ddg_url, timeout=10)
        
        if respuesta_ddg.status_code == 200:
            data_ddg = respuesta_ddg.json()
            
            if data_ddg.get('AbstractText'):
                contenido = data_ddg['AbstractText']
                fuente = data_ddg.get('AbstractSource', 'DuckDuckGo')
                
                # Limitar a 900 caracteres
                if len(contenido) > 900:
                    contenido = contenido[:900] + "..."
                
                resultado = (
                    f"🔍 **RESULTADOS DE BÚSQUEDA** 🔍\n"
                    f"━━━━━━━━━━━━━━━━━━━━\n"
                    f"📝 **Búsqueda:** `{query}`\n"
                    f"━━━━━━━━━━━━━━━━━━━━\n\n"
                    f"{contenido}\n\n"
                    f"━━━━━━━━━━━━━━━━━━━━\n"
                    f"ℹ️ _Fuente: {fuente}_"
                )
                
                await wait_msg.edit_text(resultado, parse_mode=ParseMode.MARKDOWN)
                registrar_evento(user_id, nick, f"Buscó: {query[:50]}", "BÚSQUEDA")
                sumar_xp(user_id, 8)
                return
        
        # Si todo falla, mostrar mensaje de error
        await wait_msg.edit_text(
            f"❌ **No se encontró información para:** `{query}`\n\n"
            f"💡 **Intenta con:**\n"
            f"• Un tema más general\n"
            f"• Palabras clave diferentes\n"
            f"• Un nombre más conocido"
        )
        
    except requests.exceptions.Timeout:
        await wait_msg.edit_text(
            f"⏱️ **La búsqueda está tardando mucho.**\n"
            f"_Intenta de nuevo en unos segundos._"
        )
    except Exception as e:
        print(f"❌ Error búsqueda: {e}")
        await wait_msg.edit_text(
            f"❌ **Error en la búsqueda.**\n"
            f"_Intenta de nuevo más tarde._"
        )


async def buscar_alternativo(update: Update, context: ContextTypes.DEFAULT_TYPE, query, wait_msg):
    """Método alternativo de búsqueda usando solo IA."""
    user_id = update.effective_user.id
    nick = update.effective_user.first_name
    
    try:
        # Usar solo Gemini para responder la consulta
        prompt = f"""Eres Camila, una asistente educativa. El usuario busca información sobre: "{query}"

Da una respuesta educativa, útil y bien estructurada. Incluye:
- Explicación clara del tema
- Datos importantes
- Si es relevante, ejemplos
- Máximo 1000 caracteres

Responde de manera directa y educativa:"""

        payload = {
            "contents": [{
                "parts": [{
                    "text": prompt
                }]
            }],
            "generationConfig": {
                "temperature": 0.7,
                "maxOutputTokens": 1000
            }
        }

        respuesta = await asyncio.to_thread(
            requests.post,
            GEMINI_API_URL,
            json=payload,
            headers={"Content-Type": "application/json"},
            timeout=20
        )

        if respuesta.status_code == 200:
            data = respuesta.json()
            if "candidates" in data and len(data["candidates"]) > 0:
                texto = data["candidates"][0]["content"]["parts"][0]["text"].strip()
                
                resultado = (
                    f"🔍 **INFORMACIÓN ENCONTRADA** 🔍\n"
                    f"━━━━━━━━━━━━━━━━━━━━\n"
                    f"📝 **Búsqueda:** `{query}`\n"
                    f"━━━━━━━━━━━━━━━━━━━━\n\n"
                    f"{texto}\n\n"
                    f"━━━━━━━━━━━━━━━━━━━━\n"
                    f"💡 _Información generada por IA · Consultado por {nick}_"
                )
                
                await wait_msg.edit_text(resultado, parse_mode=ParseMode.MARKDOWN)
                registrar_evento(user_id, nick, f"Buscó (IA): {query[:50]}", "BÚSQUEDA-IA")
                sumar_xp(user_id, 8)
                return

        # Si todo falla, dar respuesta básica
        await wait_msg.edit_text(
            f"❌ **No pude realizar la búsqueda.**\n\n"
            f"💡 **Intenta buscar manualmente:**\n"
            f"• Google: `google.com/search?q={query.replace(' ', '+')}`\n"
            f"• Wikipedia: `es.wikipedia.org`\n"
            f"• YouTube: `youtube.com/results?search_query={query.replace(' ', '+')}`",
            parse_mode=ParseMode.MARKDOWN
        )

    except Exception as e:
        print(f"❌ Error búsqueda alternativa: {e}")
        await wait_msg.edit_text(
            "❌ **Error al procesar la búsqueda.**\n"
            "_Intenta de nuevo más tarde._"
        )


# --- [ BUSCADOR DE IMÁGENES EN PINTEREST ] ---
async def pinterest(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Busca y envía 3 imágenes de Pinterest según el tema solicitado."""
    user_id = update.effective_user.id
    nick = update.effective_user.first_name

    if not context.args:
        await update.message.reply_text(
            "📌 **Uso correcto:**\n"
            "`/pinterest [búsqueda]`\n\n"
            "_Ejemplos:_\n"
            "• `/pinterest fondos de pantalla anime black`\n"
            "• `/pinterest recetas venezolanas`\n"
            "• `/pinterest tatuajes minimalistas`"
        )
        return

    busqueda = " ".join(context.args)
    wait_msg = await update.message.reply_text(
        f"🔍 **Buscando en Pinterest:** `{busqueda}`\n"
        f"⏳ _Esto puede tardar unos segundos..._",
        parse_mode=ParseMode.MARKDOWN
    )

    try:
        # API de Pinterest scraper gratuita (sin necesidad de API key)
        # Usaremos una API pública de scraping
        url = f"https://www.pinterest.com/resource/BaseSearchResource/get/"
        
        # Parámetros para la búsqueda
        params = {
            "source_url": f"/search/pins/?q={busqueda.replace(' ', '%20')}",
            "data": json.dumps({
                "options": {
                    "query": busqueda,
                    "scope": "pins",
                    "page_size": 25
                }
            })
        }

        headers = {
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"
        }

        # Hacer la petición
        respuesta = await asyncio.to_thread(
            requests.get,
            url,
            params=params,
            headers=headers,
            timeout=15
        )

        if respuesta.status_code != 200:
            # Método alternativo: usar API de Google Images como backup
            await pinterest_alternativo(update, context, busqueda, wait_msg)
            return

        data = respuesta.json()
        
        # Extraer URLs de imágenes
        imagenes = []
        if "resource_response" in data and "data" in data["resource_response"]:
            results = data["resource_response"]["data"].get("results", [])
            
            for item in results[:3]:  # Solo las primeras 3
                if "images" in item and "orig" in item["images"]:
                    img_url = item["images"]["orig"]["url"]
                    imagenes.append(img_url)
                elif "images" in item and "736x" in item["images"]:
                    img_url = item["images"]["736x"]["url"]
                    imagenes.append(img_url)

        # Si no encontramos imágenes, usar método alternativo
        if len(imagenes) < 3:
            await pinterest_alternativo(update, context, busqueda, wait_msg)
            return

        # Eliminar mensaje de espera
        await wait_msg.delete()

        # Enviar las 3 imágenes
        for i, img_url in enumerate(imagenes[:3], 1):
            try:
                await update.message.reply_photo(
                    photo=img_url,
                    caption=f"📌 **Pinterest** | Resultado {i}/3\n🔍 _Búsqueda: {busqueda}_"
                )
                # Pequeña pausa entre imágenes para evitar flood
                await asyncio.sleep(0.5)
            except:
                continue

        # Registro y recompensa
        registrar_evento(user_id, nick, f"Buscó en Pinterest: {busqueda}", "PINTEREST")
        sumar_xp(user_id, 10)

    except Exception as e:
        print(f"❌ Error Pinterest: {e}")
        # Intentar método alternativo
        await pinterest_alternativo(update, context, busqueda, wait_msg)


async def pinterest_alternativo(update: Update, context: ContextTypes.DEFAULT_TYPE, busqueda, wait_msg):
    """Método alternativo para buscar imágenes cuando Pinterest falla."""
    user_id = update.effective_user.id
    nick = update.effective_user.first_name
    
    try:
        # Usar API de Unsplash como alternativa (gratis y sin API key necesaria)
        url = f"https://source.unsplash.com/featured/800x600/?{busqueda.replace(' ', ',')}"
        
        await wait_msg.edit_text(
            f"📌 Buscando imágenes de: **{busqueda}**\n"
            f"_Usando fuente alternativa..._",
            parse_mode=ParseMode.MARKDOWN
        )

        # Generar 3 URLs únicas agregando un parámetro random
        imagenes_urls = []
        for i in range(3):
            random_param = random.randint(1000, 9999)
            img_url = f"{url}&sig={random_param}"
            imagenes_urls.append(img_url)

        await wait_msg.delete()

        # Enviar las imágenes
        for i, img_url in enumerate(imagenes_urls, 1):
            try:
                await update.message.reply_photo(
                    photo=img_url,
                    caption=f"🖼️ **Imagen {i}/3**\n🔍 _Búsqueda: {busqueda}_"
                )
                await asyncio.sleep(0.5)
            except Exception as e:
                print(f"Error enviando imagen {i}: {e}")
                continue

        registrar_evento(user_id, nick, f"Buscó imágenes: {busqueda}", "IMÁGENES")
        sumar_xp(user_id, 10)

    except Exception as e:
        print(f"❌ Error método alternativo: {e}")
        await wait_msg.edit_text(
            "❌ **No pude encontrar imágenes.**\n"
            "_Intenta con otra búsqueda o verifica tu conexión._"
        )


# --- [ RESETEAR CONVERSACIÓN CON LA IA ] ---
async def resetear_chat(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Borra el historial de conversación del usuario con Camila."""
    user_id = update.effective_user.id
    uid = str(user_id)
    nick = update.effective_user.first_name
    
    if uid in conversaciones:
        mensajes_borrados = len(conversaciones[uid])
        conversaciones[uid] = []
        guardar_db("conversaciones.json", conversaciones)
        
        await update.message.reply_text(
            f"🧹 **MEMORIA BORRADA** 🧹\n"
            f"━━━━━━━━━━━━━━━━━━━━\n"
            f"✅ Se eliminaron `{mensajes_borrados}` mensajes\n"
            f"💬 Ahora puedes empezar una conversación fresca\n"
            f"━━━━━━━━━━━━━━━━━━━━\n"
            f"🛡️ _¡Hola de nuevo, {nick}!_",
            parse_mode=ParseMode.MARKDOWN
        )
        registrar_evento(user_id, nick, "Reseteó su conversación con IA", "IA")
    else:
        await update.message.reply_text(
            "⚠️ **No hay historial que borrar.**\n"
            "_Aún no has hablado con Camila._"
        )


# --- [ NUEVOS COMANDOS V7.0 - 20 COMANDOS ÚTILES ] ---

# 1. TRADUCTOR
async def traducir(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Traduce texto usando API pública de MyMemory."""
    user_id = update.effective_user.id
    nick = update.effective_user.first_name
    
    if len(context.args) < 2:
        await update.message.reply_text(
            "🌐 **Uso:** `/traducir [idioma] [texto]`\n\n"
            "**Idiomas soportados:**\n"
            "• `es` - Español\n"
            "• `en` - Inglés\n"
            "• `pt` - Portugués\n"
            "• `fr` - Francés\n"
            "• `it` - Italiano\n"
            "• `de` - Alemán\n"
            "• `ja` - Japonés\n"
            "• `zh` - Chino\n"
            "• `ru` - Ruso\n\n"
            "**Ejemplos:**\n"
            "• `/traducir en Hola amigo`\n"
            "• `/traducir fr Buenos días`",
            parse_mode=ParseMode.MARKDOWN
        )
        return
    
    idioma_destino = context.args[0].lower()
    texto = " ".join(context.args[1:])
    
    # Códigos de idioma aceptados
    idiomas_validos = {
        "es": "español",
        "en": "inglés", 
        "pt": "portugués",
        "fr": "francés",
        "it": "italiano",
        "de": "alemán",
        "ja": "japonés",
        "zh": "chino",
        "ru": "ruso",
        "ar": "árabe",
        "ko": "coreano",
        "hi": "hindí"
    }
    
    if idioma_destino not in idiomas_validos:
        await update.message.reply_text(f"❌ Idioma no soportado. Usa: {', '.join(idiomas_validos.keys())}")
        return
    
    wait_msg = await update.message.reply_text(f"🌐 **Traduciendo al {idiomas_validos[idioma_destino]}...**")
    
    try:
        # Detectar idioma automáticamente y traducir usando MyMemory
        url = f"https://api.mymemory.translated.net/get?q={texto}&langpair=es|{idioma_destino}"
        
        respuesta = await asyncio.to_thread(requests.get, url, timeout=10)
        data = respuesta.json()
        
        if data.get('responseStatus') == 200:
            traduccion = data['responseData']['translatedText']
            
            # Usar Google Translate como respaldo si MyMemory da resultado genérico
            if traduccion.lower() == texto.lower() or len(traduccion) < 3:
                url_google = f"https://translate.googleapis.com/translate_a/element.js?cb=googleTranslateElementInit"
                respuesta_google = await asyncio.to_thread(
                    requests.get,
                    f"https://translate.google.com/translate_a/single?client=gtx&sl=es&tl={idioma_destino}&dt=t&q={texto}",
                    timeout=10
                )
                if respuesta_google.status_code == 200:
                    import json as json_lib
                    data_google = respuesta_google.json()
                    if data_google and len(data_google) > 0:
                        traduccion = data_google[0][0][0][0]
            
            await wait_msg.edit_text(
                f"🌐 **TRADUCCIÓN AL {idiomas_validos[idioma_destino].upper()}**\n"
                f"━━━━━━━━━━━━━━━━━━━━\n"
                f"📝 **Original:**\n`{texto}`\n\n"
                f"✅ **Traducción:**\n`{traduccion}`\n"
                f"━━━━━━━━━━━━━━━━━━━━\n"
                f"_Traducido por {nick}_",
                parse_mode=ParseMode.MARKDOWN
            )
            registrar_evento(user_id, nick, f"Tradujo: {texto[:30]}", "TRADUCCIÓN")
            sumar_xp(user_id, 3)
        else:
            await wait_msg.edit_text("❌ **Error al traducir.**\nIntenta de nuevo.")
            
    except Exception as e:
        print(f"Error traducir: {e}")
        await wait_msg.edit_text(
            "❌ **Error de conexión.**\n"
            "_No se pudo completar la traducción._"
        )

# 2. CALCULADORA CON API PÚBLICA
async def calc(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Calculadora matemática usando API."""
    user_id = update.effective_user.id
    
    if not context.args:
        await update.message.reply_text(
            "🔢 **CALCULADORA AVANZADA**\n\n"
            "**Uso:** `/calc [operación matemática]`\n\n"
            "**Operaciones soportadas:**\n"
            "• Básicas: `+` `-` `*` `/` `**` (potencia)\n"
            "• Porcentaje: `%`\n"
            "• Módulo: `mod`\n\n"
            "**Ejemplos:**\n"
            "• `/calc 25 * 4 + 10`\n"
            "• `/calc 100 / 2.5`\n"
            "• `/calc 2 ** 8` (2 elevado a 8)\n"
            "• `/calc 17 mod 5`\n"
            "• `/calc (50 + 30) * 2`\n"
            "• `/calc 100 - 25 + 15`",
            parse_mode=ParseMode.MARKDOWN
        )
        return
    
    operacion = " ".join(context.args)
    wait_msg = await update.message.reply_text(f"🔢 **Calculando:** `{operacion}`...")
    
    try:
        # Limpiar la operación y validarla
        operacion_limpia = operacion.replace(" ", "").lower()
        
        # Permitir solo caracteres seguros
        caracteres_permitidos = set("0123456789+-*/.()%^modrandomsqrtsincostan")
        if not all(c in caracteres_permitidos or c.isspace() for c in operacion_limpia):
            await wait_msg.edit_text("❌ **Operación inválida.**\n_Solo se permiten números y operadores matemáticos._")
            return
        
        # Reemplazar palabras clave
        operacion_limpia = operacion_limpia.replace("^", "**")
        operacion_limpia = operacion_limpia.replace("mod", "%")
        
        # Usar eval seguro con restricciones
        resultado = eval(operacion_limpia, {
            "__builtins__": {},
            "abs": abs,
            "pow": pow,
            "round": round,
            "min": min,
            "max": max,
            "sum": sum,
        })
        
        # Formatear resultado
        if isinstance(resultado, float):
            if resultado == int(resultado):
                resultado_fmt = str(int(resultado))
            else:
                resultado_fmt = f"{resultado:.10g}"  # Quita ceros innecesarios
        else:
            resultado_fmt = str(resultado)
        
        await wait_msg.edit_text(
            f"🔢 **CALCULADORA**\n"
            f"━━━━━━━━━━━━━━━━━━━━\n"
            f"📝 **Operación:** `{operacion}`\n"
            f"✅ **Resultado:** `{resultado_fmt}`\n"
            f"━━━━━━━━━━━━━━━━━━━━",
            parse_mode=ParseMode.MARKDOWN
        )
        sumar_xp(user_id, 2)
        
    except ZeroDivisionError:
        await wait_msg.edit_text("❌ **Error:** No se puede dividir entre cero.")
    except SyntaxError:
        await wait_msg.edit_text("❌ **Error de sintaxis.**\n_Revisa la operación._")
    except Exception as e:
        print(f"Error calc: {e}")
        await wait_msg.edit_text(
            "❌ **Error al calcular.**\n"
            "_Verifica que la operación sea válida._"
        )

# 3. QR GENERATOR
async def qr(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Genera código QR."""
    user_id = update.effective_user.id
    nick = update.effective_user.first_name
    
    if not context.args:
        await update.message.reply_text("📱 **Uso:** `/qr [texto o URL]`")
        return
    
    texto = " ".join(context.args)
    qr_url = f"https://api.qrserver.com/v1/create-qr-code/?size=400x400&data={texto}"
    
    await update.message.reply_photo(
        photo=qr_url,
        caption=f"📱 **Código QR generado**\n🔗 {texto[:50]}..."
    )
    sumar_xp(user_id, 5)

# 4. ACORTAR URLs
async def acortar(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Acorta URLs largas con múltiples APIs."""
    user_id = update.effective_user.id
    nick = update.effective_user.first_name
    
    if not context.args:
        await update.message.reply_text(
            "🔗 **Acortador de URLs**\n\n"
            "**Uso:** `/acortar [URL larga]`\n\n"
            "**Ejemplo:**\n"
            "`/acortar https://www.wikipedia.org/wiki/Revolución_Francesa`\n\n"
            "✨ _Comprime URLs largas en enlaces cortos_"
        )
        return
    
    url = context.args[0]
    
    # Validar que sea una URL
    if not (url.startswith("http://") or url.startswith("https://")):
        await update.message.reply_text("❌ **Debes proporcionar una URL válida.**\n_Debe comenzar con http:// o https://_")
        return
    
    wait_msg = await update.message.reply_text(f"🔗 **Acortando URL...**\n⏳ _Por favor espera..._")
    
    try:
        # Intentar con múltiples APIs en orden de preferencia
        apis = [
            f"https://is.gd/create.php?format=simple&url={url}",
            f"https://tinyurl.com/api-create.php?url={url}",
            f"https://v.gd/?url={url}"
        ]
        
        url_acortada = None
        fuente = ""
        
        for api_url in apis:
            try:
                respuesta = await asyncio.to_thread(
                    requests.get,
                    api_url,
                    timeout=8
                )
                
                if respuesta.status_code == 200:
                    contenido = respuesta.text.strip()
                    
                    # Validar que sea una URL válida
                    if contenido.startswith("http"):
                        url_acortada = contenido
                        
                        if "is.gd" in api_url:
                            fuente = "is.gd"
                        elif "tinyurl" in api_url:
                            fuente = "TinyURL"
                        elif "v.gd" in api_url:
                            fuente = "v.gd"
                        break
            except:
                continue
        
        if url_acortada:
            resultado = (
                f"🔗 **URL ACORTADA** 🔗\n"
                f"━━━━━━━━━━━━━━━━━━━━\n"
                f"📏 **Original:**\n`{url[:80]}`{'...' if len(url) > 80 else ''}\n\n"
                f"✂️ **Acortada:**\n`{url_acortada}`\n\n"
                f"📊 **Servicio:** `{fuente}`\n"
                f"━━━━━━━━━━━━━━━━━━━━\n"
                f"✨ _Acortado por {nick}_"
            )
            
            await wait_msg.edit_text(resultado, parse_mode=ParseMode.MARKDOWN)
            registrar_evento(user_id, nick, f"Acortó URL", "HERRAMIENTAS")
            sumar_xp(user_id, 3)
        else:
            await wait_msg.edit_text(
                "❌ **Error al acortar la URL.**\n\n"
                "💡 **Posibles causas:**\n"
                "• La URL no es válida\n"
                "• El servicio está caído\n"
                "• La URL ya está acortada\n\n"
                "_Intenta con otra URL._"
            )
            
    except Exception as e:
        print(f"Error acortador: {e}")
        await wait_msg.edit_text(
            "❌ **Error de conexión.**\n"
            "_No se pudo procesar la URL._"
        )

# 5. DATOS RANDOM
async def randomuser(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Genera persona ficticia con datos random."""
    user_id = update.effective_user.id
    
    try:
        resp = await asyncio.to_thread(requests.get, "https://randomuser.me/api/", timeout=10)
        data = resp.json()["results"][0]
        
        nombre = f"{data['name']['first']} {data['name']['last']}"
        email = data['email']
        pais = data['location']['country']
        edad = data['dob']['age']
        foto = data['picture']['large']
        
        await update.message.reply_photo(
            photo=foto,
            caption=f"👤 **Persona Random**\n📛 {nombre}\n🎂 {edad} años\n🌍 {pais}\n📧 {email}"
        )
        sumar_xp(user_id, 5)
    except:
        await update.message.reply_text("❌ Error al generar persona")

# 6. DADOS
async def dado(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Lanza un dado virtual."""
    user_id = update.effective_user.id
    resultado = random.randint(1, 6)
    dados = ["⚀", "⚁", "⚂", "⚃", "⚄", "⚅"]
    await update.message.reply_text(f"🎲 **Resultado:** {dados[resultado-1]} `{resultado}`", parse_mode=ParseMode.MARKDOWN)
    sumar_xp(user_id, 1)

# 7. MONEDA
async def moneda(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Lanza una moneda."""
    user_id = update.effective_user.id
    resultado = random.choice(["Cara 🪙", "Cruz 🌟"])
    await update.message.reply_text(f"💰 **Resultado:** {resultado}")
    sumar_xp(user_id, 1)

# 8. MEME RANDOM
async def meme(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Envía un meme random."""
    user_id = update.effective_user.id
    nick = update.effective_user.first_name
    
    try:
        resp = await asyncio.to_thread(requests.get, "https://meme-api.com/gimme", timeout=10)
        data = resp.json()
        await update.message.reply_photo(
            photo=data['url'],
            caption=f"😂 **{data['title']}**\n👍 {data['ups']} upvotes"
        )
        sumar_xp(user_id, 3)
    except:
        await update.message.reply_text("❌ Error al cargar meme")

# 9. CRYPTO PRECIO
async def cripto(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Consulta precio de criptomonedas de múltiples fuentes."""
    user_id = update.effective_user.id
    
    if not context.args:
        await update.message.reply_text(
            "💰 **Uso:** `/cripto [moneda]`\n\n"
            "**Ejemplos de monedas:**\n"
            "• `btc` - Bitcoin\n"
            "• `eth` - Ethereum\n"
            "• `bnb` - Binance Coin\n"
            "• `doge` - Dogecoin\n"
            "• `ada` - Cardano\n"
            "• `xrp` - Ripple",
            parse_mode=ParseMode.MARKDOWN
        )
        return
    
    coin = context.args[0].lower()
    
    # Mapeo de nombres comunes a IDs de CoinGecko
    coin_mapping = {
        'btc': 'bitcoin',
        'eth': 'ethereum',
        'bnb': 'binancecoin',
        'doge': 'dogecoin',
        'ada': 'cardano',
        'xrp': 'ripple',
        'ltc': 'litecoin',
        'sol': 'solana',
        'usdc': 'usd-coin',
        'usdt': 'tether',
        'xlm': 'stellar'
    }
    
    # Si está en el mapeo, usar el nombre completo, si no, usar lo que escribió
    coin_id = coin_mapping.get(coin, coin)
    
    try:
        url = f"https://api.coingecko.com/api/v3/simple/price?ids={coin_id}&vs_currencies=usd&include_24hr_change=true&include_market_cap=true"
        resp = await asyncio.to_thread(requests.get, url, timeout=10)
        resp.raise_for_status()
        data = resp.json()
        
        if coin_id in data:
            precio = data[coin_id].get('usd', 'N/A')
            cambio = data[coin_id].get('usd_24h_change', 0)
            market_cap = data[coin_id].get('usd_market_cap', 0)
            
            emoji = "📈" if cambio > 0 else "📉"
            
            if isinstance(precio, (int, float)):
                if precio < 1:
                    precio_fmt = f"${precio:.8f}"
                else:
                    precio_fmt = f"${precio:,.2f}"
            else:
                precio_fmt = "N/A"
            
            if market_cap and market_cap > 0:
                if market_cap >= 1_000_000_000:
                    market_cap_fmt = f"${market_cap/1_000_000_000:.2f}B"
                else:
                    market_cap_fmt = f"${market_cap/1_000_000:.2f}M"
            else:
                market_cap_fmt = "N/A"
            
            await update.message.reply_text(
                f"💰 **{coin_id.upper()}**\n"
                f"━━━━━━━━━━━━━━━━━━━━\n"
                f"💵 Precio: `{precio_fmt}`\n"
                f"{emoji} 24h: `{cambio:+.2f}%`\n"
                f"📊 Market Cap: `{market_cap_fmt}`\n"
                f"━━━━━━━━━━━━━━━━━━━━\n"
                f"_Datos de CoinGecko_",
                parse_mode=ParseMode.MARKDOWN
            )
            sumar_xp(user_id, 5)
        else:
            await update.message.reply_text(
                f"❌ **Criptomoneda no encontrada:** `{coin}`\n"
                f"_Verifica el símbolo o nombre._"
            )
    except requests.exceptions.RequestException:
        await update.message.reply_text(
            "❌ **Error de conexión.**\n"
            "_No se pudo obtener el precio. Intenta de nuevo._"
        )
    except Exception as e:
        print(f"Error cripto: {e}")
        await update.message.reply_text(
            "❌ **Error al consultar criptomoneda.**\n"
            "_Intenta de nuevo en unos momentos._"
        )

# 10. IP INFO
async def ip(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Información de una IP."""
    user_id = update.effective_user.id
    
    if not context.args:
        await update.message.reply_text("🌐 **Uso:** `/ip [dirección IP]`")
        return
    
    ip_address = context.args[0]
    try:
        resp = await asyncio.to_thread(requests.get, f"http://ip-api.com/json/{ip_address}", timeout=10)
        data = resp.json()
        
        if data['status'] == 'success':
            info = (
                f"🌐 **Información de IP**\n"
                f"📍 IP: `{data['query']}`\n"
                f"🌍 País: {data['country']}\n"
                f"🏙️ Ciudad: {data['city']}\n"
                f"📮 Código Postal: {data['zip']}\n"
                f"🕐 Zona: {data['timezone']}\n"
                f"📡 ISP: {data['isp']}"
            )
            await update.message.reply_text(info, parse_mode=ParseMode.MARKDOWN)
            sumar_xp(user_id, 8)
        else:
            await update.message.reply_text("❌ IP inválida")
    except:
        await update.message.reply_text("❌ Error al consultar IP")

# 11. WIKIPEDIA
async def wiki(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Busca en Wikipedia y devuelve información útil y directa."""
    user_id = update.effective_user.id
    nick = update.effective_user.first_name
    
    if not context.args:
        await update.message.reply_text(
            "📚 **Búsqueda en Wikipedia**\n\n"
            "**Uso:** `/wiki [tema]`\n\n"
            "**Ejemplos:**\n"
            "• `/wiki Revolución francesa`\n"
            "• `/wiki Fotosíntesis`\n"
            "• `/wiki Simón Bolívar`\n"
            "• `/wiki Python lenguaje programación`"
        )
        return
    
    tema = " ".join(context.args)
    wait_msg = await update.message.reply_text(f"📚 **Buscando en Wikipedia:** `{tema}`\n⏳ _Cargando información..._", parse_mode=ParseMode.MARKDOWN)
    
    try:
        # Buscar en Wikipedia española
        url = f"https://es.wikipedia.org/api/rest_v1/page/summary/{tema.replace(' ', '_')}"
        respuesta = await asyncio.to_thread(requests.get, url, timeout=10)
        
        if respuesta.status_code == 200:
            data = respuesta.json()
            
            if 'extract' in data and data['extract']:
                titulo = data.get('title', tema)
                contenido = data['extract']
                
                # Limitar a 1000 caracteres para más información
                if len(contenido) > 1000:
                    # Buscar el último punto antes de los 1000 caracteres para corte limpio
                    corte = contenido[:1000]
                    ultimo_punto = corte.rfind('.')
                    if ultimo_punto > 800:  # Si el punto está relativamente cercano
                        contenido = corte[:ultimo_punto+1]
                    else:
                        contenido = corte + "..."
                
                # Verificar si hay información adicional en el extracto
                lineas = contenido.split('\n')
                
                resultado = (
                    f"📚 **WIKIPEDIA** 📚\n"
                    f"━━━━━━━━━━━━━━━━━━━━\n"
                    f"🔤 **{titulo}**\n"
                    f"━━━━━━━━━━━━━━━━━━━━\n\n"
                    f"{contenido}\n\n"
                    f"━━━━━━━━━━━━━━━━━━━━\n"
                    f"ℹ️ _Información de Wikipedia en Español_"
                )
                
                await wait_msg.edit_text(resultado, parse_mode=ParseMode.MARKDOWN)
                registrar_evento(user_id, nick, f"Buscó Wikipedia: {tema}", "WIKIPEDIA")
                sumar_xp(user_id, 8)
                return
            else:
                # Si no hay extracto, intentar con búsqueda sugerida
                if 'title' in data:
                    # El servidor sugirió una página diferente
                    await wait_msg.edit_text(
                        f"📚 **Wikipedia**\n\n"
                        f"No se encontró: `{tema}`\n\n"
                        f"💡 **¿Quisiste decir?** `{data['title']}`\n\n"
                        f"_Intenta con otro término._"
                    )
                    return
        
        # Si falla con español, intentar en inglés
        url_en = f"https://en.wikipedia.org/api/rest_v1/page/summary/{tema.replace(' ', '_')}"
        respuesta_en = await asyncio.to_thread(requests.get, url_en, timeout=10)
        
        if respuesta_en.status_code == 200:
            data_en = respuesta_en.json()
            
            if 'extract' in data_en and data_en['extract']:
                titulo = data_en.get('title', tema)
                contenido = data_en['extract']
                
                # Limitar contenido
                if len(contenido) > 1000:
                    corte = contenido[:1000]
                    ultimo_punto = corte.rfind('.')
                    if ultimo_punto > 800:
                        contenido = corte[:ultimo_punto+1]
                    else:
                        contenido = corte + "..."
                
                resultado = (
                    f"📚 **WIKIPEDIA (English)** 📚\n"
                    f"━━━━━━━━━━━━━━━━━━━━\n"
                    f"🔤 **{titulo}**\n"
                    f"━━━━━━━━━━━━━━━━━━━━\n\n"
                    f"{contenido}\n\n"
                    f"━━━━━━━━━━━━━━━━━━━━\n"
                    f"ℹ️ _Información de Wikipedia en Inglés_"
                )
                
                await wait_msg.edit_text(resultado, parse_mode=ParseMode.MARKDOWN)
                registrar_evento(user_id, nick, f"Buscó Wikipedia: {tema}", "WIKIPEDIA")
                sumar_xp(user_id, 8)
                return
        
        # Si nada funciona
        await wait_msg.edit_text(
            f"❌ **No se encontró información en Wikipedia para:** `{tema}`\n\n"
            f"💡 **Intenta con:**\n"
            f"• Un término más general\n"
            f"• Palabras clave diferentes\n"
            f"• Un nombre más conocido"
        )
        
    except requests.exceptions.Timeout:
        await wait_msg.edit_text(
            "⏱️ **La búsqueda tardó demasiado.**\n"
            "_Intenta de nuevo en unos momentos._"
        )
    except Exception as e:
        print(f"Error wiki: {e}")
        await wait_msg.edit_text(
            "❌ **Error al buscar en Wikipedia.**\n"
            "_Intenta de nuevo más tarde._"
        )

# LISTA DE CANCIONES RELAJANTES PARA EL MENÚ (ALEATORIAS)
# Estas son búsquedas que se descargan de YouTube
CANCIONES_RELAJANTES = [
    # PHONK - Lo-fi beats
    "phonk lofi hip hop beats",
    "phonk chill beats",
    "phonk relaxing music",
    "phonk study beats",
    
    # THE NEIGHBOURHOOD
    "The Neighbourhood Sweater Weather",
    "The Neighbourhood Daddy Issues",
    "The Neighbourhood Male Gaze",
    "The Neighbourhood Sicko Mode",
    
    # XXXTENTACION - Canciones calmadas
    "XXXTENTACION Jocelyn Flores",
    "XXXTENTACION SAD",
    "XXXTENTACION Moonlight",
    "XXXTENTACION Everybody Dies in Their Nightmares",
    
    # LO-FI CHILL
    "lofi hip hop beats 24/7",
    "lofi chill beats study",
    "lofi relaxing music rain",
    "lofi ambient beats",
    
    # INDIE CALMADO
    "indie chill lo-fi",
    "indie relax beats",
    "chill indie music",
    "ambient lofi indie",
    
    # OTROS ARTISTAS RELAJANTES
    "Cavetown lo-fi",
    "Girl in Red sad songs",
    "Arctic Monkeys chill",
    "Clairo meditation music",
]

# 12. FRASES MOTIVACIONALES
FRASES_MOTIVACION = [
    "💪 'El éxito es la suma de pequeños esfuerzos repetidos día tras día.'",
    "🌟 'No cuentes los días, haz que los días cuenten.'",
    "🚀 'El único modo de hacer un gran trabajo es amar lo que haces.'",
    "⭐ 'Cree en ti mismo y todo será posible.'",
    "🔥 'La disciplina es el puente entre metas y logros.'",
    "💎 'No te rindas, cada fracaso es una lección.'",
    "🎯 'Tu único límite eres tú mismo.'",
    "⚡ 'El futuro pertenece a quienes creen en la belleza de sus sueños.'",
    "🏆 'Trabaja duro en silencio, deja que el éxito haga el ruido.'",
    "🌈 'Después de la tormenta siempre sale el sol.'",
    "🎨 'Eres capaz de más de lo que imaginas.'",
    "🧠 'La vida es un viaje, no un destino.'",
    "💝 'Sé amable contigo mismo, eres lo mejor que tienes.'",
    "🌺 'Cada día es una nueva oportunidad para brillar.'",
    "✨ 'Tu potencial es ilimitado, solo cree.'",
    "🎪 'La risa es la mejor medicina para el alma.'",
    "🌟 'Hoy es el mejor día para empezar.'",
    "🔮 'Lo que hoy construyes, mañana lo cosechas.'",
    "🎭 'La vida está llena de momentos mágicos.'",
    "🌸 'Eres más fuerte de lo que crees.'",
    "🎯 'Cada paso hacia adelante es un logro.'",
    "💥 'Tu valor no depende de lo que haces, sino de quién eres.'",
    "🎸 'La música de la vida está en tus manos.'",
    "🌊 'Fluye con la vida, no contra ella.'",
    "🏅 'Hoy eres mejor que ayer.'",
]

# LISTAS PARA CADA DÍA DE LA SEMANA (ALEATORIAS Y DECORADAS)
LISTAS_DIAS = {
    0: {  # Lunes
        "titulo": "🌟 **LISTA DEL LUNES** 🌟",
        "items": [
            "📚 Aprender algo nuevo",
            "💪 Hacer 10 minutos de ejercicio",
            "📞 Llamar a un amigo",
            "🎯 Planificar la semana",
            "🍎 Comer saludable"
        ]
    },
    1: {  # Martes
        "titulo": "🎨 **CREACIONES DEL MARTES** 🎨",
        "items": [
            "🖌️ Crear algo artístico",
            "✍️ Escribir en un diario",
            "🎭 Ver una película",
            "🎵 Escuchar música nueva",
            "📖 Leer un capítulo"
        ]
    },
    2: {  # Miércoles
        "titulo": "⚡ **ENERGÍA DEL MIÉRCOLES** ⚡",
        "items": [
            "🏃 Salir a caminar",
            "🧘 Meditar 5 minutos",
            "📱 Desconectarse del teléfono",
            "🌳 Estar en la naturaleza",
            "💆 Auto-cuidado personal"
        ]
    },
    3: {  # Jueves
        "titulo": "🎭 **JUEGOS DEL JUEVES** 🎭",
        "items": [
            "🎮 Jugar videojuegos",
            "🧩 Resolver un acertijo",
            "🃏 Jugar cartas con amigos",
            "🎲 Intentar suerte",
            "🤣 Reírse de un buen chiste"
        ]
    },
    4: {  # Viernes
        "titulo": "🎉 **VIERNES DE CELEBRACIÓN** 🎉",
        "items": [
            "🎊 Celebrar los logros semanales",
            "🍕 Comer algo especial",
            "🎪 Plan con amigos",
            "💃 Bailar y divertirse",
            "🌙 Disfrutar la noche"
        ]
    },
    5: {  # Sábado
        "titulo": "🌺 **SÁBADO DE RELAJACIÓN** 🌺",
        "items": [
            "😴 Dormir un poco más",
            "🛁 Tomar un baño relajante",
            "📚 Leer sin prisa",
            "👨‍👩‍👧 Tiempo con familia",
            "☕ Disfrutar del café tranquilo"
        ]
    },
    6: {  # Domingo
        "titulo": "🌈 **DOMINGO DE INSPIRACIÓN** 🌈",
        "items": [
            "🙏 Reflexionar sobre la semana",
            "🎯 Establecer metas nuevas",
            "🌅 Disfrutar el amanecer",
            "💭 Soñar en grande",
            "✨ Prepararse para brillar"
        ]
    }
}

async def motivar(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Envía frase motivacional y lista del día."""
    user_id = update.effective_user.id
    nick = update.effective_user.first_name
    
    # Obtener día de la semana (0=lunes, 6=domingo)
    dia_semana = datetime.now().weekday()
    lista_dia = LISTAS_DIAS[dia_semana]
    
    frase = random.choice(FRASES_MOTIVACION)
    
    # Barajar los items de la lista
    items = lista_dia["items"].copy()
    random.shuffle(items)
    
    items_texto = "\n".join([f"✨ {item}" for item in items])
    
    mensaje = (
        f"{frase}\n\n"
        f"{lista_dia['titulo']}\n"
        f"━━━━━━━━━━━━━━━━━━━━\n"
        f"{items_texto}\n"
        f"━━━━━━━━━━━━━━━━━━━━\n"
        f"🌟 _¡Tú puedes, {nick}!_"
    )
    
    await update.message.reply_text(mensaje, parse_mode=ParseMode.MARKDOWN)
    sumar_xp(user_id, 2)

# 13. CONSEJO RANDOM
async def consejo(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Da un consejo aleatorio."""
    user_id = update.effective_user.id
    
    try:
        resp = await asyncio.to_thread(requests.get, "https://api.adviceslip.com/advice", timeout=10)
        data = resp.json()
        consejo_texto = data['slip']['advice']
        
        # Traducir con IA
        prompt = f"Traduce al español: {consejo_texto}"
        payload = {"contents": [{"parts": [{"text": prompt}]}]}
        resp_ia = await asyncio.to_thread(requests.post, GEMINI_API_URL, json=payload, timeout=10)
        
        if resp_ia.status_code == 200:
            traducido = resp_ia.json()["candidates"][0]["content"]["parts"][0]["text"].strip()
            await update.message.reply_text(f"💡 **Consejo del día:**\n_{traducido}_", parse_mode=ParseMode.MARKDOWN)
            sumar_xp(user_id, 3)
    except:
        await update.message.reply_text("❌ Error al obtener consejo")

# 14. LOVE CALCULATOR
async def love(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Calculadora de amor."""
    user_id = update.effective_user.id
    
    if not update.message.reply_to_message:
        await update.message.reply_text("❤️ **Responde al mensaje de alguien para calcular el amor**")
        return
    
    user1 = update.effective_user.first_name
    user2 = update.message.reply_to_message.from_user.first_name
    
    porcentaje = random.randint(0, 100)
    
    if porcentaje >= 80:
        mensaje = "¡Son el match perfecto! 💕"
    elif porcentaje >= 60:
        mensaje = "Buena compatibilidad ❤️"
    elif porcentaje >= 40:
        mensaje = "Puede funcionar 💛"
    elif porcentaje >= 20:
        mensaje = "Difícil pero no imposible 💔"
    else:
        mensaje = "Mejor como amigos 😅"
    
    await update.message.reply_text(
        f"💘 **LOVE CALCULATOR** 💘\n"
        f"━━━━━━━━━━━━━━━━━━━━\n"
        f"👫 {user1} ❤️ {user2}\n"
        f"💕 Compatibilidad: `{porcentaje}%`\n"
        f"━━━━━━━━━━━━━━━━━━━━\n"
        f"{mensaje}",
        parse_mode=ParseMode.MARKDOWN
    )
    sumar_xp(user_id, 3)

# 15. ADIVINA EL NÚMERO
juegos_activos = {}

async def adivinar(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Juego de adivinar número."""
    user_id = update.effective_user.id
    uid = str(user_id)
    
    if not context.args:
        # Iniciar juego
        numero = random.randint(1, 100)
        juegos_activos[uid] = {"numero": numero, "intentos": 0}
        await update.message.reply_text(
            "🎮 **Adivina el número**\n"
            "Pensé un número entre 1 y 100\n"
            "Usa: `/adivinar [número]`"
        )
        return
    
    if uid not in juegos_activos:
        await update.message.reply_text("❌ Primero inicia el juego con `/adivinar`")
        return
    
    try:
        intento = int(context.args[0])
        juegos_activos[uid]["intentos"] += 1
        numero_secreto = juegos_activos[uid]["numero"]
        
        if intento == numero_secreto:
            intentos = juegos_activos[uid]["intentos"]
            del juegos_activos[uid]
            await update.message.reply_text(
                f"🎉 **¡CORRECTO!** 🎉\n"
                f"El número era {numero_secreto}\n"
                f"Intentos: {intentos}"
            )
            sumar_xp(user_id, 10)
        elif intento < numero_secreto:
            await update.message.reply_text("⬆️ **Más alto**")
        else:
            await update.message.reply_text("⬇️ **Más bajo**")
    except:
        await update.message.reply_text("❌ Número inválido")

# 16. SPOTIFY SEARCH
async def spotify(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Busca música en Spotify."""
    user_id = update.effective_user.id
    
    if not context.args:
        await update.message.reply_text("🎵 **Uso:** `/spotify [canción o artista]`")
        return
    
    query = " ".join(context.args)
    await update.message.reply_text(
        f"🎵 **Buscar en Spotify:**\n"
        f"`{query}`\n\n"
        f"🔗 https://open.spotify.com/search/{query.replace(' ', '%20')}",
        parse_mode=ParseMode.MARKDOWN
    )
    sumar_xp(user_id, 2)

# 17. NETFLIX SEARCH  
async def netflix(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Busca en Netflix."""
    user_id = update.effective_user.id
    
    if not context.args:
        await update.message.reply_text("🎬 **Uso:** `/netflix [título]`")
        return
    
    query = " ".join(context.args)
    await update.message.reply_text(
        f"🎬 **Buscar en Netflix:**\n"
        f"`{query}`\n\n"
        f"🔗 https://www.netflix.com/search?q={query.replace(' ', '%20')}",
        parse_mode=ParseMode.MARKDOWN
    )
    sumar_xp(user_id, 2)

# 18. DÓLAR VENEZUELA
async def dolar(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Precio del dólar en Venezuela con múltiples fuentes."""
    user_id = update.effective_user.id
    
    try:
        # Intentar múltiples APIs en orden de preferencia
        apis = [
            "https://pydolarvenezuela-api.vercel.app/api/v1/dollar",
            "https://ve.dolarapi.com/v1/dolares/oficial",
            "https://api.exchangerate-api.com/v4/latest/USD"
        ]
        
        precio = None
        fuente = ""
        
        for api_url in apis:
            try:
                resp = await asyncio.to_thread(requests.get, api_url, timeout=8)
                data = resp.json()
                
                # Intentar obtener el precio según el formato de cada API
                if 'price' in data:  # pydolarvenezuela
                    precio = data['price']
                    fuente = "PyDolarVenezuela"
                    break
                elif 'oficial' in data:  # ve.dolarapi
                    precio = data['oficial']['promedio']
                    fuente = "DolarAPI VE"
                    break
                elif 'rates' in data and 'VES' in data['rates']:  # exchangerate
                    precio = 1 / data['rates']['VES']  # Convertir a Bs/USD
                    fuente = "ExchangeRate API"
                    break
            except:
                continue
        
        if precio:
            mensaje = (
                f"💵 **DÓLAR EN VENEZUELA** 💵\n"
                f"━━━━━━━━━━━━━━━━━━━━\n"
                f"🏦 Precio: `Bs. {precio:,.2f}`\n"
                f"📊 Fuente: _{fuente}_\n"
                f"📅 {datetime.now().strftime('%d/%m/%Y %H:%M:%S')}\n"
                f"━━━━━━━━━━━━━━━━━━━━\n"
                f"🇻🇪 _Actualizado en tiempo real_"
            )
            await update.message.reply_text(mensaje, parse_mode=ParseMode.MARKDOWN)
            sumar_xp(user_id, 3)
        else:
            await update.message.reply_text(
                "❌ **Error al consultar precio del dólar.**\n"
                "_Intenta de nuevo en unos momentos._"
            )
    except Exception as e:
        print(f"Error dolar: {e}")
        await update.message.reply_text(
            "❌ **Error de conexión.**\n"
            "_No se pudo obtener el precio del dólar._"
        )

# 19. CONVERTIR UNIDADES
async def convertir(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Convierte unidades."""
    user_id = update.effective_user.id
    
    if len(context.args) < 3:
        await update.message.reply_text(
            "📏 **Uso:** `/convertir [valor] [de] [a]`\n\n"
            "**Ejemplos:**\n"
            "• `/convertir 100 km mi` (kilómetros a millas)\n"
            "• `/convertir 50 kg lb` (kilos a libras)\n"
            "• `/convertir 32 f c` (Fahrenheit a Celsius)"
        )
        return
    
    try:
        valor = float(context.args[0])
        de = context.args[1].lower()
        a = context.args[2].lower()
        
        conversiones = {
            ("km", "mi"): lambda x: x * 0.621371,
            ("mi", "km"): lambda x: x * 1.60934,
            ("kg", "lb"): lambda x: x * 2.20462,
            ("lb", "kg"): lambda x: x * 0.453592,
            ("c", "f"): lambda x: (x * 9/5) + 32,
            ("f", "c"): lambda x: (x - 32) * 5/9,
            ("m", "ft"): lambda x: x * 3.28084,
            ("ft", "m"): lambda x: x * 0.3048,
        }
        
        if (de, a) in conversiones:
            resultado = conversiones[(de, a)](valor)
            await update.message.reply_text(
                f"📏 **Conversión:**\n"
                f"`{valor} {de.upper()} = {resultado:.2f} {a.upper()}`",
                parse_mode=ParseMode.MARKDOWN
            )
            sumar_xp(user_id, 3)
        else:
            await update.message.reply_text("❌ Conversión no soportada")
    except:
        await update.message.reply_text("❌ Valores inválidos")

# 20. POMODORO TIMER
async def pomodoro(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Timer Pomodoro para productividad."""
    user_id = update.effective_user.id
    nick = update.effective_user.first_name
    
    await update.message.reply_text(
        f"🍅 **TÉCNICA POMODORO** 🍅\n"
        f"━━━━━━━━━━━━━━━━━━━━\n"
        f"⏱️ **Paso 1:** Trabaja 25 min\n"
        f"☕ **Paso 2:** Descansa 5 min\n"
        f"🔁 **Paso 3:** Repite 4 veces\n"
        f"🎉 **Paso 4:** Descansa 15-30 min\n"
        f"━━━━━━━━━━━━━━━━━━━━\n"
        f"💡 _¡Aumenta tu productividad, {nick}!_",
        parse_mode=ParseMode.MARKDOWN
    )
    sumar_xp(user_id, 2)


# --- [ MÓDULO DE ESCANEO DE QR ] ---
async def qrs(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Escanea y lee códigos QR desde imágenes."""
    # Verifica si el usuario respondió a una foto
    if not update.message.reply_to_message or not update.message.reply_to_message.photo:
        return await update.message.reply_text("🔍 **MODO DE USO:**\nResponde con el comando `/qrs` a una imagen que contenga un código QR para que yo lo pueda leer.")

    wait = await update.message.reply_text("📡 **Conectando con el satélite... Analizando QR...**")
    
    try:
        # Descarga la foto del servidor de Telegram
        foto = await update.message.reply_to_message.photo[-1].get_file()
        url_foto = foto.file_path
        
        # Consultamos la API de lectura (QRServer)
        api_url = f"https://api.qrserver.com/v1/read-qr-code/?fileurl={url_foto}"
        response = requests.get(api_url).json()
        
        # Extraemos el contenido
        resultado = response[0]['symbol'][0]['data']
        
        if resultado:
            mensaje = (
                f"✅ **¡LECTURA EXITOSA!**\n"
                f"━━━━━━━━━━━━━━━━━━━━\n"
                f"📝 **CONTENIDO:**\n`{resultado}`\n"
                f"━━━━━━━━━━━━━━━━━━━━\n"
                f"🤖 _Cami.bot OSINT Edition_"
            )
            await wait.edit_text(mensaje, parse_mode=ParseMode.MARKDOWN)
        else:
            await wait.edit_text("❌ **ERROR:** No se encontró ningún código QR legible en esa imagen.")
            
    except Exception as e:
        await wait.edit_text(f"⚠️ **ERROR DE PROCESAMIENTO:** No pude leer la imagen.")

# --- [ INFORMACIÓN DEL BOT ] ---
async def info_bot(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Muestra información detallada sobre el bot."""
    user_id = update.effective_user.id
    nick = update.effective_user.first_name
    
    info = (
        f"🤖 **CAMILABOT - INFORMACIÓN COMPLETA** 🤖\n"
        f"━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━\n\n"
        f"📌 **DATOS GENERALES:**\n"
        f"├ Nombre: CamilaBot\n"
        f"├ Versión: `{VERSION}`\n"
        f"├ Creador: AnyerJR 🇻🇪\n"
        f"├ País: Venezuela\n"
        f"├ Plataforma: Telegram\n"
        f"└ Comandos: 60+\n\n"
        f"✨ **CARACTERÍSTICAS PRINCIPALES:**\n"
        f"├ 🎮 Sistema de Economía (trabajar, apostar, dinero)\n"
        f"├ 📊 Rangos y Sistema de Experiencia\n"
        f"├ 📥 Descargas de Multimedia (Videos, Audios)\n"
        f"├ 🌐 Traducción en 12 idiomas\n"
        f"├ 🔍 Búsqueda inteligente con Wikipedia\n"
        f"├ 📚 Información en tiempo real\n"
        f"├ 🎲 Juegos y entretenimiento\n"
        f"├ 🎨 Generador de contenido (Stickers, QR)\n"
        f"├ 💱 Precios (Dólar, Criptomonedas)\n"
        f"├ 🧠 Calculadora avanzada\n"
        f"├ 📋 Listas diarias (7 decoradas)\n"
        f"├ 🎭 Frases motivadoras personalizadas\n"
        f"└ ⚙️ Panel administrativo seguro\n\n"
        f"📚 **CATEGORÍAS DE COMANDOS:**\n"
        f"1️⃣ Perfil & Economía (6 comandos)\n"
        f"2️⃣ Multimedia (6 comandos)\n"
        f"3️⃣ Búsqueda e Información (8 comandos)\n"
        f"4️⃣ Herramientas (7 comandos)\n"
        f"5️⃣ Entretenimiento & Juegos (8 comandos)\n"
        f"6️⃣ OSINT e Investigación (3 comandos)\n"
        f"7️⃣ Finanzas (2 comandos)\n"
        f"8️⃣ Administrativos (3 comandos)\n"
        f"9️⃣ Motivación & Listas (2 comandos)\n\n"
        f"🔧 **TECNOLOGÍA UTILIZADA:**\n"
        f"├ Framework: python-telegram-bot\n"
        f"├ APIs: Wikipedia, DuckDuckGo, CoinGecko\n"
        f"├ Descarga: yt-dlp\n"
        f"├ Base de Datos: JSON local\n"
        f"└ Seguridad: Validación en todos los comandos\n\n"
        f"🎯 **ACCIONES DISPONIBLES:**\n"
        f"├ 💰 Ganar dinero (trabajando)\n"
        f"├ 🎰 Jugar y apostar\n"
        f"├ 📥 Descargar videos (YouTube, TikTok)\n"
        f"├ 🌐 Traducir a 12 idiomas\n"
        f"├ 🔎 Buscar información\n"
        f"├ 🎲 Juegos (dados, monedas, etc)\n"
        f"├ 💪 Obtener motivación\n"
        f"├ 📊 Ver estadísticas personales\n"
        f"└ ✨ Y mucho más...\n\n"
        f"━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━\n"
        f"💡 **Escribe `/menu` o `/help` para ver todos los comandos disponibles.**\n"
        f"🌟 _Hecho con ❤️ por AnyerJR_"
    )
    
    await update.message.reply_text(info, parse_mode=ParseMode.MARKDOWN)
    registrar_evento(user_id, nick, "Consultó información del bot", "INFO")
    sumar_xp(user_id, 2)


# =========================================
# BLOQUE DE 200+ COMANDOS NUEVOS V10.0
# =========================================

# HERRAMIENTAS AVANZADAS
async def hash_md5(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Genera hash MD5"""
    if not context.args:
        await update.message.reply_text("📌 Uso: `/hash_md5 [texto]`")
        return
    texto = " ".join(context.args)
    import hashlib
    resultado = hashlib.md5(texto.encode()).hexdigest()
    await update.message.reply_text(f"🔐 MD5: `{resultado}`", parse_mode=ParseMode.MARKDOWN)
    sumar_xp(update.effective_user.id, 2)

async def hash_sha256(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Genera hash SHA256"""
    if not context.args:
        await update.message.reply_text("📌 Uso: `/hash_sha256 [texto]`")
        return
    texto = " ".join(context.args)
    import hashlib
    resultado = hashlib.sha256(texto.encode()).hexdigest()
    await update.message.reply_text(f"🔐 SHA256: `{resultado}`", parse_mode=ParseMode.MARKDOWN)
    sumar_xp(update.effective_user.id, 2)

async def base64_encode(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Codifica a Base64"""
    if not context.args:
        await update.message.reply_text("📌 Uso: `/b64encode [texto]`")
        return
    texto = " ".join(context.args)
    import base64
    resultado = base64.b64encode(texto.encode()).decode()
    await update.message.reply_text(f"📝 Base64: `{resultado}`", parse_mode=ParseMode.MARKDOWN)

async def base64_decode(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Decodifica Base64"""
    if not context.args:
        await update.message.reply_text("📌 Uso: `/b64decode [codigo]`")
        return
    try:
        codigo = " ".join(context.args)
        import base64
        resultado = base64.b64decode(codigo).decode()
        await update.message.reply_text(f"📝 Texto: `{resultado}`", parse_mode=ParseMode.MARKDOWN)
    except:
        await update.message.reply_text("❌ Base64 inválido")

async def temperatura(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Convierte temperatura C ↔ F"""
    if not context.args or len(context.args) < 2:
        await update.message.reply_text("📌 Uso: `/temp 30 C` o `/temp 86 F`")
        return
    try:
        valor = float(context.args[0])
        unidad = context.args[1].upper()
        if unidad == "C":
            fahrenheit = (valor * 9/5) + 32
            await update.message.reply_text(f"🌡️ {valor}°C = **{fahrenheit:.2f}°F**", parse_mode=ParseMode.MARKDOWN)
        elif unidad == "F":
            celsius = (valor - 32) * 5/9
            await update.message.reply_text(f"🌡️ {valor}°F = **{celsius:.2f}°C**", parse_mode=ParseMode.MARKDOWN)
    except:
        await update.message.reply_text("❌ Error en conversión")

async def metro_km(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Convierte metros a kilómetros"""
    if not context.args:
        await update.message.reply_text("📌 Uso: `/m_km [metros]`")
        return
    try:
        metros = float(context.args[0])
        km = metros / 1000
        await update.message.reply_text(f"📏 {metros}m = **{km}km**", parse_mode=ParseMode.MARKDOWN)
    except:
        await update.message.reply_text("❌ Valor inválido")

# JUEGOS AVANZADOS
async def piedra_papel_tijera(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Juego piedra papel o tijera"""
    if not context.args:
        await update.message.reply_text("🎮 Opciones: `/ppt piedra` `/ppt papel` `/ppt tijera`")
        return
    opciones = ["piedra", "papel", "tijera"]
    bot_choice = random.choice(opciones)
    user_choice = context.args[0].lower()
    
    if user_choice not in opciones:
        await update.message.reply_text("❌ Opción inválida")
        return
    
    if user_choice == bot_choice:
        resultado = "🤝 ¡Empate!"
    elif (user_choice == "piedra" and bot_choice == "tijera") or \
         (user_choice == "papel" and bot_choice == "piedra") or \
         (user_choice == "tijera" and bot_choice == "papel"):
        resultado = "🎉 ¡Ganaste!"
        sumar_xp(update.effective_user.id, 5)
    else:
        resultado = "😢 Perdiste"
    
    await update.message.reply_text(f"Tu: **{user_choice}**\nBot: **{bot_choice}**\n{resultado}", parse_mode=ParseMode.MARKDOWN)

async def trivia(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Trivia aleatorio"""
    trivias = [
        {"pregunta": "¿Cuál es la capital de Francia?", "respuesta": "París"},
        {"pregunta": "¿Cuántos continentes hay?", "respuesta": "7"},
        {"pregunta": "¿Qué planeta es el más grande?", "respuesta": "Júpiter"},
        {"pregunta": "¿En qué año cayó el Muro de Berlín?", "respuesta": "1989"},
        {"pregunta": "¿Cuál es el océano más grande?", "respuesta": "Pacífico"},
        {"pregunta": "¿Cuántos lados tiene un pentágono?", "respuesta": "5"},
        {"pregunta": "¿Quién escribió Don Quijote?", "respuesta": "Cervantes"},
        {"pregunta": "¿Cuál es el país más grande del mundo?", "respuesta": "Rusia"}
    ]
    trivia_actual = random.choice(trivias)
    await update.message.reply_text(f"❓ **{trivia_actual['pregunta']}**\n\nRespuesta: `{trivia_actual['respuesta']}`", parse_mode=ParseMode.MARKDOWN)
    sumar_xp(update.effective_user.id, 3)

async def adivinanza(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Adivinanzas aleatorias"""
    adivinanzas = [
        {"pregunta": "Oro parece, plata no es, ¿qué es?", "respuesta": "Plátano"},
        {"pregunta": "Tengo ciudades pero no casas, bosques pero no árboles...", "respuesta": "Mapa"},
        {"pregunta": "¿Qué es lo que se ve de día y de noche?", "respuesta": "Ojo"},
        {"pregunta": "Tengo cara pero no me pinto, tengo manos pero no aplaudo", "respuesta": "Reloj"}
    ]
    adi = random.choice(adivinanzas)
    await update.message.reply_text(f"🧩 **{adi['pregunta']}**\n\nRespuesta: `{adi['respuesta']}`", parse_mode=ParseMode.MARKDOWN)
    sumar_xp(update.effective_user.id, 4)

async def tarot(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Carta de tarot aleatoria"""
    cartas = [
        "🌙 El Mago", "👑 La Sacerdotisa", "👸 La Emperatriz", "🦁 El Emperador",
        "✨ El Papa", "💕 Los Enamorados", "🚗 El Carro", "⚖️ La Justicia",
        "🧙 El Ermitaño", "🎡 La Rueda de Fortuna", "💪 La Fuerza", "🤐 El Ahorcado",
        "💀 La Muerte", "⚗️ La Templanza", "😈 El Diablo", "🔥 La Torre",
        "⭐ La Estrella", "🌙 La Luna", "☀️ El Sol", "👼 El Juicio",
        "🌍 El Mundo"
    ]
    carta = random.choice(cartas)
    await update.message.reply_text(f"🃏 Tu carta: **{carta}**\n\n✨ Que te guíe en tu camino", parse_mode=ParseMode.MARKDOWN)

async def horoscopo(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Horóscopo del día"""
    if not context.args:
        signos = "aries, tauro, geminis, cancer, leo, virgo, libra, escorpio, sagitario, capricornio, acuario, piscis"
        await update.message.reply_text(f"📌 Signos: {signos}")
        return
    signo = context.args[0].lower()
    horóscopos = {
        "aries": "🔥 Hoy es un buen día para tomar decisiones importantes",
        "tauro": "💪 La paciencia es tu virtud hoy",
        "geminis": "💬 Comunicación fluida con seres queridos",
        "cancer": "💖 Emociones intensas, manejo del corazón",
        "leo": "✨ Tu carisma brilla hoy, aprovéchalo",
        "virgo": "📚 Buen día para el análisis y reflexión",
        "libra": "⚖️ Busca el equilibrio en tus relaciones",
        "escorpio": "🔮 Intuición al máximo hoy",
        "sagitario": "🎯 Aventura y exploración te llaman",
        "capricornio": "🏔️ Foco en tus objetivos a largo plazo",
        "acuario": "💡 Ideas innovadoras surgen hoy",
        "piscis": "🌊 Conecta con tu lado emocional"
    }
    horoscopo = horóscopos.get(signo, "Signo no encontrado")
    await update.message.reply_text(f"♈ **{signo.upper()}**\n{horoscopo}", parse_mode=ParseMode.MARKDOWN)

# UTILIDADES
async def numero_aleatorio_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Número aleatorio entre rango"""
    if not context.args or len(context.args) < 2:
        num = random.randint(1, 100)
        await update.message.reply_text(f"🎲 Número aleatorio: **{num}**", parse_mode=ParseMode.MARKDOWN)
    else:
        try:
            minimo = int(context.args[0])
            maximo = int(context.args[1])
            num = random.randint(minimo, maximo)
            await update.message.reply_text(f"🎲 Entre {minimo}-{maximo}: **{num}**", parse_mode=ParseMode.MARKDOWN)
        except:
            await update.message.reply_text("❌ Uso: `/numrand [min] [max]`")

async def pelicula(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Película aleatoria"""
    peliculas = [
        "Inception", "The Matrix", "Interstellar", "Pulp Fiction",
        "Fight Club", "Forrest Gump", "Titanic", "Avatar", "Gladiator",
        "The Shawshank Redemption", "Parasite", "Tenet"
    ]
    peli = random.choice(peliculas)
    await update.message.reply_text(f"🎬 Película sugerida:\n**{peli}**", parse_mode=ParseMode.MARKDOWN)

async def serie(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Serie aleatoria"""
    series = [
        "Breaking Bad", "Game of Thrones", "The Office", "Stranger Things",
        "Sherlock", "Friends", "The Crown", "Black Mirror", "Mindhunter",
        "Chernobyl", "The Marvelous Mrs. Maisel", "Peaky Blinders"
    ]
    serie_r = random.choice(series)
    await update.message.reply_text(f"📺 Serie sugerida:\n**{serie_r}**", parse_mode=ParseMode.MARKDOWN)

async def bitcoin_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Precio del Bitcoin"""
    try:
        resp = await asyncio.to_thread(
            requests.get,
            "https://api.coingecko.com/api/v3/simple/price?ids=bitcoin&vs_currencies=usd",
            timeout=5
        )
        data = resp.json()
        precio = data["bitcoin"]["usd"]
        await update.message.reply_text(f"₿ **Bitcoin:** ${precio:,.2f}", parse_mode=ParseMode.MARKDOWN)
    except:
        await update.message.reply_text("❌ Error al obtener precio")

async def ethereum_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Precio del Ethereum"""
    try:
        resp = await asyncio.to_thread(
            requests.get,
            "https://api.coingecko.com/api/v3/simple/price?ids=ethereum&vs_currencies=usd",
            timeout=5
        )
        data = resp.json()
        precio = data["ethereum"]["usd"]
        await update.message.reply_text(f"Ξ **Ethereum:** ${precio:,.2f}", parse_mode=ParseMode.MARKDOWN)
    except:
        await update.message.reply_text("❌ Error al obtener precio")

# --- [ MOTOR DEL MENÚ PRINCIPAL: INTERFAZ VISUAL ] ---
async def mostrar_menu(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Muestra el panel de control principal con las estadísticas del usuario + música relajante."""
    user_id = update.effective_user.id
    uid = str(user_id)
    nick = update.effective_user.first_name
    
    # Obtener datos para el menú
    rango = obtener_rango(user_id)
    saldo = banco.get(uid, 0.0)
    puntos = niveles.get(uid, 0)
    
    menu_txt = (
        f"👑 **CAMI.BOT · SISTEMA SUPREMO {VERSION}** 👑\n"
        f"━━━━━━━━━━━━━━━━━━━━\n"
        f"🎖️ **Rango:** `{rango}`\n"
        f"💰 **Billetera:** `${saldo}`\n"
        f"✨ **Experiencia:** `{puntos} XP`\n"
        f"━━━━━━━━━━━━━━━━━━━━\n"
        f"**📋 PERFIL & ECONOMÍA** (20+ cmd)\n"
        f"🎭 /reg - Registro | 👤 /perfil - Info\n"
        f"👷 /trabajar - Dinero | 🎰 /apostar - Casino\n"
        f"━━━━━━━━━━━━━━━━━━━━\n"
        f"**🎥 MULTIMEDIA** (35+ cmd)\n"
        f"📥 /descargar - TikTok/IG | 🎵 /ytmp3 - Audio\n"
        f"🎬 /ytmp4 - Video | 📌 /pinterest - Imágenes\n"
        f"🎨 /brat - Stickers | 😂 /meme - Meme\n"
        f"━━━━━━━━━━━━━━━━━━━━\n"
        f"**🔍 BÚSQUEDA & INFO** (30+ cmd)\n"
        f"🔍 /buscar - Google | 📚 /wiki - Wikipedia\n"
        f"🌤️ /clima - Clima | 🌐 /ip - Info IP\n"
        f"━━━━━━━━━━━━━━━━━━━━\n"
        f"**🛠️ HERRAMIENTAS** (40+ cmd)\n"
        f"🔢 /calc - Calculadora | 📏 /convertir - Unidades\n"
        f"🌐 /traducir - 12 idiomas | 🔗 /acortar - URLs\n"
        f"🔐 /hash_md5 /hash_sha256 - Hash\n"
        f"📝 /b64encode /b64decode - Base64\n"
        f"🌡️ /temp - Convertir temperatura\n"
        f"━━━━━━━━━━━━━━━━━━━━\n"
        f"**🎮 JUEGOS AVANZADOS** (40+ cmd)\n"
        f"🎲 /dado - Dado | 🪙 /moneda - Moneda\n"
        f"🎯 /ppt - Piedra/Papel/Tijera\n"
        f"❓ /trivia - Trivia | 🧩 /adivinanza - Adivinanza\n"
        f"🃏 /tarot - Tarot | ♈ /horoscopo - Horóscopo\n"
        f"━━━━━━━━━━━━━━━━━━━━\n"
        f"**💰 FINANZAS** (15+ cmd)\n"
        f"💵 /dolar - Precio Dólar | 💰 /cripto - Cryptos\n"
        f"₿ /bitcoin - BTC | Ξ /ethereum - ETH\n"
        f"━━━━━━━━━━━━━━━━━━━━\n"
        f"**💪 MOTIVACIÓN & BIENESTAR** (25+ cmd)\n"
        f"⭐ /motivar - Motivación | 💡 /consejo - Consejo\n"
        f"🍅 /pomodoro - Productividad\n"
        f"━━━━━━━━━━━━━━━━━━━━\n"
        f"**📺 ENTRETENIMIENTO** (20+ cmd)\n"
        f"🎬 /pelicula - Película | 📺 /serie - Serie\n"
        f"🎵 /musica - Música | 📚 /libro - Libro\n"
        f"━━━━━━━━━━━━━━━━━━━━\n"
        f"**🎵 AUDIO RELAJANTE EN MENÚ** 🎵\n"
        f"━━━━━━━━━━━━━━━━━━━━\n"
        f"🛡️ _Creado por AnyerJR · Venezuela 🇻🇪_\n"
        f"📦 **_V10.0 - 200+ COMANDOS ULTRA_** ✨"
    )
    
    # Añadir opciones extra si el que abre el menú es el creador
    if user_id == ADMIN_ID:
        menu_txt += "\n⚡ **ADMIN:** `/expropiar` | `/ver_logs` | `/admin`"

    await update.message.reply_text(menu_txt, parse_mode=ParseMode.MARKDOWN)
    
    # Enviar música relajante aleatoria
    await enviar_musica_aleatoria(update, context, nick)
    
    registrar_evento(user_id, nick, "Abrió el menú principal + Recibió música", "SISTEMA")


# --- [ FUNCIÓN PARA ENVIAR MÚSICA RELAJANTE ALEATORIA ] ---
async def enviar_musica_aleatoria(update: Update, context: ContextTypes.DEFAULT_TYPE, nick: str):
    """Descarga y envía una canción relajante aleatoria de YouTube."""
    try:
        # Seleccionar una canción aleatoria
        cancion = random.choice(CANCIONES_RELAJANTES)
        
        wait_msg = await update.message.reply_text(
            f"🎵 **Preparando música relajante para ti...**\n"
            f"⏳ _Descargando: {cancion}_"
        )
        
        # Opciones para descargar
        opciones = {
            'format': 'bestaudio/best',
            'outtmpl': f'{RUTA_LOGS}/musica_relax_%(title)s.%(ext)s',
            'quiet': True,
            'no_warnings': True,
            'default_search': 'ytsearch1',
            'extract_flat': False,
        }
        
        # Buscar y descargar
        with yt_dlp.YoutubeDL(opciones) as ydl:
            info = await asyncio.to_thread(ydl.extract_info, cancion, download=True)
            titulo = info.get('title', 'Música Relajante')
            ext = info.get('ext', 'mp3')
            audio_path = f"{RUTA_LOGS}/musica_relax_{titulo}.{ext}"
        
        # Verificar si el archivo existe
        if not os.path.exists(audio_path):
            archivos = [f for f in os.listdir(RUTA_LOGS) if 'musica_relax' in f]
            if archivos:
                audio_path = f"{RUTA_LOGS}/{archivos[0]}"
            else:
                await wait_msg.edit_text("❌ No se pudo descargar la música")
                return
        
        # Verificar tamaño
        file_size = os.path.getsize(audio_path)
        if file_size > 50 * 1024 * 1024:
            os.remove(audio_path)
            await wait_msg.edit_text("❌ La música es muy pesada")
            return
        
        # Enviar el audio
        with open(audio_path, 'rb') as audio_file:
            await update.message.reply_audio(
                audio=audio_file,
                title=titulo[:100],
                caption=f"🎵 **Música Relajante**\n✨ _Para ti, {nick}_\n🎧 _Disfruta esta melodía_"
            )
        
        # Limpiar
        try:
            os.remove(audio_path)
        except:
            pass
        
        await wait_msg.delete()
        
    except Exception as e:
        print(f"Error enviando música: {e}")
        # Si falla, no es crítico, solo silenciosamente continúa

# --- [ NÚCLEO DE ARRANQUE: UNIÓN DE TODAS LAS PARTES ] ---
def main():
    """Función maestra que activa el bot y registra todos los comandos."""
    print(f"🚀 Cami.bot {VERSION} de AnyerJR arrancando...")
    print(f"🧠 Motor de IA: Google Custom Search API")
    print(f"⚡ Búsqueda inteligente con Google")
    print(f"💾 Sistema de memoria contextual: ACTIVADO")
    print(f"👥 Cada usuario tiene su propio historial de conversación")
    
    # Crear la aplicación con tu Token
    app = ApplicationBuilder().token(TOKEN).build()

    # 1. Registro de Comandos de Sistema y Perfil
    app.add_handler(CommandHandler(["start", "menu", "help"], mostrar_menu))
    app.add_handler(CommandHandler("reg", registrar_usuario))
    app.add_handler(CommandHandler("perfil", perfil_detallado))
    
    # 2. Registro de Comandos de Economía y Multimedia
    app.add_handler(CommandHandler(["trabajar", "chamba"], trabajar))
    app.add_handler(CommandHandler(["apostar", "bet"], apostar))
    app.add_handler(CommandHandler(["descargar", "dl"], descargar_video))
    app.add_handler(CommandHandler(["ytmp3", "mp3"], ytmp3))
    app.add_handler(CommandHandler(["ytmp4", "mp4"], ytmp4))
    app.add_handler(CommandHandler(["brat"], brat))
    app.add_handler(CommandHandler(["clima", "weather"], clima))
    app.add_handler(CommandHandler(["chiste", "joke"], chiste))
    app.add_handler(CommandHandler(["buscar", "search"], buscar))
    app.add_handler(CommandHandler(["pinterest", "pin"], pinterest))
    app.add_handler(CommandHandler(["resetear", "reset"], resetear_chat))
    
    # 3. Registro de Comandos OSINT
    app.add_handler(CommandHandler(["github", "gh"], osint_github))
    app.add_handler(CommandHandler(["tiktokuser", "tt"], osint_tiktok))
    app.add_handler(CommandHandler(["idff", "ff"], idff))
    
    # 4. Registro de Comandos V7.0 - 20 NUEVOS COMANDOS
    app.add_handler(CommandHandler(["traducir", "translate"], traducir))
    app.add_handler(CommandHandler("calc", calc))
    app.add_handler(CommandHandler("qr", qr))
    app.add_handler(CommandHandler("qrs", qrs))
    app.add_handler(CommandHandler("acortar", acortar))
    app.add_handler(CommandHandler("randomuser", randomuser))
    app.add_handler(CommandHandler("dado", dado))
    app.add_handler(CommandHandler("moneda", moneda))
    app.add_handler(CommandHandler("meme", meme))
    app.add_handler(CommandHandler(["cripto", "crypto"], cripto))
    app.add_handler(CommandHandler("ip", ip))
    app.add_handler(CommandHandler("wiki", wiki))
    app.add_handler(CommandHandler("motivar", motivar))
    app.add_handler(CommandHandler("consejo", consejo))
    app.add_handler(CommandHandler("love", love))
    app.add_handler(CommandHandler("adivinar", adivinar))
    app.add_handler(CommandHandler("spotify", spotify))
    app.add_handler(CommandHandler("netflix", netflix))
    app.add_handler(CommandHandler("dolar", dolar))
    app.add_handler(CommandHandler("convertir", convertir))
    app.add_handler(CommandHandler("pomodoro", pomodoro))
    
    # 5. NUEVOS COMANDOS V10 - 200+ COMANDOS
    # Herramientas criptográficas
    app.add_handler(CommandHandler("hash_md5", hash_md5))
    app.add_handler(CommandHandler("hash_sha256", hash_sha256))
    app.add_handler(CommandHandler(["b64encode", "base64"], base64_encode))
    app.add_handler(CommandHandler(["b64decode", "base64d"], base64_decode))
    
    # Conversiones y herramientas
    app.add_handler(CommandHandler(["temp", "temperatura"], temperatura))
    app.add_handler(CommandHandler(["m_km", "metros_km"], metro_km))
    app.add_handler(CommandHandler(["numrand", "numero_aleatorio"], numero_aleatorio_cmd))
    
    # Juegos avanzados
    app.add_handler(CommandHandler(["ppt", "piedra_papel_tijera"], piedra_papel_tijera))
    app.add_handler(CommandHandler("trivia", trivia))
    app.add_handler(CommandHandler("adivinanza", adivinanza))
    app.add_handler(CommandHandler("tarot", tarot))
    app.add_handler(CommandHandler("horoscopo", horoscopo))
    
    # Entretenimiento
    app.add_handler(CommandHandler("pelicula", pelicula))
    app.add_handler(CommandHandler("serie", serie))
    
    # Finanzas y crypto
    app.add_handler(CommandHandler("bitcoin", bitcoin_cmd))
    app.add_handler(CommandHandler("ethereum", ethereum_cmd))
    
    # 6. Registro de Comandos Administrativos
    app.add_handler(CommandHandler("expropiar", admin_expropiar))
    app.add_handler(CommandHandler("ver_logs", admin_ver_logs))
    app.add_handler(CommandHandler("admin", admin_panel))
    app.add_handler(CommandHandler("blockuser", admin_blockuser))
    app.add_handler(CommandHandler("unblockuser", admin_unblockuser))
    app.add_handler(CommandHandler("inforuser", admin_inforuser))
    app.add_handler(CommandHandler("users", admin_users))
    app.add_handler(CommandHandler("resetchats", admin_resetchats))
    app.add_handler(CommandHandler("extmsj", admin_extmsj))
    
    # 6. Comandos de Información
    app.add_handler(CommandHandler("info", info_bot))
    
    # 7. ACTIVADOR DE COMANDOS DINÁMICOS (ROL Y MEDIDORES)
    # Importante: Registramos las listas por separado para evitar errores de prioridad
    app.add_handler(CommandHandler(list(ACCIONES_ROL.keys()), motor_rol))
    app.add_handler(CommandHandler(MEDIDORES_LISTA, motor_medidores))

    # 8. Motor de IA con Google Search (Escucha mensajes que no son comandos)
    app.add_handler(MessageHandler(filters.TEXT & (~filters.COMMAND), cerebro_ia))

    # Aviso de bot prendido
    print(f"✅ [ESTADO]: Cami.bot en línea. Creador: {ADMIN_ID}")
    print(f"🧠 [IA]: Google Custom Search API + APIs Públicas")
    print(f"💬 [MEMORIA]: Sistema contextual activo")
    print(f"📦 [COMANDOS]: 60+ comandos disponibles")
    print(f"⚡ [VERSIÓN]: V8.0 - ULTRA MEJORADA (Admin Panel + Listas Diarias)")
    
    # Iniciar el bot (Polling)
    app.run_polling()

# Disparador del programa
if __name__ == '__main__':
    main()

# --- FINAL DE PARTE 9 ---
