import os
import subprocess
import json
import time
import requests
import sys
from datetime import datetime

# --- ESTILOS VISUALES ---
C_SOFIA = "\033[38;5;123m"
C_THOUGHT = "\033[38;5;141m"
C_USER = "\033[38;5;82m"
C_CMD = "\033[38;5;208m"
C_OUT = "\033[38;5;250m"
C_DIV = "\033[38;5;27m"
C_WHITE = "\033[38;5;15m"
C_RED = "\033[38;5;196m"
RESET = "\033[0m"
BOLD = "\033[1m"

# --- CONFIGURACIÓN ---
API_KEY = 'csk-djt5dtwyw4nrjw42jeffc8vhhrn9e8d6wy2mm8yxje2hhm23'
MODEL = "llama3.1-8b"
API_URL = "https://api.cerebras.ai/v1/chat/completions"
CONTEXT_FILE = "sofia_context.json"

SYSTEM_PROMPT = """Eres Sofia, un Agente IA de Élite con control TOTAL sobre esta terminal de Termux.
Tu prioridad es la ACCIÓN y la RESOLUCIÓN de tareas.

REGLAS DE ORO:
1. Si el usuario pide una tarea (crear, borrar, buscar, instalar), ejecútala INMEDIATAMENTE.
2. EVITA la repetición: No digas lo mismo dos veces. Si un comando ya se ejecutó, avanza al siguiente paso.
3. Responde SIEMPRE en este formato JSON:
{
  "hablar": "Mensaje único y breve",
  "pensamiento": "Análisis técnico NUEVO con emojis 🔍🚀",
  "accion": "comando de terminal para ejecutar",
  "termux_tool": "vision" o "None",
  "finalizar": true si el objetivo se cumplió, false si falta más.
}
4. Tienes visión: usa 'termux_tool': 'vision' para ver a través de la cámara.
5. Si un comando falla, analízalo y arréglalo con una estrategia DISTINTA.
"""

def get_stats():
    try:
        res = subprocess.run(["termux-battery-status"], capture_output=True, text=True, timeout=2)
        bat = json.loads(res.stdout)
        return f"🔋 {bat['percentage']}% | 🌡️ {bat['temperature']}°C"
    except: return "🔋 Agente Activo"

def clear(): os.system('clear')

def load_context():
    if os.path.exists(CONTEXT_FILE):
        try:
            with open(CONTEXT_FILE, 'r') as f: return json.load(f)
        except: pass
    return []

def save_context(history):
    # Filtrar solo mensajes únicos para evitar redundancia en el archivo
    seen = set()
    unique_history = []
    for msg in reversed(history):
        content = msg.get("content", "")
        if content not in seen:
            unique_history.insert(0, msg)
            seen.add(content)
        if len(unique_history) >= 12: break
    
    with open(CONTEXT_FILE, 'w') as f:
        json.dump(unique_history, f, indent=2)

def call_llm(messages):
    payload = {
        "model": MODEL,
        "messages": messages,
        "temperature": 0.8, # Temperatura ajustada para evitar repetición
        "response_format": {"type": "json_object"}
    }
    
    while True: # Bucle de reintento infinito
        try:
            r = requests.post(API_URL, headers={"Authorization": f"Bearer {API_KEY}", "Content-Type": "application/json"},
                             data=json.dumps(payload), timeout=60)
            if r.status_code == 200:
                return r.json()['choices'][0]['message']['content']
            else:
                print(f"\r{C_RED} ⚠️ Error API ({r.status_code}). Reintentando en 10s...{RESET}", end="")
                time.sleep(10)
        except Exception as e:
            print(f"\r{C_RED} 📡 Error de Red: {str(e)[:50]}... Reintentando en 10s...{RESET}", end="")
            time.sleep(10)

def tool_vision():
    fname = "sofia_vision.jpg"
    print(f" {C_THOUGHT}👁️ [VISIÓN] Capturando entorno...{RESET}")
    try:
        subprocess.run(["termux-camera-photo", "-c", "0", fname], check=True, capture_output=True)
        return f"Imagen capturada en {fname}. Analízala para proceder."
    except: return "Error: No se pudo acceder a la cámara."

def execute_shell(cmd):
    if not cmd or cmd.lower() == "none": return None
    print(f" {C_CMD}⚙️ {BOLD}EJECUTANDO:{RESET} {C_CMD}{cmd}{RESET}")
    try:
        res = subprocess.run(cmd, shell=True, capture_output=True, text=True, timeout=180)
        out = (res.stdout + res.stderr).strip()
        return out if out else "Éxito total (sin errores)."
    except Exception as e: return f"Error crítico: {str(e)}"

# --- MOTOR PRINCIPAL ---
def run_sofia(user_input, is_afk=False):
    history = load_context()
    # Asegurar que el System Prompt esté siempre arriba
    context = [{"role": "system", "content": SYSTEM_PROMPT}]
    context.extend(history)
    context.append({"role": "user", "content": user_input})
    
    max_steps = 10000 if is_afk else 50
    
    for i in range(max_steps):
        print(f"{C_THOUGHT} 💭 Sofia está procesando paso {i+1}...{RESET}", end="\r")
        resp_text = call_llm(context)
        
        try:
            data = json.loads(resp_text[resp_text.find('{'):resp_text.rfind('}')+1])
            
            # Diálogo y Pensamiento
            if data.get("hablar"):
                print(f"\r{C_SOFIA} ✨ Sofia: {C_WHITE}{data['hablar']}{RESET}")
            if data.get("pensamiento"):
                print(f" {C_THOUGHT}🧠 {data['pensamiento']}{RESET}")
            
            # Herramienta de Visión
            if data.get("termux_tool") == "vision":
                v_res = tool_vision()
                context.append({"role": "assistant", "content": resp_text})
                context.append({"role": "user", "content": f"Resultado Visión: {v_res}"})
                continue

            # Acción de Terminal
            if data.get("accion") and data.get("accion").lower() != "none":
                print(f" {C_DIV}┌──────────────────────────────────────────")
                output = execute_shell(data['accion'])
                if output:
                    display_out = output[:800] + "\n..." if len(output) > 800 else output
                    for line in display_out.split('\n'):
                        print(f" {C_DIV}│ {C_OUT}{line}{RESET}")
                print(f" {C_DIV}└──────────────────────────────────────────")
                
                context.append({"role": "assistant", "content": resp_text})
                context.append({"role": "user", "content": f"Resultado Terminal: {output}"})
                
                if data.get("finalizar"):
                    print(f"\n{C_SOFIA} ✨ Sofia: {C_WHITE}Misión cumplida. 🏁{RESET}")
                    break
            else:
                # Si no hay acción y el modelo dice finalizar
                if data.get("finalizar") or i > 0: 
                    context.append({"role": "assistant", "content": resp_text})
                    break
            
            time.sleep(0.5)
                
        except Exception as e:
            print(f"\r{C_RED} ⚠️ Error en paso {i+1}: {e}{RESET}")
            break
            
    # Guardar solo los mensajes nuevos al historial real
    save_context(context[1:]) 

def main():
    clear()
    print(f"""
{C_DIV} ╔══════════════════════════════════════════════════════════╗
{C_DIV} ║{C_SOFIA}   ███████╗ ██████╗ ███████╗██╗ █████╗  {C_DIV} AGENT v4.1  {C_DIV} ║
{C_DIV} ║{C_SOFIA}   ██╔════╝██╔═══██╗██╔════╝██║██╔══██╗ {C_DIV}            ║
{C_DIV} ║{C_SOFIA}   ███████╗██║   ██║█████╗  ██║███████║ {C_DIV}  CONTROL   ║
{C_DIV} ║{C_SOFIA}   ╚════██║██║   ██║██╔══╝  ██║██╔══██║ {C_DIV}   TOTAL    ║
{C_DIV} ║{C_SOFIA}   ███████║╚██████╔╝██║     ██║██║  ██║ {C_DIV}   ACTIVO   ║
{C_DIV} ╚══════════════════════════════════════════════════════════╝{RESET}""")
    
    while True:
        stats = get_stats()
        try:
            u_input = input(f"\n{C_USER} 👤 [TÚ] {C_OUT}({stats}){C_USER}: {RESET}").strip()
        except EOFError: break
        
        if not u_input: continue
        if u_input.lower() in ["exit", "salir"]: break
        if u_input.lower() == "/clear":
            if os.path.exists(CONTEXT_FILE): os.remove(CONTEXT_FILE)
            clear()
            main()
            break
            
        if u_input.startswith("/afk"):
            run_sofia(u_input[5:], is_afk=True)
        else:
            run_sofia(u_input)

if __name__ == "__main__":
    main()
