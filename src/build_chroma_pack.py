#!/usr/bin/env python3
"""
OUTLINECHROMA HORIZON — OPEN-SOURCE ANDROID ICON PACK BUILDER
Estética: Contorno Linear (#6E7075) + Preenchimento e Acentos Coral/Vermelho (#E05555)
Target: Android Launchers (Niagara, Nova, Lawnchair, Smart Launcher, Hyperion)
"""

import os
import sys
import subprocess
import shutil
import glob
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
SRC_DIR = BASE_DIR / "src"
WORK_DIR = BASE_DIR / "build"
TOOLS_DIR = Path(os.environ.get("ANDROID_BUILD_TOOLS", "/usr/share/android-sdk/build-tools/34.0.0"))
AAPT2_BIN = Path(os.environ.get("AAPT2_BIN", str(TOOLS_DIR / "aapt2")))
ZIPALIGN_BIN = Path(os.environ.get("ZIPALIGN_BIN", str(TOOLS_DIR / "zipalign")))
APKSIGNER_BIN = Path(os.environ.get("APKSIGNER_BIN", str(TOOLS_DIR / "apksigner")))
ANDROID_JAR = Path(os.environ.get("ANDROID_JAR", "/usr/share/android-sdk/platforms/android-34/android.jar"))
APK_FINAL = BASE_DIR / "releases" / "OutlineChroma_Horizon.apk"
APK_ROOT_MIRROR = APK_FINAL

STROKE = "#6E7075"
ACCENT = "#E05555"

# ==============================================================================
# BIBLIOTECA VETORIAL SVG (OUTLINE CHROMA)
# Dimensões 192x192, stroke-width 8-10, stroke-linecap round, stroke-linejoin round
# ==============================================================================

SVGS = {
    # Máscara universal
    "iconback": f'''<svg xmlns="http://www.w3.org/2000/svg" width="192" height="192" viewBox="0 0 192 192">
  <rect x="28" y="28" width="136" height="136" rx="36" fill="none" stroke="{STROKE}" stroke-width="10"/>
  <rect x="36" y="36" width="30" height="120" rx="15" fill="{ACCENT}" opacity="0.85"/>
</svg>''',

    "iconmask": f'''<svg xmlns="http://www.w3.org/2000/svg" width="192" height="192" viewBox="0 0 192 192">
  <rect x="32" y="32" width="128" height="128" rx="32" fill="#FFFFFF"/>
</svg>''',

    "iconupon": f'''<svg xmlns="http://www.w3.org/2000/svg" width="192" height="192" viewBox="0 0 192 192">
  <rect x="28" y="28" width="136" height="136" rx="36" fill="none" stroke="{STROKE}" stroke-width="8"/>
</svg>''',

    # Mensageiros & Comunicação
    "ic_whatsapp": f'''<svg xmlns="http://www.w3.org/2000/svg" width="192" height="192" viewBox="0 0 192 192">
  <path d="M74 66 C66 66 62 74 66 86 C72 104 88 120 106 126 C118 130 126 126 126 118 L116 108 L104 112 C94 108 84 98 80 88 L84 76 Z" fill="{ACCENT}" stroke="{STROKE}" stroke-width="6" stroke-linejoin="round"/>
  <path d="M96 32 C60.6 32 32 60.6 32 96 C32 108.6 35.7 120.3 42 130.2 L34 158 L62.8 150.3 C72.4 155.2 83.8 158 96 158 C131.4 158 160 129.4 160 96 C160 60.6 131.4 32 96 32 Z" fill="none" stroke="{STROKE}" stroke-width="10" stroke-linejoin="round"/>
</svg>''',

    "ic_telegram": f'''<svg xmlns="http://www.w3.org/2000/svg" width="192" height="192" viewBox="0 0 192 192">
  <circle cx="54" cy="142" r="14" fill="{ACCENT}"/>
  <path d="M34 92 L154 38 L122 154 L86 118 L126 68 L68 106 Z" fill="none" stroke="{STROKE}" stroke-width="10" stroke-linejoin="round"/>
</svg>''',

    "ic_discord": f'''<svg xmlns="http://www.w3.org/2000/svg" width="192" height="192" viewBox="0 0 192 192">
  <path d="M52 50 C70 42 122 42 140 50 C146 72 152 114 140 144 C124 152 108 148 100 142 L94 132 C114 126 120 116 120 116 C112 122 80 122 72 116 C72 116 78 126 98 132 L92 142 C84 148 68 152 52 144 C40 114 46 72 52 50 Z" fill="none" stroke="{STROKE}" stroke-width="9" stroke-linejoin="round"/>
  <circle cx="72" cy="94" r="10" fill="{ACCENT}"/>
  <circle cx="120" cy="94" r="10" fill="{ACCENT}"/>
</svg>''',

    "ic_messages": f'''<svg xmlns="http://www.w3.org/2000/svg" width="192" height="192" viewBox="0 0 192 192">
  <rect x="36" y="40" width="120" height="112" rx="24" fill="none" stroke="{STROKE}" stroke-width="10"/>
  <path d="M100 40 H132 C145 40 156 51 156 64 V128 C156 141 145 152 132 152 H100 Z" fill="{ACCENT}" opacity="0.85"/>
  <line x1="58" y1="76" x2="114" y2="76" stroke="{STROKE}" stroke-width="10" stroke-linecap="round"/>
  <line x1="58" y1="100" x2="114" y2="100" stroke="{STROKE}" stroke-width="10" stroke-linecap="round"/>
  <line x1="58" y1="124" x2="90" y2="124" stroke="{STROKE}" stroke-width="10" stroke-linecap="round"/>
</svg>''',

    "ic_phone": f'''<svg xmlns="http://www.w3.org/2000/svg" width="192" height="192" viewBox="0 0 192 192">
  <circle cx="60" cy="62" r="18" fill="{ACCENT}"/>
  <path d="M44 48 C34 58 36 82 58 110 C80 138 112 156 132 154 C144 152 154 140 150 130 L128 114 C122 110 114 114 108 120 C96 114 78 96 72 84 C78 78 82 70 78 64 L62 42 C56 38 48 44 44 48 Z" fill="none" stroke="{STROKE}" stroke-width="10" stroke-linejoin="round"/>
</svg>''',

    "ic_contacts": f'''<svg xmlns="http://www.w3.org/2000/svg" width="192" height="192" viewBox="0 0 192 192">
  <circle cx="96" cy="66" r="26" fill="none" stroke="{STROKE}" stroke-width="10"/>
  <circle cx="120" cy="66" r="12" fill="{ACCENT}"/>
  <path d="M44 152 C44 122 68 106 96 106 C124 106 148 122 148 152 Z" fill="{ACCENT}" stroke="{STROKE}" stroke-width="10" stroke-linejoin="round"/>
</svg>''',

    "ic_mail": f'''<svg xmlns="http://www.w3.org/2000/svg" width="192" height="192" viewBox="0 0 192 192">
  <rect x="34" y="52" width="124" height="88" rx="16" fill="none" stroke="{STROKE}" stroke-width="10"/>
  <path d="M36 56 L96 106 L156 56" fill="none" stroke="{STROKE}" stroke-width="10" stroke-linejoin="round"/>
  <polygon points="96,106 156,56 156,90 96,140" fill="{ACCENT}"/>
</svg>''',

    # Redes Sociais & Mídia
    "ic_instagram": f'''<svg xmlns="http://www.w3.org/2000/svg" width="192" height="192" viewBox="0 0 192 192">
  <rect x="36" y="36" width="120" height="120" rx="34" fill="none" stroke="{STROKE}" stroke-width="10"/>
  <circle cx="96" cy="96" r="32" fill="none" stroke="{STROKE}" stroke-width="10"/>
  <circle cx="132" cy="60" r="10" fill="{ACCENT}"/>
</svg>''',

    "ic_facebook": f'''<svg xmlns="http://www.w3.org/2000/svg" width="192" height="192" viewBox="0 0 192 192">
  <rect x="36" y="36" width="120" height="120" rx="24" fill="none" stroke="{STROKE}" stroke-width="10"/>
  <path d="M36 56 C36 44 44 36 56 36 H78 V156 H56 C44 156 36 148 36 136 Z" fill="{ACCENT}"/>
  <path d="M126 156 V102 H144 M112 118 H142" fill="none" stroke="{STROKE}" stroke-width="10" stroke-linecap="round"/>
  <path d="M126 102 C126 84 134 76 146 76" fill="none" stroke="{STROKE}" stroke-width="10" stroke-linecap="round"/>
</svg>''',

    "ic_messenger": f'''<svg xmlns="http://www.w3.org/2000/svg" width="192" height="192" viewBox="0 0 192 192">
  <path d="M96 34 C58 34 32 62 32 96 C32 112 38 126 48 138 L42 162 L68 152 C76 156 86 158 96 158 C134 158 160 130 160 96 C160 62 134 34 96 34 Z" fill="none" stroke="{STROKE}" stroke-width="10" stroke-linejoin="round"/>
  <polygon points="106,72 68,114 92,114 86,128 124,86 100,86" fill="{ACCENT}" stroke="{STROKE}" stroke-width="4" stroke-linejoin="round"/>
</svg>''',

    "ic_twitter": f'''<svg xmlns="http://www.w3.org/2000/svg" width="192" height="192" viewBox="0 0 192 192">
  <line x1="44" y1="44" x2="148" y2="148" stroke="{STROKE}" stroke-width="14" stroke-linecap="round"/>
  <line x1="148" y1="44" x2="44" y2="148" stroke="{STROKE}" stroke-width="14" stroke-linecap="round"/>
  <polygon points="96,96 148,44 130,44 78,96" fill="{ACCENT}"/>
</svg>''',

    "ic_reddit": f'''<svg xmlns="http://www.w3.org/2000/svg" width="192" height="192" viewBox="0 0 192 192">
  <ellipse cx="96" cy="116" rx="54" ry="40" fill="none" stroke="{STROKE}" stroke-width="10"/>
  <circle cx="76" cy="116" r="10" fill="{ACCENT}"/>
  <circle cx="116" cy="116" r="10" fill="{ACCENT}"/>
  <line x1="96" y1="76" x2="114" y2="44" stroke="{STROKE}" stroke-width="8" stroke-linecap="round"/>
  <circle cx="124" cy="40" r="12" fill="{ACCENT}"/>
</svg>''',

    "ic_tiktok": f'''<svg xmlns="http://www.w3.org/2000/svg" width="192" height="192" viewBox="0 0 192 192">
  <ellipse cx="78" cy="132" rx="26" ry="20" fill="{ACCENT}" stroke="{STROKE}" stroke-width="8"/>
  <path d="M104 132 V52 C116 68 132 76 148 76" fill="none" stroke="{STROKE}" stroke-width="10" stroke-linecap="round"/>
  <path d="M112 132 V60 C124 76 138 82 152 82" fill="none" stroke="{ACCENT}" stroke-width="6" opacity="0.6" stroke-linecap="round"/>
</svg>''',

    "ic_snapchat": f'''<svg xmlns="http://www.w3.org/2000/svg" width="192" height="192" viewBox="0 0 192 192">
  <path d="M96 40 C70 40 56 60 56 86 C56 102 62 108 52 118 C46 124 38 126 38 132 C38 140 56 140 68 140 C76 148 88 152 96 152 C104 152 116 148 124 140 C136 140 154 140 154 132 C154 126 146 124 140 118 C130 108 136 102 136 86 C136 60 122 40 96 40 Z" fill="none" stroke="{STROKE}" stroke-width="10" stroke-linejoin="round"/>
  <circle cx="96" cy="94" r="14" fill="{ACCENT}"/>
</svg>''',

    "ic_pinterest": f'''<svg xmlns="http://www.w3.org/2000/svg" width="192" height="192" viewBox="0 0 192 192">
  <circle cx="96" cy="96" r="62" fill="none" stroke="{STROKE}" stroke-width="10"/>
  <path d="M90 64 C104 64 116 74 116 88 C116 104 102 116 88 116 C82 116 76 112 74 108 L64 144" fill="none" stroke="{STROKE}" stroke-width="10" stroke-linecap="round"/>
  <circle cx="98" cy="88" r="12" fill="{ACCENT}"/>
</svg>''',

    "ic_linkedin": f'''<svg xmlns="http://www.w3.org/2000/svg" width="192" height="192" viewBox="0 0 192 192">
  <rect x="36" y="36" width="120" height="120" rx="24" fill="none" stroke="{STROKE}" stroke-width="10"/>
  <line x1="68" y1="88" x2="68" y2="136" stroke="{STROKE}" stroke-width="10" stroke-linecap="round"/>
  <circle cx="68" cy="66" r="8" fill="{ACCENT}"/>
  <path d="M100 136 V104 C100 94 108 86 118 86 C128 86 132 94 132 104 V136" fill="none" stroke="{STROKE}" stroke-width="10" stroke-linecap="round"/>
  <rect x="100" y="86" width="32" height="50" rx="8" fill="{ACCENT}" opacity="0.4"/>
</svg>''',

    "ic_tumblr": f'''<svg xmlns="http://www.w3.org/2000/svg" width="192" height="192" viewBox="0 0 192 192">
  <rect x="36" y="36" width="120" height="120" rx="24" fill="none" stroke="{STROKE}" stroke-width="10"/>
  <path d="M96 52 V80 H80 V98 H96 V132 C96 142 104 148 116 148 H130 V126 H120 C114 126 114 122 114 118 V98 H130 V80 H114 V52 Z" fill="{ACCENT}" stroke="{STROKE}" stroke-width="6" stroke-linejoin="round"/>
</svg>''',

    # Streaming, Música & Vídeo
    "ic_youtube": f'''<svg xmlns="http://www.w3.org/2000/svg" width="192" height="192" viewBox="0 0 192 192">
  <rect x="34" y="52" width="124" height="88" rx="26" fill="none" stroke="{STROKE}" stroke-width="10"/>
  <polygon points="84,74 124,96 84,118" fill="{ACCENT}" stroke="{STROKE}" stroke-width="4" stroke-linejoin="round"/>
</svg>''',

    "ic_ytmusic": f'''<svg xmlns="http://www.w3.org/2000/svg" width="192" height="192" viewBox="0 0 192 192">
  <circle cx="96" cy="96" r="62" fill="none" stroke="{STROKE}" stroke-width="10"/>
  <circle cx="96" cy="96" r="38" fill="none" stroke="{STROKE}" stroke-width="8"/>
  <polygon points="86,80 116,96 86,112" fill="{ACCENT}"/>
</svg>''',

    "ic_spotify": f'''<svg xmlns="http://www.w3.org/2000/svg" width="192" height="192" viewBox="0 0 192 192">
  <circle cx="96" cy="96" r="62" fill="none" stroke="{STROKE}" stroke-width="10"/>
  <path d="M62 80 C84 72 116 74 136 86" fill="none" stroke="{STROKE}" stroke-width="10" stroke-linecap="round"/>
  <path d="M68 102 C86 96 112 98 128 108" fill="none" stroke="{STROKE}" stroke-width="9" stroke-linecap="round"/>
  <path d="M74 124 C88 120 108 122 120 128" fill="none" stroke="{STROKE}" stroke-width="8" stroke-linecap="round"/>
  <circle cx="132" cy="74" r="8" fill="{ACCENT}"/>
</svg>''',

    "ic_netflix": f'''<svg xmlns="http://www.w3.org/2000/svg" width="192" height="192" viewBox="0 0 192 192">
  <path d="M64 42 V150" stroke="{STROKE}" stroke-width="16" stroke-linecap="round"/>
  <path d="M128 42 V150" stroke="{STROKE}" stroke-width="16" stroke-linecap="round"/>
  <polygon points="64,42 128,150 114,150 50,42" fill="{ACCENT}"/>
</svg>''',

    "ic_crunchyroll": f'''<svg xmlns="http://www.w3.org/2000/svg" width="192" height="192" viewBox="0 0 192 192">
  <path d="M96 34 C62 34 34 62 34 96 C34 130 62 158 96 158 C116 158 134 148 146 132 C134 140 118 144 102 144 C68 144 42 118 42 84 C42 62 54 44 72 36 C80 34 88 34 96 34 Z" fill="none" stroke="{STROKE}" stroke-width="10"/>
  <circle cx="120" cy="96" r="28" fill="{ACCENT}" stroke="{STROKE}" stroke-width="8"/>
  <circle cx="128" cy="96" r="10" fill="#FFFFFF"/>
</svg>''',

    "ic_bilibili": f'''<svg xmlns="http://www.w3.org/2000/svg" width="192" height="192" viewBox="0 0 192 192">
  <rect x="36" y="60" width="120" height="96" rx="22" fill="none" stroke="{STROKE}" stroke-width="10"/>
  <line x1="68" y1="36" x2="84" y2="60" stroke="{STROKE}" stroke-width="8" stroke-linecap="round"/>
  <line x1="124" y1="36" x2="108" y2="60" stroke="{STROKE}" stroke-width="8" stroke-linecap="round"/>
  <circle cx="74" cy="108" r="10" fill="{ACCENT}"/>
  <circle cx="118" cy="108" r="10" fill="{ACCENT}"/>
</svg>''',

    "ic_music": f'''<svg xmlns="http://www.w3.org/2000/svg" width="192" height="192" viewBox="0 0 192 192">
  <ellipse cx="64" cy="138" rx="20" ry="14" fill="{ACCENT}" stroke="{STROKE}" stroke-width="8"/>
  <ellipse cx="134" cy="118" rx="20" ry="14" fill="{ACCENT}" stroke="{STROKE}" stroke-width="8"/>
  <path d="M84 138 V54 L154 38 V118" fill="none" stroke="{STROKE}" stroke-width="10" stroke-linecap="round"/>
  <line x1="84" y1="74" x2="154" y2="58" stroke="{STROKE}" stroke-width="10"/>
</svg>''',

    "ic_tv": f'''<svg xmlns="http://www.w3.org/2000/svg" width="192" height="192" viewBox="0 0 192 192">
  <rect x="34" y="48" width="124" height="92" rx="16" fill="none" stroke="{STROKE}" stroke-width="10"/>
  <line x1="74" y1="156" x2="118" y2="156" stroke="{STROKE}" stroke-width="10" stroke-linecap="round"/>
  <line x1="96" y1="140" x2="96" y2="156" stroke="{STROKE}" stroke-width="10"/>
  <polygon points="86,76 116,94 86,112" fill="{ACCENT}"/>
</svg>''',

    "ic_audio": f'''<svg xmlns="http://www.w3.org/2000/svg" width="192" height="192" viewBox="0 0 192 192">
  <path d="M42 108 C42 66 66 42 96 42 C126 42 150 66 150 108" fill="none" stroke="{STROKE}" stroke-width="10" stroke-linecap="round"/>
  <rect x="34" y="104" width="24" height="44" rx="12" fill="{ACCENT}" stroke="{STROKE}" stroke-width="8"/>
  <rect x="134" y="104" width="24" height="44" rx="12" fill="{ACCENT}" stroke="{STROKE}" stroke-width="8"/>
</svg>''',

    "ic_radio": f'''<svg xmlns="http://www.w3.org/2000/svg" width="192" height="192" viewBox="0 0 192 192">
  <rect x="34" y="66" width="124" height="84" rx="18" fill="none" stroke="{STROKE}" stroke-width="10"/>
  <line x1="52" y1="66" x2="78" y2="36" stroke="{STROKE}" stroke-width="8" stroke-linecap="round"/>
  <circle cx="76" cy="108" r="24" fill="none" stroke="{STROKE}" stroke-width="8"/>
  <circle cx="76" cy="108" r="10" fill="{ACCENT}"/>
  <line x1="116" y1="96" x2="142" y2="96" stroke="{STROKE}" stroke-width="8" stroke-linecap="round"/>
  <line x1="116" y1="118" x2="142" y2="118" stroke="{STROKE}" stroke-width="8" stroke-linecap="round"/>
</svg>''',

    "ic_video_editor": f'''<svg xmlns="http://www.w3.org/2000/svg" width="192" height="192" viewBox="0 0 192 192">
  <rect x="36" y="44" width="120" height="104" rx="18" fill="none" stroke="{STROKE}" stroke-width="10"/>
  <polygon points="86,76 116,96 86,116" fill="{ACCENT}"/>
  <line x1="36" y1="74" x2="156" y2="74" stroke="{STROKE}" stroke-width="8"/>
  <line x1="36" y1="118" x2="156" y2="118" stroke="{STROKE}" stroke-width="8"/>
</svg>''',

    # Jogos & Plataformas de Jogos
    "ic_steam": f'''<svg xmlns="http://www.w3.org/2000/svg" width="192" height="192" viewBox="0 0 192 192">
  <circle cx="128" cy="74" r="30" fill="none" stroke="{STROKE}" stroke-width="10"/>
  <circle cx="128" cy="74" r="14" fill="{ACCENT}"/>
  <circle cx="68" cy="128" r="22" fill="none" stroke="{STROKE}" stroke-width="10"/>
  <circle cx="68" cy="128" r="8" fill="{ACCENT}"/>
  <line x1="84" y1="114" x2="106" y2="92" stroke="{STROKE}" stroke-width="10" stroke-linecap="round"/>
</svg>''',

    "ic_xbox": f'''<svg xmlns="http://www.w3.org/2000/svg" width="192" height="192" viewBox="0 0 192 192">
  <circle cx="96" cy="96" r="62" fill="none" stroke="{STROKE}" stroke-width="10"/>
  <path d="M60 62 C74 86 86 114 96 148 C106 114 118 86 132 62 C116 52 76 52 60 62 Z" fill="{ACCENT}"/>
  <path d="M50 82 C68 104 84 122 96 154" fill="none" stroke="{STROKE}" stroke-width="10" stroke-linecap="round"/>
  <path d="M142 82 C124 104 108 122 96 154" fill="none" stroke="{STROKE}" stroke-width="10" stroke-linecap="round"/>
</svg>''',

    "ic_nvidia": f'''<svg xmlns="http://www.w3.org/2000/svg" width="192" height="192" viewBox="0 0 192 192">
  <path d="M96 52 C126 52 148 74 148 96 C148 124 120 142 96 142 V126 C114 126 130 114 130 96 C130 80 114 68 96 68 Z" fill="{ACCENT}"/>
  <path d="M96 36 C138 36 164 68 164 96 C164 138 126 158 96 158 V142" fill="none" stroke="{STROKE}" stroke-width="10" stroke-linecap="round"/>
  <rect x="52" y="80" width="44" height="32" rx="8" fill="none" stroke="{STROKE}" stroke-width="8"/>
</svg>''',

    "ic_boosteroid": f'''<svg xmlns="http://www.w3.org/2000/svg" width="192" height="192" viewBox="0 0 192 192">
  <path d="M96 34 C116 54 132 86 132 118 L96 144 L60 118 C60 86 76 54 96 34 Z" fill="none" stroke="{STROKE}" stroke-width="10" stroke-linejoin="round"/>
  <polygon points="96,74 110,108 82,108" fill="{ACCENT}"/>
  <polygon points="96,144 84,166 96,158 108,166" fill="{ACCENT}"/>
</svg>''',

    "ic_gamepad": f'''<svg xmlns="http://www.w3.org/2000/svg" width="192" height="192" viewBox="0 0 192 192">
  <path d="M54 70 C36 70 30 90 32 134 C34 146 44 154 56 148 L76 132 H116 L136 148 C148 154 158 146 160 134 C162 90 156 70 138 70 Z" fill="none" stroke="{STROKE}" stroke-width="10" stroke-linejoin="round"/>
  <line x1="64" y1="96" x2="84" y2="96" stroke="{STROKE}" stroke-width="8" stroke-linecap="round"/>
  <line x1="74" y1="86" x2="74" y2="106" stroke="{STROKE}" stroke-width="8" stroke-linecap="round"/>
  <circle cx="124" cy="94" r="6" fill="{ACCENT}"/>
  <circle cx="138" cy="106" r="6" fill="{ACCENT}"/>
</svg>''',

    # Inteligência Artificial & Ferramentas Cognitivas
    "ic_chatgpt": f'''<svg xmlns="http://www.w3.org/2000/svg" width="192" height="192" viewBox="0 0 192 192">
  <circle cx="96" cy="96" r="58" fill="none" stroke="{STROKE}" stroke-width="10"/>
  <circle cx="96" cy="96" r="22" fill="{ACCENT}"/>
  <line x1="96" y1="38" x2="96" y2="64" stroke="{STROKE}" stroke-width="8" stroke-linecap="round"/>
  <line x1="96" y1="128" x2="96" y2="154" stroke="{STROKE}" stroke-width="8" stroke-linecap="round"/>
  <line x1="46" y1="67" x2="68" y2="80" stroke="{STROKE}" stroke-width="8" stroke-linecap="round"/>
  <line x1="124" y1="112" x2="146" y2="125" stroke="{STROKE}" stroke-width="8" stroke-linecap="round"/>
  <line x1="46" y1="125" x2="68" y2="112" stroke="{STROKE}" stroke-width="8" stroke-linecap="round"/>
  <line x1="124" y1="80" x2="146" y2="67" stroke="{STROKE}" stroke-width="8" stroke-linecap="round"/>
</svg>''',

    "ic_claude": f'''<svg xmlns="http://www.w3.org/2000/svg" width="192" height="192" viewBox="0 0 192 192">
  <polygon points="96,36 112,80 156,96 112,112 96,156 80,112 36,96 80,80" fill="{ACCENT}" stroke="{STROKE}" stroke-width="8" stroke-linejoin="round"/>
  <circle cx="96" cy="96" r="14" fill="#FFFFFF"/>
</svg>''',

    "ic_grok": f'''<svg xmlns="http://www.w3.org/2000/svg" width="192" height="192" viewBox="0 0 192 192">
  <line x1="48" y1="148" x2="144" y2="44" stroke="{STROKE}" stroke-width="14" stroke-linecap="round"/>
  <line x1="72" y1="44" x2="144" y2="124" stroke="{STROKE}" stroke-width="12" stroke-linecap="round"/>
  <circle cx="144" cy="44" r="16" fill="{ACCENT}"/>
</svg>''',

    "ic_deepseek": f'''<svg xmlns="http://www.w3.org/2000/svg" width="192" height="192" viewBox="0 0 192 192">
  <path d="M42 110 C54 74 96 66 128 78 C152 86 160 110 144 130 C128 148 84 148 54 134 L36 144 Z" fill="none" stroke="{STROKE}" stroke-width="10" stroke-linejoin="round"/>
  <circle cx="86" cy="98" r="10" fill="{ACCENT}"/>
  <path d="M128 78 C140 60 154 56 162 58 C158 72 150 82 144 88" fill="{ACCENT}"/>
</svg>''',

    "ic_ai": f'''<svg xmlns="http://www.w3.org/2000/svg" width="192" height="192" viewBox="0 0 192 192">
  <polygon points="96,38 110,82 154,96 110,110 96,154 82,110 38,96 82,82" fill="none" stroke="{STROKE}" stroke-width="10" stroke-linejoin="round"/>
  <circle cx="96" cy="96" r="16" fill="{ACCENT}"/>
  <polygon points="144,44 148,60 164,64 148,68 144,84 140,68 124,64 140,60" fill="{ACCENT}"/>
</svg>''',

    # Produtividade, Dev & Conhecimento
    "ic_terminal": f'''<svg xmlns="http://www.w3.org/2000/svg" width="192" height="192" viewBox="0 0 192 192">
  <rect x="32" y="40" width="128" height="112" rx="20" fill="none" stroke="{STROKE}" stroke-width="10"/>
  <path d="M56 74 L82 96 L56 118" fill="none" stroke="{ACCENT}" stroke-width="12" stroke-linecap="round" stroke-linejoin="round"/>
  <line x1="94" y1="118" x2="128" y2="118" stroke="{STROKE}" stroke-width="10" stroke-linecap="round"/>
</svg>''',

    "ic_obsidian": f'''<svg xmlns="http://www.w3.org/2000/svg" width="192" height="192" viewBox="0 0 192 192">
  <polygon points="96,34 144,66 128,142 96,162 56,128 64,62" fill="none" stroke="{STROKE}" stroke-width="10" stroke-linejoin="round"/>
  <polygon points="96,34 112,88 96,162 80,88" fill="{ACCENT}"/>
  <line x1="64" y1="62" x2="112" y2="88" stroke="{STROKE}" stroke-width="6"/>
  <line x1="144" y1="66" x2="80" y2="88" stroke="{STROKE}" stroke-width="6"/>
</svg>''',

    "ic_sync": f'''<svg xmlns="http://www.w3.org/2000/svg" width="192" height="192" viewBox="0 0 192 192">
  <path d="M148 96 C148 68 124 44 96 44 C76 44 58 56 50 72 M50 50 V74 H74" fill="none" stroke="{STROKE}" stroke-width="10" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M44 96 C44 124 68 148 96 148 C116 148 134 136 142 120 M142 142 V118 H118" fill="none" stroke="{STROKE}" stroke-width="10" stroke-linecap="round" stroke-linejoin="round"/>
  <circle cx="96" cy="96" r="14" fill="{ACCENT}"/>
</svg>''',

    "ic_vpn": f'''<svg xmlns="http://www.w3.org/2000/svg" width="192" height="192" viewBox="0 0 192 192">
  <path d="M96 36 L152 48 V98 C152 134 124 158 96 168 C68 158 40 134 40 98 V48 Z" fill="none" stroke="{STROKE}" stroke-width="10" stroke-linejoin="round"/>
  <path d="M96 36 L152 48 V98 C152 134 124 158 96 168 Z" fill="{ACCENT}" opacity="0.85"/>
  <circle cx="96" cy="96" r="12" fill="#FFFFFF"/>
</svg>''',

    "ic_kde": f'''<svg xmlns="http://www.w3.org/2000/svg" width="192" height="192" viewBox="0 0 192 192">
  <rect x="36" y="52" width="94" height="68" rx="14" fill="none" stroke="{STROKE}" stroke-width="9"/>
  <rect x="106" y="80" width="50" height="76" rx="12" fill="none" stroke="{STROKE}" stroke-width="9"/>
  <circle cx="131" cy="142" r="4" fill="{ACCENT}"/>
  <line x1="84" y1="120" x2="84" y2="144" stroke="{STROKE}" stroke-width="8"/>
  <line x1="64" y1="144" x2="104" y2="144" stroke="{STROKE}" stroke-width="8"/>
  <polygon points="68,80 84,70 84,90" fill="{ACCENT}"/>
</svg>''',

    "ic_shizuku": f'''<svg xmlns="http://www.w3.org/2000/svg" width="192" height="192" viewBox="0 0 192 192">
  <path d="M96 36 C96 36 52 88 52 120 C52 144 72 164 96 164 C120 164 140 144 140 120 C140 88 96 36 96 36 Z" fill="none" stroke="{STROKE}" stroke-width="10" stroke-linejoin="round"/>
  <circle cx="96" cy="124" r="18" fill="{ACCENT}"/>
</svg>''',

    "ic_usb": f'''<svg xmlns="http://www.w3.org/2000/svg" width="192" height="192" viewBox="0 0 192 192">
  <circle cx="96" cy="148" r="12" fill="none" stroke="{STROKE}" stroke-width="8"/>
  <line x1="96" y1="136" x2="96" y2="48" stroke="{STROKE}" stroke-width="8"/>
  <polygon points="96,36 86,48 106,48" fill="{ACCENT}"/>
  <path d="M96 112 C82 112 70 102 70 88 V76" fill="none" stroke="{STROKE}" stroke-width="8"/>
  <circle cx="70" cy="72" r="8" fill="{ACCENT}"/>
  <path d="M96 98 C110 98 122 88 122 76 V66" fill="none" stroke="{STROKE}" stroke-width="8"/>
  <rect x="114" y="58" width="16" height="16" fill="{ACCENT}"/>
</svg>''',

    "ic_aws": f'''<svg xmlns="http://www.w3.org/2000/svg" width="192" height="192" viewBox="0 0 192 192">
  <path d="M50 126 C76 144 116 144 142 126" fill="none" stroke="{ACCENT}" stroke-width="10" stroke-linecap="round"/>
  <polygon points="144,126 138,112 152,118" fill="{ACCENT}"/>
  <text x="96" y="98" font-family="sans-serif" font-size="34" font-weight="bold" fill="{STROKE}" text-anchor="middle">AWS</text>
</svg>''',

    "ic_authenticator": f'''<svg xmlns="http://www.w3.org/2000/svg" width="192" height="192" viewBox="0 0 192 192">
  <circle cx="96" cy="96" r="58" fill="none" stroke="{STROKE}" stroke-width="10"/>
  <circle cx="96" cy="96" r="28" fill="{ACCENT}"/>
  <line x1="96" y1="38" x2="96" y2="54" stroke="{STROKE}" stroke-width="8"/>
  <line x1="96" y1="138" x2="96" y2="154" stroke="{STROKE}" stroke-width="8"/>
  <line x1="38" y1="96" x2="54" y2="96" stroke="{STROKE}" stroke-width="8"/>
  <line x1="138" y1="96" x2="154" y2="96" stroke="{STROKE}" stroke-width="8"/>
</svg>''',

    "ic_remote": f'''<svg xmlns="http://www.w3.org/2000/svg" width="192" height="192" viewBox="0 0 192 192">
  <rect x="62" y="36" width="68" height="124" rx="24" fill="none" stroke="{STROKE}" stroke-width="10"/>
  <circle cx="96" cy="62" r="10" fill="{ACCENT}"/>
  <circle cx="82" cy="96" r="8" fill="{STROKE}"/>
  <circle cx="110" cy="96" r="8" fill="{STROKE}"/>
  <circle cx="96" cy="130" r="10" fill="{ACCENT}"/>
</svg>''',

    "ic_nfc": f'''<svg xmlns="http://www.w3.org/2000/svg" width="192" height="192" viewBox="0 0 192 192">
  <rect x="36" y="52" width="120" height="88" rx="16" fill="none" stroke="{STROKE}" stroke-width="10"/>
  <path d="M84 76 C94 82 94 110 84 116" fill="none" stroke="{ACCENT}" stroke-width="8" stroke-linecap="round"/>
  <path d="M100 68 C116 78 116 114 100 124" fill="none" stroke="{STROKE}" stroke-width="8" stroke-linecap="round"/>
</svg>''',

    "ic_shield": f'''<svg xmlns="http://www.w3.org/2000/svg" width="192" height="192" viewBox="0 0 192 192">
  <path d="M96 36 L150 48 V100 C150 134 124 158 96 168 C68 158 42 134 42 100 V48 Z" fill="none" stroke="{STROKE}" stroke-width="10" stroke-linejoin="round"/>
  <polyline points="72,102 88,118 124,82" fill="none" stroke="{ACCENT}" stroke-width="10" stroke-linecap="round" stroke-linejoin="round"/>
</svg>''',

    "ic_wifi": f'''<svg xmlns="http://www.w3.org/2000/svg" width="192" height="192" viewBox="0 0 192 192">
  <circle cx="96" cy="144" r="12" fill="{ACCENT}"/>
  <path d="M72 120 C84 110 108 110 120 120" fill="none" stroke="{STROKE}" stroke-width="10" stroke-linecap="round"/>
  <path d="M50 96 C74 76 118 76 142 96" fill="none" stroke="{STROKE}" stroke-width="10" stroke-linecap="round"/>
  <path d="M32 72 C68 46 124 46 160 72" fill="none" stroke="{STROKE}" stroke-width="10" stroke-linecap="round"/>
</svg>''',

    "ic_launcher_theme": f'''<svg xmlns="http://www.w3.org/2000/svg" width="192" height="192" viewBox="0 0 192 192">
  <circle cx="96" cy="96" r="60" fill="none" stroke="{STROKE}" stroke-width="10"/>
  <circle cx="76" cy="76" r="10" fill="{ACCENT}"/>
  <circle cx="116" cy="76" r="10" fill="{STROKE}"/>
  <circle cx="76" cy="116" r="10" fill="{STROKE}"/>
  <circle cx="116" cy="116" r="10" fill="{ACCENT}"/>
</svg>''',

    # Bancos & Finanças
    "ic_nubank": f'''<svg xmlns="http://www.w3.org/2000/svg" width="192" height="192" viewBox="0 0 192 192">
  <rect x="34" y="48" width="124" height="96" rx="22" fill="none" stroke="{STROKE}" stroke-width="10"/>
  <path d="M64 120 V72 L86 120 V72" fill="none" stroke="{ACCENT}" stroke-width="10" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M106 72 V108 C106 116 112 120 120 120 C128 120 134 116 134 108 V72" fill="none" stroke="{STROKE}" stroke-width="10" stroke-linecap="round"/>
</svg>''',

    "ic_inter": f'''<svg xmlns="http://www.w3.org/2000/svg" width="192" height="192" viewBox="0 0 192 192">
  <rect x="36" y="36" width="120" height="120" rx="30" fill="none" stroke="{STROKE}" stroke-width="10"/>
  <circle cx="76" cy="72" r="10" fill="{ACCENT}"/>
  <line x1="76" y1="94" x2="76" y2="134" stroke="{ACCENT}" stroke-width="10" stroke-linecap="round"/>
  <path d="M106 94 V134 M106 110 C114 98 128 98 134 110 V134" fill="none" stroke="{STROKE}" stroke-width="10" stroke-linecap="round"/>
</svg>''',

    "ic_caixa": f'''<svg xmlns="http://www.w3.org/2000/svg" width="192" height="192" viewBox="0 0 192 192">
  <rect x="36" y="36" width="120" height="120" rx="24" fill="none" stroke="{STROKE}" stroke-width="10"/>
  <line x1="64" y1="64" x2="128" y2="128" stroke="{ACCENT}" stroke-width="16" stroke-linecap="round"/>
  <line x1="128" y1="64" x2="64" y2="128" stroke="{STROKE}" stroke-width="16" stroke-linecap="round"/>
</svg>''',

    "ic_santander": f'''<svg xmlns="http://www.w3.org/2000/svg" width="192" height="192" viewBox="0 0 192 192">
  <circle cx="96" cy="96" r="60" fill="none" stroke="{STROKE}" stroke-width="10"/>
  <path d="M96 52 C96 52 74 84 74 108 C74 126 84 136 96 136 C108 136 118 126 118 108 C118 84 96 52 96 52 Z" fill="{ACCENT}"/>
</svg>''',

    "ic_picpay": f'''<svg xmlns="http://www.w3.org/2000/svg" width="192" height="192" viewBox="0 0 192 192">
  <circle cx="96" cy="96" r="60" fill="none" stroke="{STROKE}" stroke-width="10"/>
  <path d="M80 64 H106 C120 64 128 72 128 84 C128 96 120 104 106 104 H80 V136" fill="none" stroke="{STROKE}" stroke-width="10" stroke-linecap="round"/>
  <circle cx="104" cy="84" r="8" fill="{ACCENT}"/>
</svg>''',

    "ic_mercadopago": f'''<svg xmlns="http://www.w3.org/2000/svg" width="192" height="192" viewBox="0 0 192 192">
  <rect x="34" y="48" width="124" height="96" rx="20" fill="none" stroke="{STROKE}" stroke-width="10"/>
  <circle cx="96" cy="96" r="22" fill="{ACCENT}"/>
  <line x1="60" y1="96" x2="74" y2="96" stroke="{STROKE}" stroke-width="8" stroke-linecap="round"/>
  <line x1="118" y1="96" x2="132" y2="96" stroke="{STROKE}" stroke-width="8" stroke-linecap="round"/>
</svg>''',

    "ic_wallet": f'''<svg xmlns="http://www.w3.org/2000/svg" width="192" height="192" viewBox="0 0 192 192">
  <rect x="36" y="56" width="120" height="88" rx="18" fill="none" stroke="{STROKE}" stroke-width="10"/>
  <path d="M120 86 H156 V114 H120 C114 114 110 110 110 100 C110 90 114 86 120 86 Z" fill="{ACCENT}" stroke="{STROKE}" stroke-width="6"/>
  <circle cx="132" cy="100" r="5" fill="#FFFFFF"/>
</svg>''',

    "ic_crypto": f'''<svg xmlns="http://www.w3.org/2000/svg" width="192" height="192" viewBox="0 0 192 192">
  <circle cx="96" cy="96" r="60" fill="none" stroke="{STROKE}" stroke-width="10"/>
  <path d="M84 64 H108 C118 64 124 70 124 78 C124 84 120 90 112 92 C122 94 126 100 126 108 C126 118 118 124 106 124 H84 V64 Z" fill="none" stroke="{STROKE}" stroke-width="10"/>
  <circle cx="106" cy="78" r="6" fill="{ACCENT}"/>
  <circle cx="106" cy="108" r="6" fill="{ACCENT}"/>
</svg>''',

    "ic_finance": f'''<svg xmlns="http://www.w3.org/2000/svg" width="192" height="192" viewBox="0 0 192 192">
  <rect x="36" y="52" width="120" height="92" rx="18" fill="none" stroke="{STROKE}" stroke-width="10"/>
  <circle cx="96" cy="98" r="18" fill="{ACCENT}"/>
  <line x1="36" y1="80" x2="156" y2="80" stroke="{STROKE}" stroke-width="8"/>
</svg>''',

    # Compras, Transporte & Delivery
    "ic_mercadolivre": f'''<svg xmlns="http://www.w3.org/2000/svg" width="192" height="192" viewBox="0 0 192 192">
  <circle cx="96" cy="96" r="60" fill="none" stroke="{STROKE}" stroke-width="10"/>
  <path d="M60 110 L84 90 L108 104 L132 82" fill="none" stroke="{STROKE}" stroke-width="10" stroke-linecap="round" stroke-linejoin="round"/>
  <circle cx="108" cy="104" r="8" fill="{ACCENT}"/>
</svg>''',

    "ic_shopee": f'''<svg xmlns="http://www.w3.org/2000/svg" width="192" height="192" viewBox="0 0 192 192">
  <path d="M46 76 L56 150 C58 156 64 160 70 160 H122 C128 160 134 156 136 150 L146 76 Z" fill="none" stroke="{STROKE}" stroke-width="10" stroke-linejoin="round"/>
  <path d="M72 76 C72 52 82 40 96 40 C110 40 120 52 120 76" fill="none" stroke="{STROKE}" stroke-width="10"/>
  <path d="M108 98 C108 94 102 92 96 92 C90 92 84 94 84 100 C84 112 110 110 110 122 C110 128 104 132 96 132 C88 132 82 128 82 122" fill="none" stroke="{ACCENT}" stroke-width="8" stroke-linecap="round"/>
</svg>''',

    "ic_magalu": f'''<svg xmlns="http://www.w3.org/2000/svg" width="192" height="192" viewBox="0 0 192 192">
  <circle cx="76" cy="148" r="10" fill="{ACCENT}"/>
  <circle cx="132" cy="148" r="10" fill="{ACCENT}"/>
  <path d="M44 54 H62 L74 122 H142 L154 74 H66" fill="none" stroke="{STROKE}" stroke-width="10" stroke-linecap="round" stroke-linejoin="round"/>
</svg>''',

    "ic_ifood": f'''<svg xmlns="http://www.w3.org/2000/svg" width="192" height="192" viewBox="0 0 192 192">
  <path d="M96 52 C60 52 46 86 46 104 H146 C146 86 132 52 96 52 Z" fill="{ACCENT}"/>
  <line x1="38" y1="120" x2="154" y2="120" stroke="{STROKE}" stroke-width="10" stroke-linecap="round"/>
  <circle cx="96" cy="42" r="8" fill="{STROKE}"/>
</svg>''',

    "ic_uber": f'''<svg xmlns="http://www.w3.org/2000/svg" width="192" height="192" viewBox="0 0 192 192">
  <rect x="36" y="36" width="120" height="120" rx="30" fill="none" stroke="{STROKE}" stroke-width="10"/>
  <path d="M68 68 V104 C68 116 78 124 96 124 C114 124 124 116 124 104 V68" fill="none" stroke="{STROKE}" stroke-width="12" stroke-linecap="round"/>
  <circle cx="96" cy="124" r="8" fill="{ACCENT}"/>
</svg>''',

    "ic_99": f'''<svg xmlns="http://www.w3.org/2000/svg" width="192" height="192" viewBox="0 0 192 192">
  <rect x="36" y="36" width="120" height="120" rx="30" fill="none" stroke="{STROKE}" stroke-width="10"/>
  <circle cx="74" cy="86" r="14" fill="{ACCENT}"/>
  <path d="M88 86 V120" stroke="{STROKE}" stroke-width="10" stroke-linecap="round"/>
  <circle cx="118" cy="86" r="14" fill="{ACCENT}"/>
  <path d="M132 86 V120" stroke="{STROKE}" stroke-width="10" stroke-linecap="round"/>
</svg>''',

    "ic_car": f'''<svg xmlns="http://www.w3.org/2000/svg" width="192" height="192" viewBox="0 0 192 192">
  <path d="M52 108 L66 68 C70 60 78 56 86 56 H106 C114 56 122 60 126 68 L140 108 Z" fill="none" stroke="{STROKE}" stroke-width="10" stroke-linejoin="round"/>
  <rect x="38" y="104" width="116" height="38" rx="10" fill="none" stroke="{STROKE}" stroke-width="10"/>
  <circle cx="64" cy="144" r="12" fill="{ACCENT}"/>
  <circle cx="128" cy="144" r="12" fill="{ACCENT}"/>
</svg>''',

    "ic_package": f'''<svg xmlns="http://www.w3.org/2000/svg" width="192" height="192" viewBox="0 0 192 192">
  <polygon points="96,40 152,70 152,132 96,162 40,132 40,70" fill="none" stroke="{STROKE}" stroke-width="10" stroke-linejoin="round"/>
  <line x1="96" y1="40" x2="96" y2="162" stroke="{STROKE}" stroke-width="8"/>
  <line x1="40" y1="70" x2="96" y2="100" stroke="{STROKE}" stroke-width="8"/>
  <line x1="152" y1="70" x2="96" y2="100" stroke="{STROKE}" stroke-width="8"/>
  <polygon points="96,100 152,70 152,94 96,124" fill="{ACCENT}"/>
</svg>''',

    "ic_transit": f'''<svg xmlns="http://www.w3.org/2000/svg" width="192" height="192" viewBox="0 0 192 192">
  <rect x="48" y="44" width="96" height="106" rx="20" fill="none" stroke="{STROKE}" stroke-width="10"/>
  <line x1="48" y1="92" x2="144" y2="92" stroke="{STROKE}" stroke-width="8"/>
  <circle cx="72" cy="124" r="8" fill="{ACCENT}"/>
  <circle cx="120" cy="124" r="8" fill="{ACCENT}"/>
  <line x1="64" y1="150" x2="56" y2="164" stroke="{STROKE}" stroke-width="8" stroke-linecap="round"/>
  <line x1="128" y1="150" x2="136" y2="164" stroke="{STROKE}" stroke-width="8" stroke-linecap="round"/>
</svg>''',

    "ic_plane": f'''<svg xmlns="http://www.w3.org/2000/svg" width="192" height="192" viewBox="0 0 192 192">
  <path d="M96 36 L108 84 L160 102 V118 L108 108 L106 142 L120 154 V164 L96 158 L72 164 V154 L86 142 L84 108 L32 118 V102 L84 84 Z" fill="{ACCENT}" stroke="{STROKE}" stroke-width="6" stroke-linejoin="round"/>
</svg>''',

    # Utilitários Google & Sistema
    "ic_chrome": f'''<svg xmlns="http://www.w3.org/2000/svg" width="192" height="192" viewBox="0 0 192 192">
  <circle cx="96" cy="96" r="60" fill="none" stroke="{STROKE}" stroke-width="10"/>
  <circle cx="96" cy="96" r="24" fill="{ACCENT}" stroke="{STROKE}" stroke-width="8"/>
  <line x1="96" y1="36" x2="146" y2="70" stroke="{STROKE}" stroke-width="8"/>
  <line x1="146" y1="112" x2="96" y2="156" stroke="{STROKE}" stroke-width="8"/>
  <line x1="46" y1="112" x2="72" y2="72" stroke="{STROKE}" stroke-width="8"/>
</svg>''',

    "ic_firefox": f'''<svg xmlns="http://www.w3.org/2000/svg" width="192" height="192" viewBox="0 0 192 192">
  <circle cx="96" cy="96" r="58" fill="none" stroke="{STROKE}" stroke-width="10"/>
  <path d="M142 64 C132 46 112 36 96 36 C64 36 38 64 38 98 C38 132 64 158 98 158 C132 158 158 132 158 98 C158 88 154 78 148 70 C144 80 134 88 122 88 C108 88 98 78 98 64 C98 52 108 42 120 42 C128 42 136 46 142 64 Z" fill="{ACCENT}"/>
</svg>''',

    "ic_browser": f'''<svg xmlns="http://www.w3.org/2000/svg" width="192" height="192" viewBox="0 0 192 192">
  <circle cx="96" cy="96" r="60" fill="none" stroke="{STROKE}" stroke-width="10"/>
  <ellipse cx="96" cy="96" rx="28" ry="60" fill="none" stroke="{STROKE}" stroke-width="8"/>
  <line x1="36" y1="96" x2="156" y2="96" stroke="{STROKE}" stroke-width="8"/>
  <circle cx="120" cy="72" r="8" fill="{ACCENT}"/>
</svg>''',

    "ic_playstore": f'''<svg xmlns="http://www.w3.org/2000/svg" width="192" height="192" viewBox="0 0 192 192">
  <polygon points="46,40 148,96 46,152" fill="none" stroke="{STROKE}" stroke-width="10" stroke-linejoin="round"/>
  <polygon points="46,40 112,96 46,114" fill="{ACCENT}"/>
</svg>''',

    "ic_camera": f'''<svg xmlns="http://www.w3.org/2000/svg" width="192" height="192" viewBox="0 0 192 192">
  <path d="M40 68 L56 50 H84 L94 68 H152 C158 68 164 74 164 80 V144 C164 150 158 156 152 156 H40 C34 156 28 150 28 144 V80 C28 74 34 68 40 68 Z" fill="none" stroke="{STROKE}" stroke-width="10" stroke-linejoin="round"/>
  <circle cx="106" cy="112" r="26" fill="none" stroke="{STROKE}" stroke-width="8"/>
  <circle cx="106" cy="112" r="12" fill="{ACCENT}"/>
</svg>''',

    "ic_photos": f'''<svg xmlns="http://www.w3.org/2000/svg" width="192" height="192" viewBox="0 0 192 192">
  <circle cx="96" cy="68" r="22" fill="none" stroke="{STROKE}" stroke-width="8"/>
  <circle cx="124" cy="96" r="22" fill="none" stroke="{STROKE}" stroke-width="8"/>
  <circle cx="96" cy="124" r="22" fill="none" stroke="{STROKE}" stroke-width="8"/>
  <circle cx="68" cy="96" r="22" fill="none" stroke="{STROKE}" stroke-width="8"/>
  <circle cx="96" cy="96" r="14" fill="{ACCENT}"/>
</svg>''',

    "ic_maps": f'''<svg xmlns="http://www.w3.org/2000/svg" width="192" height="192" viewBox="0 0 192 192">
  <path d="M42 56 L78 44 L114 56 L150 44 V136 L114 148 L78 136 L42 148 Z" fill="none" stroke="{STROKE}" stroke-width="10" stroke-linejoin="round"/>
  <line x1="78" y1="44" x2="78" y2="136" stroke="{STROKE}" stroke-width="8"/>
  <line x1="114" y1="56" x2="114" y2="148" stroke="{STROKE}" stroke-width="8"/>
  <circle cx="96" cy="92" r="16" fill="{ACCENT}"/>
</svg>''',

    "ic_calendar": f'''<svg xmlns="http://www.w3.org/2000/svg" width="192" height="192" viewBox="0 0 192 192">
  <rect x="36" y="48" width="120" height="106" rx="20" fill="none" stroke="{STROKE}" stroke-width="10"/>
  <line x1="36" y1="80" x2="156" y2="80" stroke="{STROKE}" stroke-width="8"/>
  <line x1="68" y1="36" x2="68" y2="56" stroke="{STROKE}" stroke-width="10" stroke-linecap="round"/>
  <line x1="124" y1="36" x2="124" y2="56" stroke="{STROKE}" stroke-width="10" stroke-linecap="round"/>
  <rect x="74" y="102" width="24" height="24" rx="6" fill="{ACCENT}"/>
</svg>''',

    "ic_clock": f'''<svg xmlns="http://www.w3.org/2000/svg" width="192" height="192" viewBox="0 0 192 192">
  <circle cx="96" cy="96" r="60" fill="none" stroke="{STROKE}" stroke-width="10"/>
  <polyline points="96,56 96,96 124,96" fill="none" stroke="{ACCENT}" stroke-width="10" stroke-linecap="round" stroke-linejoin="round"/>
</svg>''',

    "ic_calculator": f'''<svg xmlns="http://www.w3.org/2000/svg" width="192" height="192" viewBox="0 0 192 192">
  <rect x="42" y="38" width="108" height="124" rx="20" fill="none" stroke="{STROKE}" stroke-width="10"/>
  <rect x="58" y="54" width="76" height="24" rx="6" fill="{ACCENT}"/>
  <circle cx="68" cy="102" r="6" fill="{STROKE}"/>
  <circle cx="96" cy="102" r="6" fill="{STROKE}"/>
  <circle cx="124" cy="102" r="6" fill="{STROKE}"/>
  <circle cx="68" cy="130" r="6" fill="{STROKE}"/>
  <circle cx="96" cy="130" r="6" fill="{STROKE}"/>
  <circle cx="124" cy="130" r="6" fill="{ACCENT}"/>
</svg>''',

    "ic_notes": f'''<svg xmlns="http://www.w3.org/2000/svg" width="192" height="192" viewBox="0 0 192 192">
  <path d="M46 42 H118 L146 70 V150 H46 Z" fill="none" stroke="{STROKE}" stroke-width="10" stroke-linejoin="round"/>
  <polygon points="118,42 146,70 118,70" fill="{ACCENT}"/>
  <line x1="68" y1="84" x2="104" y2="84" stroke="{STROKE}" stroke-width="8" stroke-linecap="round"/>
  <line x1="68" y1="108" x2="124" y2="108" stroke="{STROKE}" stroke-width="8" stroke-linecap="round"/>
  <line x1="68" y1="130" x2="114" y2="130" stroke="{STROKE}" stroke-width="8" stroke-linecap="round"/>
</svg>''',

    "ic_drive": f'''<svg xmlns="http://www.w3.org/2000/svg" width="192" height="192" viewBox="0 0 192 192">
  <polygon points="96,44 148,138 44,138" fill="none" stroke="{STROKE}" stroke-width="10" stroke-linejoin="round"/>
  <polygon points="96,44 122,91 69,91" fill="{ACCENT}"/>
</svg>''',

    "ic_files": f'''<svg xmlns="http://www.w3.org/2000/svg" width="192" height="192" viewBox="0 0 192 192">
  <path d="M38 56 C38 50 44 44 50 44 H80 L96 62 H142 C148 62 154 68 154 74 V138 C154 144 148 150 142 150 H50 C44 150 38 144 38 138 Z" fill="none" stroke="{STROKE}" stroke-width="10" stroke-linejoin="round"/>
  <polygon points="38,82 154,82 154,112 38,112" fill="{ACCENT}" opacity="0.8"/>
</svg>''',

    "ic_settings": f'''<svg xmlns="http://www.w3.org/2000/svg" width="192" height="192" viewBox="0 0 192 192">
  <circle cx="96" cy="96" r="26" fill="{ACCENT}" stroke="{STROKE}" stroke-width="8"/>
  <circle cx="96" cy="96" r="56" fill="none" stroke="{STROKE}" stroke-width="10" stroke-dasharray="28 16"/>
</svg>''',

    "ic_security": f'''<svg xmlns="http://www.w3.org/2000/svg" width="192" height="192" viewBox="0 0 192 192">
  <path d="M96 36 L150 48 V100 C150 134 124 158 96 168 C68 158 42 134 42 100 V48 Z" fill="none" stroke="{STROKE}" stroke-width="10" stroke-linejoin="round"/>
  <polygon points="96,72 118,94 118,124 96,142 74,124 74,94" fill="{ACCENT}"/>
</svg>''',

    "ic_search": f'''<svg xmlns="http://www.w3.org/2000/svg" width="192" height="192" viewBox="0 0 192 192">
  <circle cx="86" cy="86" r="46" fill="none" stroke="{STROKE}" stroke-width="10"/>
  <line x1="120" y1="120" x2="154" y2="154" stroke="{STROKE}" stroke-width="12" stroke-linecap="round"/>
  <circle cx="86" cy="86" r="16" fill="{ACCENT}"/>
</svg>''',

    "ic_mic": f'''<svg xmlns="http://www.w3.org/2000/svg" width="192" height="192" viewBox="0 0 192 192">
  <rect x="78" y="44" width="36" height="64" rx="18" fill="{ACCENT}" stroke="{STROKE}" stroke-width="8"/>
  <path d="M56 88 C56 114 74 132 96 132 C118 132 136 114 136 88" fill="none" stroke="{STROKE}" stroke-width="8" stroke-linecap="round"/>
  <line x1="96" y1="132" x2="96" y2="156" stroke="{STROKE}" stroke-width="8"/>
  <line x1="76" y1="156" x2="116" y2="156" stroke="{STROKE}" stroke-width="8" stroke-linecap="round"/>
</svg>''',

    "ic_weather": f'''<svg xmlns="http://www.w3.org/2000/svg" width="192" height="192" viewBox="0 0 192 192">
  <circle cx="120" cy="74" r="26" fill="{ACCENT}"/>
  <path d="M60 148 C44 148 34 136 34 122 C34 108 46 98 60 98 C64 82 78 72 96 72 C114 72 128 84 130 100 C144 100 156 110 156 124 C156 138 144 148 130 148 Z" fill="none" stroke="{STROKE}" stroke-width="10" stroke-linejoin="round"/>
</svg>''',

    "ic_fitness": f'''<svg xmlns="http://www.w3.org/2000/svg" width="192" height="192" viewBox="0 0 192 192">
  <path d="M96 150 L46 96 C32 82 32 58 48 44 C64 30 86 34 96 48 C106 34 128 30 144 44 C160 58 160 82 146 96 Z" fill="none" stroke="{STROKE}" stroke-width="10" stroke-linejoin="round"/>
  <polyline points="46,96 74,96 86,72 104,118 116,96 146,96" fill="none" stroke="{ACCENT}" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"/>
</svg>''',

    "ic_meet": f'''<svg xmlns="http://www.w3.org/2000/svg" width="192" height="192" viewBox="0 0 192 192">
  <rect x="36" y="56" width="86" height="80" rx="18" fill="none" stroke="{STROKE}" stroke-width="10"/>
  <polygon points="122,86 156,66 156,126 122,106" fill="{ACCENT}" stroke="{STROKE}" stroke-width="8" stroke-linejoin="round"/>
</svg>''',

    "ic_cast": f'''<svg xmlns="http://www.w3.org/2000/svg" width="192" height="192" viewBox="0 0 192 192">
  <rect x="36" y="48" width="120" height="96" rx="16" fill="none" stroke="{STROKE}" stroke-width="10"/>
  <circle cx="54" cy="126" r="6" fill="{ACCENT}"/>
  <path d="M46 102 C60 102 70 114 70 128" fill="none" stroke="{STROKE}" stroke-width="8" stroke-linecap="round"/>
  <path d="M46 80 C74 80 94 100 94 128" fill="none" stroke="{ACCENT}" stroke-width="8" stroke-linecap="round"/>
</svg>''',

    "ic_family": f'''<svg xmlns="http://www.w3.org/2000/svg" width="192" height="192" viewBox="0 0 192 192">
  <circle cx="74" cy="68" r="18" fill="none" stroke="{STROKE}" stroke-width="8"/>
  <path d="M44 142 C44 116 58 104 74 104 C90 104 104 116 104 142" fill="none" stroke="{STROKE}" stroke-width="8"/>
  <circle cx="124" cy="86" r="14" fill="{ACCENT}"/>
  <path d="M106 142 C106 124 114 114 124 114 C134 114 144 124 144 142" fill="none" stroke="{STROKE}" stroke-width="8"/>
</svg>''',

    "ic_book": f'''<svg xmlns="http://www.w3.org/2000/svg" width="192" height="192" viewBox="0 0 192 192">
  <path d="M96 60 C80 48 56 48 40 56 V144 C56 136 80 136 96 148 C112 136 136 136 152 144 V56 C136 48 112 48 96 60 Z" fill="none" stroke="{STROKE}" stroke-width="10" stroke-linejoin="round"/>
  <line x1="96" y1="60" x2="96" y2="148" stroke="{STROKE}" stroke-width="8"/>
  <polygon points="120,52 134,52 134,88 127,80 120,88" fill="{ACCENT}"/>
</svg>''',

    "ic_gov": f'''<svg xmlns="http://www.w3.org/2000/svg" width="192" height="192" viewBox="0 0 192 192">
  <polygon points="96,40 156,66 36,66" fill="none" stroke="{STROKE}" stroke-width="10" stroke-linejoin="round"/>
  <line x1="56" y1="76" x2="56" y2="132" stroke="{STROKE}" stroke-width="8"/>
  <line x1="82" y1="76" x2="82" y2="132" stroke="{STROKE}" stroke-width="8"/>
  <line x1="110" y1="76" x2="110" y2="132" stroke="{STROKE}" stroke-width="8"/>
  <line x1="136" y1="76" x2="136" y2="132" stroke="{STROKE}" stroke-width="8"/>
  <rect x="36" y="132" width="120" height="18" rx="4" fill="{ACCENT}"/>
</svg>''',

    "ic_telecom": f'''<svg xmlns="http://www.w3.org/2000/svg" width="192" height="192" viewBox="0 0 192 192">
  <line x1="96" y1="46" x2="96" y2="152" stroke="{STROKE}" stroke-width="10"/>
  <line x1="72" y1="152" x2="120" y2="152" stroke="{STROKE}" stroke-width="10" stroke-linecap="round"/>
  <circle cx="96" cy="46" r="10" fill="{ACCENT}"/>
  <path d="M74 70 C60 84 60 108 74 122" fill="none" stroke="{STROKE}" stroke-width="8" stroke-linecap="round"/>
  <path d="M118 70 C132 84 132 108 118 122" fill="none" stroke="{STROKE}" stroke-width="8" stroke-linecap="round"/>
</svg>''',

    "ic_tool": f'''<svg xmlns="http://www.w3.org/2000/svg" width="192" height="192" viewBox="0 0 192 192">
  <line x1="56" y1="136" x2="136" y2="56" stroke="{STROKE}" stroke-width="12" stroke-linecap="round"/>
  <line x1="136" y1="136" x2="56" y2="56" stroke="{STROKE}" stroke-width="12" stroke-linecap="round"/>
  <circle cx="136" cy="56" r="14" fill="{ACCENT}"/>
</svg>''',

    "ic_scan": f'''<svg xmlns="http://www.w3.org/2000/svg" width="192" height="192" viewBox="0 0 192 192">
  <path d="M60 44 H44 V60 M132 44 H148 V60 M44 132 V148 H60 M148 132 V148 H132" fill="none" stroke="{STROKE}" stroke-width="10" stroke-linecap="round" stroke-linejoin="round"/>
  <line x1="36" y1="96" x2="156" y2="96" stroke="{ACCENT}" stroke-width="10" stroke-linecap="round"/>
</svg>''',

    "ic_web_pwa": f'''<svg xmlns="http://www.w3.org/2000/svg" width="192" height="192" viewBox="0 0 192 192">
  <rect x="36" y="44" width="120" height="104" rx="20" fill="none" stroke="{STROKE}" stroke-width="10"/>
  <line x1="36" y1="74" x2="156" y2="74" stroke="{STROKE}" stroke-width="8"/>
  <circle cx="56" cy="58" r="5" fill="{ACCENT}"/>
  <circle cx="72" cy="58" r="5" fill="{STROKE}"/>
  <polygon points="106,120 126,100 114,100 114,88 100,88 100,100 88,100" fill="{ACCENT}"/>
</svg>''',

    "ic_generic_app": f'''<svg xmlns="http://www.w3.org/2000/svg" width="192" height="192" viewBox="0 0 192 192">
  <rect x="36" y="36" width="120" height="120" rx="32" fill="none" stroke="{STROKE}" stroke-width="10"/>
  <circle cx="96" cy="96" r="22" fill="{ACCENT}"/>
  <circle cx="96" cy="96" r="42" fill="none" stroke="{STROKE}" stroke-width="6" stroke-dasharray="14 10"/>
</svg>'''
}

# ------------------------------------------------------------------------------
# INTEGRAÇÃO DE NOVOS SVGS VETORIAIS DEDICADOS (OUTLINE CHROMA HORIZON)
# ------------------------------------------------------------------------------
sys.path.insert(0, str(SRC_DIR))
try:
    from new_svgs import NEW_SVGS
    SVGS.update(NEW_SVGS)
    print(f"[*] {len(NEW_SVGS)} novos vetores dedicados integrados de new_svgs.py (Total SVGS: {len(SVGS)})")
except ImportError:
    pass

# ==============================================================================
# MOTOR DE CLASSIFICAÇÃO INTELIGENTE (100% DAS ATIVIDADES DO MOTO G35 - ZERO COLISÕES)
# ==============================================================================

DEDICATED_COMPONENT_MAP = {
    # Motorola CCC Notification Atividades Distintas
    'com.motorola.ccc.notification/com.motorola.engageapp.ui.HelloFeedActivity': 'ic_moto_feed',
    'com.motorola.ccc.notification/com.motorola.engageapp.ui.MarketplaceActivity': 'ic_moto_marketplace',
    'com.motorola.ccc.notification/com.motorola.engageapp.ui.MotopayActivity': 'ic_motopay',
    'com.motorola.ccc.notification/com.motorola.loyaltywebview.LoyaltyActivity': 'ic_clube_vantagens',
    # Twitter / X entrada direta
    'com.twitter.android/com.x.android.main.MainActivity': 'ic_twitter',
}

DEDICATED_PACKAGE_MAP = {
    # 1. Governo & Cidadania
    'br.jus.tse.eleitoral.etitulo': 'ic_etitulo',
    'br.gov.dataprev.meuinss': 'ic_meuinss',
    'br.gov.dataprev.carteiradigital': 'ic_carteiradigital',
    'br.gov.meugovbr': 'ic_meugov',
    'com.identidadenacional': 'ic_identidadenacional',
    'br.gov.sp.educacao.saladofuturo': 'ic_saladofuturo',
    'br.gov.caixa.tem': 'ic_caixatem',
    'br.gov.caixa.fgts.trabalhador': 'ic_fgts',

    # 2. Fintech & Pagamentos
    'com.recarga.recarga': 'ic_recargapay',
    'br.com.koin': 'ic_koin',
    'br.com.meutudo': 'ic_meutudo',
    'com.facio.facio_app': 'ic_facio',
    'com.maiscard.myapp': 'ic_maiscard',
    'io.cloudwalk.pierre': 'ic_infinitepay',
    'com.paypal.android.p2pmobile': 'ic_paypal',

    # 3. Motorola & Utilitários Regionais
    'com.motorola.help': 'ic_moto_help',
    'com.motorola.genie': 'ic_moto_genie',
    'com.motorola.spaces': 'ic_moto_spaces',
    'com.motorola.ccc.notification': 'ic_moto_notifications',
    'com.gigs.motorolaglobalconnect': 'ic_moto_connect',
    'com.motorola.securityhub': 'ic_moto_secure',
    'app.ouvidoria.ouvidoriaept': 'ic_ept_marica',
    'br.com.econdos.app': 'ic_econdos',
    'com.deway.ampla': 'ic_ampla',
    'com.mksolutions.sacplus.elevetelecom': 'ic_eleve_telecom',
    'org.flukeapp': 'ic_fluke',

    # 4. IA & Assistentes
    'com.google.android.apps.bard': 'ic_gemini',
    'com.google.android.apps.googleassistant': 'ic_assistant',
    'com.google.android.apps.labs.language.tailwind': 'ic_notebooklm',
    'com.google.android.apps.labs.reuben': 'ic_google_labs',
    'com.google.android.apps.labs.whisk': 'ic_google_whisk',
    'com.llmproxy': 'ic_llmproxy',
    'com.vel.aifriend.android': 'ic_aifriend',

    # 5. Jogos, Controles & VR
    'com.abitdo.advance': 'ic_eightbitdo',
    'com.motorola.gamemode': 'ic_moto_game',
    'com.redphx.betterxc': 'ic_better_xcloud',
    'com.nebula.release': 'ic_nebula',
    'com.pearlabyss.pearlapp': 'ic_pearlabyss',
    'com.pryshedko.mtisland': 'ic_mtisland',
    'com.microsoft.xboxone.smartglass.beta': 'ic_xbox_beta',
    'com.microsoft.xboxone.smartglass': 'ic_xbox',
    'com.valvesoftware.android.steam.friendsui': 'ic_steam_chat',
    'com.valvesoftware.android.steam.community': 'ic_steam',

    # 6. Launchers & Customização
    'bitpit.launcher': 'ic_niagara',
    'org.kustom.widget': 'ic_kwgt',
    'app.moertel.retro.iconpack.neon': 'ic_retro_iconpack',
    'app.moertel.retro.wallpaper.collection': 'ic_retro_wallpaper',
    'com.jndapp.minimal.widgets': 'ic_minimal_widgets',
    'com.nothing.icon.free': 'ic_nothing_icons',

    # 7. Carteiras, Cripto & 2FA / Segurança / Telecom
    'com.wallet.crypto.trustapp': 'ic_trustwallet',
    'com.google.android.apps.walletnfcrel': 'ic_google_wallet',
    'com.binance.dev': 'ic_binance',
    'com.gateio.gateio': 'ic_gateio',
    'com.beemdevelopment.aegis': 'ic_aegis',
    'com.azure.authenticator': 'ic_ms_authenticator',
    'proton.android.authenticator': 'ic_proton_auth',
    'proton.android.pass': 'ic_proton_pass',
    'com.tailscale.ipn': 'ic_tailscale',
    'ch.protonvpn.android': 'ic_proton_vpn',
    'br.com.vivo.vivoeasy': 'ic_vivo_easy',
    'br.com.vivo': 'ic_vivo',
    'com.kunxxslabs.antigravityremote': 'ic_antigravity_remote',
    'com.deskangel.daremote': 'ic_daremote',
    'com.google.android.apps.safetyhub': 'ic_safety_hub',
    'com.google.android.apps.adm': 'ic_find_device',
    'com.android.stk': 'ic_sim_card',

    # 8. Terminais, Wi-Fi, Arquivos, Redes Sociais & WebAPKs
    'com.termux.api': 'ic_termux_api',
    'com.termux.boot': 'ic_termux_boot',
    'com.termux': 'ic_terminal',
    'ua.com.wifisolutions.wifivr': 'ic_wifi_ar',
    'ua.com.wifisolutions.wifiheatmap': 'ic_wifi_heatmap',
    'me.zhanghai.android.files': 'ic_material_files',
    'com.google.android.apps.nbu.files': 'ic_files',
    'com.ss.android.tt.creator': 'ic_tiktok_studio',
    'com.ss.android.ttmd.video': 'ic_tiktok_video',
    'com.zhiliaoapp.musically': 'ic_tiktok',
    'com.facebook.stella': 'ic_meta_view',
    'com.facebook.katana': 'ic_facebook',
    'com.revoke.health.alarmclock': 'ic_alarm_health',
    'com.sftp_manager': 'ic_sftp',
    'com.smartplay.pulseplayera': 'ic_pulse_player',
    'com.smartPlay.PulsePlayerA': 'ic_pulse_player',
    'com.twitter.android': 'ic_twitter',
    'com.x.android': 'ic_twitter',
    'org.chromium.webapk.a20dc157143821a5e_v2': 'ic_ai_studio',
    'org.chromium.webapk.a61ab75f7f8e63629_v2': 'ic_cloud_gaming',
    'org.chromium.webapk.a25944dd8b1219c47_v2': 'ic_david_herick',
    'org.chromium.webapk.a82dfa536610009bf_v2': 'ic_google_one',
    'com.google.android.apps.subscriptions.red': 'ic_google_one',
    'com.google.android.apps.chromecast.app': 'ic_cast',
    'com.nianwei.cloudphone': 'ic_remote',

    # 9. Produtividade, Nuvem, Ferramentas & Mídia
    'com.google.android.keep': 'ic_keep',
    'com.google.android.apps.tasks': 'ic_tasks',
    'com.microsoft.office.onenote': 'ic_onenote',
    'com.microsoft.office.outlook': 'ic_outlook',
    'ch.protonmail.android': 'ic_proton_mail',
    'com.microsoft.skydrive': 'ic_onedrive',
    'me.proton.android.drive': 'ic_proton_drive',
    'com.microsoft.bing': 'ic_bing',
    'com.riocardmais.autoatendimento': 'ic_riocard',
    'com.skyradar.flight.tracker': 'ic_flightradar',
    'eu.depau.etchdroid': 'ic_etchdroid',
    'cool.nfc': 'ic_nfc_tools',
    'com.world.youcinemobile': 'ic_youcine',
    'com.edjing.edjingdjturntable': 'ic_edjing',
    'com.avid.cue': 'ic_avid_cue',
    'com.fitbit.fitbitmobile': 'ic_fitbit',

    # 10. Atualização v2.1.0 (Novos Apps Moto G35)
    'com.google.android.apps.googlevoice': 'ic_google_voice',
    'app.monitorworld': 'ic_monitorworld',
    'co.median.android.wzbenm': 'ic_polymtrade',
    'com.ankama.dofustouch': 'ic_dofus_touch',
    'com.google.ai.edge.gallery': 'ic_edge_gallery',
    'com.jndapp.nothing.widgets.pack': 'ic_everything_widgets',
    'com.kmzapps.worldmonitor': 'ic_globealert',
    'com.zenith.alicestudio': 'ic_alice_studio',
    # v2.2.0 — New dedicated icons
    'com.zenith.ana': 'ic_zenith_nora',
    'com.facebook.aura': 'ic_meta_muse',
    'com.github.android': 'ic_github',
    'tv.twitch.android.app': 'ic_twitch',
    'com.stripe.link.android': 'ic_stripe_link',
    'com.tinder': 'ic_tinder',
    'net.blackenvelope.writeinrunic': 'ic_write_in_runic',
    'com.photomanager.imagephotogallery': 'ic_photo_manager',
    'br.gov.caixa.superapp': 'ic_caixa_superapp',
}

# Atividades adicionais garantidas no build (mesmo com ADB offline)
EXTRA_LAUNCHER_ACTIVITIES = [
    'com.google.android.apps.googlevoice/.SplashActivity',
    'app.monitorworld/.MainActivity',
    'co.median.android.wzbenm/co.median.android.LaunchActivity',
    'com.ankama.dofustouch/.MainActivity',
    'com.google.ai.edge.gallery/.MainActivity',
    'com.jndapp.nothing.widgets.pack/.MainActivity',
    'com.kmzapps.worldmonitor/.MainActivity',
    'com.zenith.alicestudio/.MainActivity',
    # v2.2.0 — New apps & updated launcher activities
    'com.zenith.ana/com.zenith.ana.MainActivity',
    'com.facebook.aura/com.facebook.aura.main.AuraMainActivity',
    'com.github.android/com.github.android.main.MainActivity',
    'tv.twitch.android.app/tv.twitch.android.app.core.LandingActivity',
    'com.stripe.link.android/com.stripe.link.app.MainActivity',
    'com.tinder/com.tinder.launch.internal.activities.LoginActivity',
    'net.blackenvelope.writeinrunic/net.blackenvelope.write.MainActivity',
    'com.photomanager.imagephotogallery/com.photomanager.imagephotogallery.Activity_Photo_Gallery.Splash_Activity_Pho',
    'br.gov.caixa.superapp/br.nEJgV3.gidb38.vtflR8.lUqup9',
    'br.com.gabba.Caixa/br.bixZo4.sANx07.ogvrc7.ui.wShPG1.uIWcC3',
    'com.mercadolibre/com.mercadolibre.SplashActivityAliasDefault',
    'com.shopee.br/com.shopee.app.biz.home.ui.home.HomeActivity',
    'cool.nfc/com.nfccool.AppIconStandard',
]

def classify_app(pkg: str, cls: str) -> str:
    p = pkg.lower()
    c = cls.lower()
    comp = f"{pkg}/{cls}"

    # 0a. Regras por componente exato (pkg/cls) - Máxima especificidade
    comp_lower = comp.lower()
    for comp_key, drawable_val in DEDICATED_COMPONENT_MAP.items():
        if comp_key.lower() == comp_lower:
            return drawable_val

    # 0b. Regras dedicadas pontuais para pacotes específicos (Outline Chroma Horizon)
    for pkg_key in sorted(DEDICATED_PACKAGE_MAP.keys(), key=len, reverse=True):
        pk_low = pkg_key.lower()
        if pk_low == p or pk_low in p:
            return DEDICATED_PACKAGE_MAP[pkg_key]

    
    # 1. IA & Assistentes
    if any(k in p for k in ['chatgpt', 'openai']): return 'ic_chatgpt'
    if any(k in p for k in ['claude', 'anthropic']): return 'ic_claude'
    if 'grok' in p: return 'ic_grok'
    if 'deepseek' in p: return 'ic_deepseek'
    if any(k in p for k in ['bard', 'googleassistant', 'aifriend', 'tailwind', 'reuben', 'whisk', 'llmproxy']): return 'ic_ai'

    # 2. Comunicação & Redes
    if 'whatsapp' in p: return 'ic_whatsapp'
    if any(k in p for k in ['telegram', 'telegraph', 'nekogram']): return 'ic_telegram'
    if 'discord' in p: return 'ic_discord'
    if 'instagram' in p: return 'ic_instagram'
    if 'facebook.katana' in p or 'facebook.stella' in p: return 'ic_facebook'
    if 'facebook.orca' in p: return 'ic_messenger'
    if 'twitter' in p or 'com.x.android' in p: return 'ic_twitter'
    if 'reddit' in p: return 'ic_reddit'
    if any(k in p for k in ['tiktok', 'musically', 'tt.creator', 'ttmd']): return 'ic_tiktok'
    if 'snapchat' in p: return 'ic_snapchat'
    if 'pinterest' in p: return 'ic_pinterest'
    if 'linkedin' in p: return 'ic_linkedin'
    if 'tumblr' in p: return 'ic_tumblr'
    if any(k in p for k in ['dynamite', 'osmium']): return 'ic_messages'

    # 3. Core Android & Google
    if any(k in p for k in ['dialer', 'phone']): return 'ic_phone'
    if any(k in p for k in ['messaging', 'mms']): return 'ic_messages'
    if 'contacts' in p: return 'ic_contacts'
    if 'camera' in p: return 'ic_camera'
    if any(k in p for k in ['photos', 'gallery']): return 'ic_photos'
    if 'chrome' in p: return 'ic_chrome'
    if any(k in p for k in ['firefox', 'mozilla']): return 'ic_firefox'
    if 'ucmobile' in p: return 'ic_browser'
    if 'vending' in p: return 'ic_playstore'
    if any(k in p for k in ['gm', 'mail', 'outlook']): return 'ic_mail'
    if 'maps' in p: return 'ic_maps'
    if 'calendar' in p: return 'ic_calendar'
    if any(k in p for k in ['deskclock', 'alarm']): return 'ic_clock'
    if 'calculator' in p: return 'ic_calculator'
    if any(k in p for k in ['keep', 'onenote', 'tasks']): return 'ic_notes'
    if any(k in p for k in ['docs', 'skydrive', 'drive']): return 'ic_drive'
    if 'files' in p or 'nbu.files' in p: return 'ic_files'
    if 'settings' in p: return 'ic_settings'
    if 'safetyhub' in p or 'security' in p: return 'ic_security'
    if any(k in p for k in ['googlequicksearchbox', 'search', 'bing', 'adm']): return 'ic_search'
    if 'soundrecorder' in p: return 'ic_mic'
    if 'fmradio' in p: return 'ic_radio'
    if 'timeweather' in p: return 'ic_weather'
    if any(k in p for k in ['fitness', 'fitbit', 'health']): return 'ic_fitness'
    if 'tachyon' in p: return 'ic_meet'
    if 'chromecast' in p: return 'ic_cast'
    if 'familylink' in p: return 'ic_family'
    if 'videos' in p or 'youcinemobile' in p: return 'ic_tv'
    if 'dolby' in p: return 'ic_audio'

    # 4. Multimídia & Streaming
    if 'youtube.music' in p: return 'ic_ytmusic'
    if 'youtube' in p or 'subscriptions.red' in p: return 'ic_youtube'
    if 'spotify' in p: return 'ic_spotify'
    if 'netflix' in p: return 'ic_netflix'
    if 'crunchyroll' in p: return 'ic_crunchyroll'
    if 'bilibili' in p: return 'ic_bilibili'
    if 'bookplay' in p: return 'ic_book'
    if 'edjing' in p or 'avid.cue' in p: return 'ic_music'
    if 'lemon.lvoverseas' in p: return 'ic_video_editor'

    # 5. Gaming & Cloud Gaming
    if 'steam' in p: return 'ic_steam'
    if 'xbox' in p: return 'ic_xbox'
    if 'geforcenow' in p or 'nvidia' in p: return 'ic_nvidia'
    if 'boosteroid' in p: return 'ic_boosteroid'
    if any(k in p for k in ['betterxc', 'gamemode', 'pearlabyss', 'mtisland', 'abitdo', 'nebula']): return 'ic_gamepad'

    # 6. Dev, Tech & Sistema
    if 'termux' in p: return 'ic_terminal'
    if 'obsidian' in p: return 'ic_obsidian'
    if 'syncthing' in p: return 'ic_sync'
    if any(k in p for k in ['tailscale', 'vpn']): return 'ic_vpn'
    if 'kdeconnect' in p: return 'ic_kde'
    if 'shizuku' in p: return 'ic_shizuku'
    if 'etchdroid' in p: return 'ic_usb'
    if 'aws' in p: return 'ic_aws'
    if any(k in p for k in ['azure', 'authenticator', 'aegis', 'proton.android.pass']): return 'ic_authenticator'
    if any(k in p for k in ['antigravity', 'daremote']): return 'ic_remote'
    if 'nfc' in p: return 'ic_nfc'
    if 'adguard' in p: return 'ic_shield'
    if 'wifi' in p: return 'ic_wifi'
    if any(k in p for k in ['bitpit.launcher', 'kustom', 'iconpack', 'wallpaper', 'minimal.widgets', 'nothing.icon']): return 'ic_launcher_theme'

    # 7. Bancos & Fintechs
    if 'nu.production' in p: return 'ic_nubank'
    if 'intermedium' in p: return 'ic_inter'
    if any(k in p for k in ['gabba.caixa', 'caixa']): return 'ic_caixa'
    if 'santander' in p: return 'ic_santander'
    if 'picpay' in p: return 'ic_picpay'
    if 'mercadopago' in p: return 'ic_mercadopago'
    if any(k in p for k in ['walletnfcrel', 'wallet', 'trustapp']): return 'ic_wallet'
    if any(k in p for k in ['binance', 'gateio']): return 'ic_crypto'
    if any(k in p for k in ['koin', 'meutudo', 'facio', 'maiscard', 'recarga', 'cloudwalk']): return 'ic_finance'

    # 8. Compras & Mobilidade
    if 'mercadolibre' in p: return 'ic_mercadolivre'
    if 'shopee' in p: return 'ic_shopee'
    if any(k in p for k in ['mlapp', 'luizalabs']): return 'ic_magalu'
    if 'ifood' in p: return 'ic_ifood'
    if 'ubercab' in p: return 'ic_uber'
    if 'taxis99' in p: return 'ic_99'
    if 'comuto' in p: return 'ic_car'
    if 'correios' in p: return 'ic_package'
    if 'riocard' in p: return 'ic_transit'
    if 'skyradar' in p: return 'ic_plane'

    # 9. Governo & Serviços Públicos
    if any(k in p for k in ['gov', 'dataprev', 'tse.eleitoral', 'identidadenacional', 'sp.educacao']): return 'ic_gov'
    if 'vivo' in p: return 'ic_telecom'
    if any(k in p for k in ['motorola', 'elevetelecom', 'ouvidoria', 'econdos', 'ampla', 'flukeapp']): return 'ic_tool'
    if 'scan' in p: return 'ic_scan'
    if 'chromium.webapk' in p: return 'ic_web_pwa'

    return 'ic_generic_app'

# ==============================================================================
# FLUXO DE CONSTRUÇÃO E LINKEDIÇÃO
# ==============================================================================

def main():
    print("=" * 70)
    print(" [⚡] INICIANDO CONSTRUÇÃO DO PACOTE OUTLINE CHROMA HORIZON")
    print("=" * 70)

    # 1. Obter lista de atividades do dispositivo ou fallback
    activities = []
    try:
        cmd = f'adb -s {DEVICE_ID} shell "cmd package query-activities --brief -a android.intent.action.MAIN -c android.intent.category.LAUNCHER"'
        res = subprocess.check_output(cmd, shell=True, stderr=subprocess.DEVNULL, timeout=4).decode('utf-8')
        for line in res.splitlines():
            line = line.strip()
            if '/' in line and not line.startswith('priority') and not line.startswith('Activity'):
                activities.append(line)
        if activities:
            print(f"[*] Conectado ao Moto G35: {len(activities)} atividades de launcher encontradas!")
    except Exception as e:
        print(f"[!] Consulta via ADB indisponível ({e}). Ativando fallback de leitura...")

    # Fallback: ler atividades do appfilter.xml atual caso ADB esteja offline
    if not activities:
        fallback_candidates = [
            SRC_DIR / "appfilter.xml",
            WORK_DIR / "res" / "xml" / "appfilter.xml",
            WORK_DIR / "assets" / "appfilter.xml"
        ]
        import re
        for fb_path in fallback_candidates:
            if fb_path.exists():
                print(f"[*] Carregando atividades prévias do fallback: {fb_path}")
                try:
                    with open(fb_path, 'r', encoding='utf-8') as f:
                        fb_content = f.read()
                    matches = re.findall(r'ComponentInfo\{([^}]+)\}', fb_content)
                    seen_acts = set()
                    for m in matches:
                        if '/' in m and m not in seen_acts:
                            seen_acts.add(m)
                            activities.append(m)
                    if activities:
                        print(f"[*] Fallback bem-sucedido: {len(activities)} atividades recuperadas de {fb_path.name}!")
                        break
                except Exception as fb_err:
                    print(f"[!] Erro ao ler fallback {fb_path}: {fb_err}")

    if not activities:
        print("[!] Erro fatal: Nenhuma atividade encontrada (ADB offline e nenhum appfilter.xml de fallback).")
        sys.exit(1)

    # Garantir inclusão das atividades extras registradas (v2.1.0+)
    existing_acts = set(activities)
    for extra_act in EXTRA_LAUNCHER_ACTIVITIES:
        if extra_act not in existing_acts:
            activities.append(extra_act)
            existing_acts.add(extra_act)

    # 2. Limpar e criar diretórios de trabalho
    if WORK_DIR.exists():
        shutil.rmtree(WORK_DIR)
    
    svg_dir = WORK_DIR / "svg"
    res_dir = WORK_DIR / "res"
    drawable_dir = res_dir / "drawable-nodpi"
    xml_dir = res_dir / "xml"
    assets_dir = WORK_DIR / "assets"

    for d in [svg_dir, drawable_dir, xml_dir, assets_dir]:
        d.mkdir(parents=True, exist_ok=True)

    # 3. Gerar arquivos SVG
    print(f"[*] Sintetizando {len(SVGS)} vetores SVG Outline Chroma...")
    for name, content in SVGS.items():
        svg_file = svg_dir / f"{name}.svg"
        with open(svg_file, "w", encoding="utf-8") as f:
            f.write(content.strip())

    # 4. Converter SVG para PNG (192x192 xxxhdpi)
    print("[*] Convertendo SVGs para PNGs de alta densidade (192x192)...")
    for svg_file in svg_dir.glob("*.svg"):
        png_file = drawable_dir / f"{svg_file.stem}.png"
        subprocess.check_call([
            "rsvg-convert", "-w", "192", "-h", "192",
            str(svg_file), "-o", str(png_file)
        ])

    # 5. Criar appfilter.xml e drawable.xml
    print(f"[*] Mapeando {len(activities)} componentes em appfilter.xml e drawable.xml...")
    
    appfilter_lines = [
        '<?xml version="1.0" encoding="utf-8"?>',
        '<resources>',
        '    <!-- Sem iconback/iconmask agressivos: apps não mapeados mantêm os ícones originais do sistema -->',
        ''
    ]

    drawable_lines = [
        '<?xml version="1.0" encoding="utf-8"?>',
        '<resources>',
        '    <version>1</version>',
        '    <category title="Outline Chroma Horizon" />'
    ]

    # Adicionar todos os drawables ao drawable.xml
    for draw_name in sorted(SVGS.keys()):
        drawable_lines.append(f'    <item drawable="{draw_name}" />')
    drawable_lines.append('</resources>')

    # Mapear cada atividade
    mapped_count = 0
    seen_components = set()

    for act in activities:
        pkg, cls = act.split('/')
        drawable = classify_app(pkg, cls)

        # Mapeamento 1: exato como retornado pelo cmd package
        comp1 = f"ComponentInfo{{{act}}}"
        if comp1 not in seen_components:
            appfilter_lines.append(f'    <item component="{comp1}" drawable="{drawable}" />')
            seen_components.add(comp1)
            mapped_count += 1

        # Mapeamento 2: se a classe for relativa (.MainActivity), adicionar com o pacote completo
        if cls.startswith('.'):
            full_cls = pkg + cls
            comp2 = f"ComponentInfo{{{pkg}/{full_cls}}}"
            if comp2 not in seen_components:
                appfilter_lines.append(f'    <item component="{comp2}" drawable="{drawable}" />')
                seen_components.add(comp2)

        # Mapeamento 3: por nome de pacote sozinho (suporte Niagara / Lawnchair)
        comp3 = f"ComponentInfo{{{pkg}}}"
        if comp3 not in seen_components:
            appfilter_lines.append(f'    <item component="{comp3}" drawable="{drawable}" />')
            seen_components.add(comp3)

    appfilter_lines.append('</resources>')

    appfilter_content = "\n".join(appfilter_lines)
    drawable_content = "\n".join(drawable_lines)

    # Gravar em res/xml e copiar para assets/ e src/ (dupla compatibilidade universal e persistência)
    with open(xml_dir / "appfilter.xml", "w", encoding="utf-8") as f:
        f.write(appfilter_content)
    with open(xml_dir / "drawable.xml", "w", encoding="utf-8") as f:
        f.write(drawable_content)

    with open(assets_dir / "appfilter.xml", "w", encoding="utf-8") as f:
        f.write(appfilter_content)
    with open(assets_dir / "drawable.xml", "w", encoding="utf-8") as f:
        f.write(drawable_content)

    with open(SRC_DIR / "appfilter.xml", "w", encoding="utf-8") as f:
        f.write(appfilter_content)

    # 6. AndroidManifest.xml
    manifest_content = '''<?xml version="1.0" encoding="utf-8"?>
<manifest xmlns:android="http://schemas.android.com/apk/res/android"
    package="com.horizon.outlinechroma"
    android:versionCode="4"
    android:versionName="2.2.0">

    <uses-sdk android:minSdkVersion="26" android:targetSdkVersion="34" />

    <application
        android:label="Outline Chroma Horizon"
        android:icon="@drawable/ic_generic_app"
        android:hasCode="false">

        <activity
            android:name=".MainActivity"
            android:exported="true"
            android:label="Outline Chroma Horizon">
            <intent-filter>
                <action android:name="android.intent.action.MAIN" />
                <action android:name="org.adw.launcher.THEMES" />
                <action android:name="com.novalauncher.THEME" />
                <action android:name="com.anddoes.launcher.THEME" />
                <action android:name="com.teslacoilsw.launcher.THEME" />
                <action android:name="com.fede.launcher.THEME_ICONPACK" />
                <category android:name="android.intent.category.DEFAULT" />
                <category android:name="com.anddoes.launcher.THEME" />
                <category android:name="com.novalauncher.category.CUSTOM_ICON_PICKER" />
            </intent-filter>
        </activity>
    </application>
</manifest>'''

    with open(WORK_DIR / "AndroidManifest.xml", "w", encoding="utf-8") as f:
        f.write(manifest_content.strip())

    # 7. Compilar recursos com AAPT2
    print("[*] Compilando recursos com AAPT2 compile...")
    compiled_res = WORK_DIR / "compiled_res.zip"
    subprocess.check_call([
        str(AAPT2_BIN), "compile", "--dir", str(res_dir), "-o", str(compiled_res)
    ])

    print("[*] Linkando APK final com AAPT2 link...")
    unsigned_apk = WORK_DIR / "unsigned.apk"
    subprocess.check_call([
        str(AAPT2_BIN), "link",
        "-o", str(unsigned_apk),
        "-I", str(ANDROID_JAR),
        "--manifest", str(WORK_DIR / "AndroidManifest.xml"),
        "-A", str(assets_dir),
        str(compiled_res)
    ])

    # 8. Assinar APK com apksigner (Keystore Permanente)
    keystore = Path(os.environ.get("KEYSTORE_PATH", "keystore.jks"))
    if not keystore.exists():
        print("[*] Gerando keystore RSA permanente...")
        subprocess.check_call([
            "keytool", "-genkeypair",
            "-keystore", str(keystore),
            "-alias", "horizon",
            "-keyalg", "RSA",
            "-keysize", "2048",
            "-validity", "10000",
            "-storepass", "CHANGE_ME_VIA_ENV",
            "-keypass", "CHANGE_ME_VIA_ENV",
            "-dname", "CN=OutlineChroma, O=OpenSource, C=BR"
        ], stderr=subprocess.DEVNULL)

    print("[*] Alinhando APK com zipalign (-p -f 4)...")
    aligned_apk = WORK_DIR / "aligned.apk"
    subprocess.check_call([
        str(ZIPALIGN_BIN), "-p", "-f", "4",
        str(unsigned_apk), str(aligned_apk)
    ])

    print("[*] Assinando pacote APK com apksigner...")
    subprocess.check_call([
        str(APKSIGNER_BIN), "sign",
        "--ks", str(keystore),
        "--ks-key-alias", os.environ.get("KEYSTORE_ALIAS", "release"),
        "--ks-pass", f"pass:{os.environ.get('KEYSTORE_PASS', '')}",
        "--key-pass", f"pass:{os.environ.get('KEY_PASS', os.environ.get('KEYSTORE_PASS', ''))}",
        "--out", str(APK_FINAL),
        str(aligned_apk)
    ])

    shutil.copy2(APK_FINAL, APK_ROOT_MIRROR)
    print(f"[*] Espelho atualizado em: {APK_ROOT_MIRROR}")

    apk_size = os.path.getsize(APK_FINAL)
    print("=" * 70)
    print(f"[+] SUCESSO! APK GERADO COM {len(seen_components)} ENTRADAS DE COMPONENTES!")
    print(f"[+] Ficheiro: {APK_FINAL} ({apk_size / 1024:.1f} KB)")
    print("=" * 70)


if __name__ == "__main__":
    main()
