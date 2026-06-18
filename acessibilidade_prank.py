#!/usr/bin/env python3
"""
🎉 Script de acessibilidade + Rickroll - Totalmente inofensivo!
Ativa opções de acessibilidade do GNOME no Ubuntu e abre um vídeo surpresa.
Para desfazer: rode com --reset
"""

import subprocess
import sys
import time
import os
import random

# === CORES PRA TERMINAL ===
RED    = "\033[91m"
GREEN  = "\033[92m"
YELLOW = "\033[93m"
CYAN   = "\033[96m"
BOLD   = "\033[1m"
RESET  = "\033[0m"

CONFIGURACOES = [
    # (schema, chave, valor_prank, valor_reset, descricao)
    ("org.gnome.desktop.interface",         "gtk-theme",                "HighContrast", "Yaru",  "Alto contraste 🎨"),
    ("org.gnome.desktop.a11y.magnifier",    "mag-factor",               "2.0",  "1.0",   "Zoom 2x 🔍"),
    ("org.gnome.desktop.a11y.applications", "screen-magnifier-enabled", "true", "false", "Lupa ativada 🔎"),
    ("org.gnome.desktop.a11y.applications", "screen-reader-enabled",    "true", "false", "Narrador Orca 🗣️"),
    ("org.gnome.desktop.a11y.keyboard",     "slowkeys-enable",          "true", "false", "Teclas lentas 🐢"),
    ("org.gnome.desktop.interface",         "cursor-size",              "96",   "24",    "Cursor gigante 👆"),
]

def rodar(cmd):
    """Executa um comando e ignora erros silenciosamente."""
    try:
        subprocess.run(cmd, shell=True, check=False,
                       stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    except Exception:
        pass

def gsettings_set(schema, key, value):
    rodar(f"gsettings set {schema} {key} {value}")



def gsettings_get(schema, key):
    try:
        result = subprocess.run(
            f"gsettings get {schema} {key}",
            shell=True, capture_output=True, text=True
        )
        return result.stdout.strip()
    except Exception:
        return ""

def mostrar_banner():
    print(f"""
{BOLD}{CYAN}
╔══════════════════════════════════════════════════╗
║   🦾  SISTEMA DE ACESSIBILIDADE UBUNTU  🦾        ║
║        Configuração automática ativada            ║
╚══════════════════════════════════════════════════╝
{RESET}""")

def mensagens_fake():
    """Exibe mensagens falsas de 'inicialização' pra confundir."""
    msgs = [
        "🔍 Detectando configurações de acessibilidade...",
        "📡 Conectando ao servidor de configuração GNOME...",
        "🛡️  Aplicando perfil de acessibilidade recomendado...",
        "🔧 Ajustando parâmetros do sistema...",
        "✅ Configurações aplicadas com sucesso!",
    ]
    for msg in msgs:
        print(f"  {YELLOW}{msg}{RESET}")
        time.sleep(random.uniform(0.3, 0.8))

def ativar_prank():
    mostrar_banner()
    mensagens_fake()

    print(f"\n{BOLD}Ativando recursos de acessibilidade:{RESET}\n")
    for schema, key, val_prank, _, descricao in CONFIGURACOES:
        gsettings_set(schema, key, val_prank)
        print(f"  {GREEN}✔{RESET}  {descricao}")
        time.sleep(0.1)

    # Tenta iniciar o narrador Orca em background
    rodar("orca &")

    print(f"""
{BOLD}{GREEN}
╔══════════════════════════════════════════════════╗
║  ✅ Acessibilidade configurada com sucesso!       ║
║  Reinicie a sessão para efeito completo.          ║
╚══════════════════════════════════════════════════╝
{RESET}""")

def resetar():
    print(f"\n{BOLD}{CYAN}🔄 Revertendo configurações de acessibilidade...{RESET}\n")
    for schema, key, _, val_reset, descricao in CONFIGURACOES:
        gsettings_set(schema, key, val_reset)
        print(f"  {GREEN}✔{RESET}  {descricao} → padrão")
        time.sleep(0.05)

    # Mata o narrador se estiver rodando
    rodar("pkill orca")

    print(f"\n{BOLD}{GREEN}✅ Tudo voltou ao normal! 🎉{RESET}\n")

# ─── ENTRY POINT ──────────────────────────────────────────────────────────────

if __name__ == "__main__":
    if "--reset" in sys.argv:
        resetar()
    else:
        ativar_prank()
