"""
PROJETO APÓCRIFO - NOVOS ÍCONES VETORIAIS SVG (OUTLINE CHROMA HORIZON)
Artista: @artist
Acentos: Coral (#E05555) | Linhas: Cinza (#6E7075) | Grid: 192x192
"""

STROKE = "#6E7075"
ACCENT = "#E05555"

NEW_SVGS = {
    # 1. Governo & Cidadania
    "ic_etitulo": f'''<svg xmlns="http://www.w3.org/2000/svg" width="192" height="192" viewBox="0 0 192 192">
  <rect x="42" y="32" width="108" height="128" rx="16" fill="none" stroke="{STROKE}" stroke-width="10"/>
  <line x1="64" y1="62" x2="128" y2="62" stroke="{STROKE}" stroke-width="8" stroke-linecap="round"/>
  <line x1="64" y1="84" x2="108" y2="84" stroke="{STROKE}" stroke-width="8" stroke-linecap="round"/>
  <path d="M68 118 L86 136 L132 90" fill="none" stroke="{ACCENT}" stroke-width="12" stroke-linecap="round" stroke-linejoin="round"/>
</svg>''',

    "ic_meuinss": f'''<svg xmlns="http://www.w3.org/2000/svg" width="192" height="192" viewBox="0 0 192 192">
  <path d="M38 136 C38 78 72 44 96 44 C120 44 154 78 154 136" fill="none" stroke="{STROKE}" stroke-width="10" stroke-linecap="round"/>
  <circle cx="96" cy="116" r="28" fill="{ACCENT}"/>
  <line x1="96" y1="64" x2="96" y2="76" stroke="{STROKE}" stroke-width="8" stroke-linecap="round"/>
  <line x1="62" y1="78" x2="72" y2="88" stroke="{STROKE}" stroke-width="8" stroke-linecap="round"/>
  <line x1="130" y1="78" x2="120" y2="88" stroke="{STROKE}" stroke-width="8" stroke-linecap="round"/>
  <line x1="40" y1="148" x2="152" y2="148" stroke="{STROKE}" stroke-width="10" stroke-linecap="round"/>
</svg>''',

    "ic_carteiradigital": f'''<svg xmlns="http://www.w3.org/2000/svg" width="192" height="192" viewBox="0 0 192 192">
  <rect x="42" y="34" width="108" height="124" rx="14" fill="none" stroke="{STROKE}" stroke-width="10"/>
  <polygon points="112,34 134,34 134,80 123,68 112,80" fill="{ACCENT}"/>
  <circle cx="86" cy="110" r="22" fill="none" stroke="{STROKE}" stroke-width="8"/>
  <circle cx="86" cy="110" r="8" fill="{ACCENT}"/>
  <line x1="86" y1="82" x2="86" y2="88" stroke="{STROKE}" stroke-width="8" stroke-linecap="round"/>
  <line x1="86" y1="132" x2="86" y2="138" stroke="{STROKE}" stroke-width="8" stroke-linecap="round"/>
  <line x1="58" y1="110" x2="64" y2="110" stroke="{STROKE}" stroke-width="8" stroke-linecap="round"/>
  <line x1="108" y1="110" x2="114" y2="110" stroke="{STROKE}" stroke-width="8" stroke-linecap="round"/>
</svg>''',

    "ic_meugov": f'''<svg xmlns="http://www.w3.org/2000/svg" width="192" height="192" viewBox="0 0 192 192">
  <circle cx="96" cy="78" r="32" fill="none" stroke="{STROKE}" stroke-width="10"/>
  <path d="M128 78 V124 C128 144 112 154 92 154 C74 154 62 144 62 134" fill="none" stroke="{STROKE}" stroke-width="10" stroke-linecap="round"/>
  <polygon points="96,44 102,58 116,58 105,68 109,82 96,72 83,82 87,68 76,58 90,58" fill="{ACCENT}"/>
</svg>''',

    "ic_identidadenacional": f'''<svg xmlns="http://www.w3.org/2000/svg" width="192" height="192" viewBox="0 0 192 192">
  <rect x="32" y="44" width="128" height="104" rx="16" fill="none" stroke="{STROKE}" stroke-width="10"/>
  <rect x="52" y="66" width="30" height="24" rx="4" fill="{ACCENT}"/>
  <line x1="52" y1="78" x2="82" y2="78" stroke="#FFFFFF" stroke-width="3"/>
  <line x1="67" y1="66" x2="67" y2="90" stroke="#FFFFFF" stroke-width="3"/>
  <circle cx="122" cy="74" r="14" fill="none" stroke="{STROKE}" stroke-width="8"/>
  <path d="M106 108 C106 96 114 92 122 92 C130 92 138 96 138 108" fill="none" stroke="{STROKE}" stroke-width="8" stroke-linecap="round"/>
  <line x1="52" y1="116" x2="90" y2="116" stroke="{STROKE}" stroke-width="8" stroke-linecap="round"/>
  <line x1="52" y1="130" x2="128" y2="130" stroke="{STROKE}" stroke-width="6" stroke-linecap="round"/>
</svg>''',

    "ic_saladofuturo": f'''<svg xmlns="http://www.w3.org/2000/svg" width="192" height="192" viewBox="0 0 192 192">
  <polygon points="96,38 152,60 96,82 40,60" fill="{ACCENT}" stroke="{STROKE}" stroke-width="8" stroke-linejoin="round"/>
  <path d="M68 76 V102 C68 116 80 126 96 126 C112 126 124 116 124 102 V76" fill="none" stroke="{STROKE}" stroke-width="8" stroke-linecap="round"/>
  <path d="M142 66 V112 L146 116" fill="none" stroke="{STROKE}" stroke-width="6" stroke-linecap="round"/>
  <path d="M44 148 Q96 132 96 156 Q96 132 148 148" fill="none" stroke="{STROKE}" stroke-width="8" stroke-linecap="round"/>
</svg>''',

    # 2. Fintech & Pagamentos
    "ic_recargapay": f'''<svg xmlns="http://www.w3.org/2000/svg" width="192" height="192" viewBox="0 0 192 192">
  <path d="M96 32 A64 64 0 1 0 160 96" fill="none" stroke="{STROKE}" stroke-width="10" stroke-linecap="round"/>
  <polygon points="96,20 96,44 112,32" fill="{STROKE}"/>
  <polygon points="98,64 78,102 96,102 92,132 118,92 100,92" fill="{ACCENT}"/>
</svg>''',

    "ic_koin": f'''<svg xmlns="http://www.w3.org/2000/svg" width="192" height="192" viewBox="0 0 192 192">
  <circle cx="136" cy="62" r="18" fill="{ACCENT}"/>
  <line x1="62" y1="44" x2="62" y2="148" stroke="{STROKE}" stroke-width="12" stroke-linecap="round"/>
  <line x1="124" y1="62" x2="62" y2="104" stroke="{STROKE}" stroke-width="10" stroke-linecap="round"/>
  <line x1="84" y1="90" x2="134" y2="148" stroke="{STROKE}" stroke-width="10" stroke-linecap="round"/>
</svg>''',

    "ic_meutudo": f'''<svg xmlns="http://www.w3.org/2000/svg" width="192" height="192" viewBox="0 0 192 192">
  <path d="M52 136 V90 C52 74 64 64 78 64 C92 64 96 76 96 86 C96 76 100 64 114 64 C128 64 140 74 140 90 V136" fill="none" stroke="{STROKE}" stroke-width="10" stroke-linecap="round"/>
  <path d="M96 112 C96 112 80 96 72 104 C64 112 76 126 96 142 C116 126 128 112 120 104 C112 96 96 112 96 112 Z" fill="{ACCENT}"/>
</svg>''',

    "ic_facio": f'''<svg xmlns="http://www.w3.org/2000/svg" width="192" height="192" viewBox="0 0 192 192">
  <path d="M58 148 V44 H134" fill="none" stroke="{STROKE}" stroke-width="12" stroke-linecap="round"/>
  <line x1="58" y1="92" x2="114" y2="92" stroke="{STROKE}" stroke-width="10" stroke-linecap="round"/>
  <path d="M106 148 L142 112 M142 112 H114 M142 112 V140" fill="none" stroke="{ACCENT}" stroke-width="10" stroke-linecap="round" stroke-linejoin="round"/>
</svg>''',

    "ic_maiscard": f'''<svg xmlns="http://www.w3.org/2000/svg" width="192" height="192" viewBox="0 0 192 192">
  <rect x="34" y="52" width="124" height="88" rx="16" fill="none" stroke="{STROKE}" stroke-width="10"/>
  <line x1="34" y1="80" x2="158" y2="80" stroke="{STROKE}" stroke-width="10"/>
  <circle cx="132" cy="120" r="24" fill="{ACCENT}"/>
  <line x1="132" y1="108" x2="132" y2="132" stroke="#FFFFFF" stroke-width="6" stroke-linecap="round"/>
  <line x1="120" y1="120" x2="144" y2="120" stroke="#FFFFFF" stroke-width="6" stroke-linecap="round"/>
</svg>''',

    "ic_infinitepay": f'''<svg xmlns="http://www.w3.org/2000/svg" width="192" height="192" viewBox="0 0 192 192">
  <path d="M68 68 C48 68 36 80 36 96 C36 112 48 124 68 124 C90 124 102 96 124 96 C144 96 156 108 156 124 C156 140 144 152 124 152 C102 152 90 124 68 124" fill="none" stroke="{STROKE}" stroke-width="10" stroke-linecap="round"/>
  <circle cx="124" cy="96" r="16" fill="{ACCENT}"/>
</svg>''',

    # 3. Motorola & Utilitários
    "ic_moto_help": f'''<svg xmlns="http://www.w3.org/2000/svg" width="192" height="192" viewBox="0 0 192 192">
  <rect x="52" y="32" width="88" height="128" rx="20" fill="none" stroke="{STROKE}" stroke-width="10"/>
  <circle cx="96" cy="138" r="6" fill="{STROKE}"/>
  <circle cx="96" cy="46" r="4" fill="{STROKE}"/>
  <path d="M84 76 C84 66 90 60 98 60 C106 60 112 66 112 74 C112 84 98 88 98 98" fill="none" stroke="{ACCENT}" stroke-width="8" stroke-linecap="round"/>
  <circle cx="98" cy="114" r="5" fill="{ACCENT}"/>
</svg>''',

    "ic_moto_genie": f'''<svg xmlns="http://www.w3.org/2000/svg" width="192" height="192" viewBox="0 0 192 192">
  <path d="M52 136 H120 C140 136 152 122 152 108 C152 96 142 88 128 88 H120 C120 72 106 66 92 66 C74 66 62 80 62 96 L40 106 C34 108 34 116 40 120 L52 124 Z" fill="none" stroke="{STROKE}" stroke-width="9" stroke-linejoin="round"/>
  <line x1="68" y1="148" x2="108" y2="148" stroke="{STROKE}" stroke-width="9" stroke-linecap="round"/>
  <polygon points="152,66 156,76 166,80 156,84 152,94 148,84 138,80 148,76" fill="{ACCENT}"/>
</svg>''',

    "ic_moto_spaces": f'''<svg xmlns="http://www.w3.org/2000/svg" width="192" height="192" viewBox="0 0 192 192">
  <rect x="34" y="44" width="94" height="66" rx="10" fill="none" stroke="{STROKE}" stroke-width="9"/>
  <line x1="81" y1="110" x2="81" y2="128" stroke="{STROKE}" stroke-width="9"/>
  <line x1="60" y1="128" x2="102" y2="128" stroke="{STROKE}" stroke-width="9" stroke-linecap="round"/>
  <rect x="112" y="80" width="46" height="74" rx="10" fill="none" stroke="{STROKE}" stroke-width="9"/>
  <circle cx="135" cy="138" r="4" fill="{ACCENT}"/>
  <path d="M96 66 C106 66 114 74 114 84" fill="none" stroke="{ACCENT}" stroke-width="6" stroke-linecap="round"/>
  <path d="M90 56 C110 56 124 70 124 90" fill="none" stroke="{ACCENT}" stroke-width="6" stroke-linecap="round"/>
</svg>''',

    "ic_moto_notifications": f'''<svg xmlns="http://www.w3.org/2000/svg" width="192" height="192" viewBox="0 0 192 192">
  <path d="M96 40 C74 40 60 58 60 88 V118 L46 132 H146 L132 118 V88 C132 58 118 40 96 40 Z" fill="none" stroke="{STROKE}" stroke-width="10" stroke-linejoin="round"/>
  <circle cx="96" cy="148" r="14" fill="{ACCENT}"/>
  <path d="M78 88 Q88 100 96 88 Q104 100 114 88" fill="none" stroke="{ACCENT}" stroke-width="6" stroke-linecap="round"/>
</svg>''',

    "ic_moto_connect": f'''<svg xmlns="http://www.w3.org/2000/svg" width="192" height="192" viewBox="0 0 192 192">
  <circle cx="96" cy="96" r="62" fill="none" stroke="{STROKE}" stroke-width="10"/>
  <line x1="34" y1="96" x2="158" y2="96" stroke="{STROKE}" stroke-width="8"/>
  <ellipse cx="96" cy="96" rx="34" ry="62" fill="none" stroke="{STROKE}" stroke-width="8"/>
  <rect x="108" y="108" width="44" height="48" rx="8" fill="{ACCENT}" stroke="{STROKE}" stroke-width="6"/>
  <line x1="120" y1="120" x2="140" y2="120" stroke="#FFFFFF" stroke-width="4" stroke-linecap="round"/>
  <line x1="120" y1="132" x2="140" y2="132" stroke="#FFFFFF" stroke-width="4" stroke-linecap="round"/>
</svg>''',

    "ic_ept_marica": f'''<svg xmlns="http://www.w3.org/2000/svg" width="192" height="192" viewBox="0 0 192 192">
  <rect x="44" y="44" width="104" height="96" rx="20" fill="none" stroke="{STROKE}" stroke-width="10"/>
  <rect x="56" y="58" width="80" height="34" rx="8" fill="{ACCENT}" opacity="0.85"/>
  <circle cx="68" cy="116" r="10" fill="{ACCENT}"/>
  <circle cx="124" cy="116" r="10" fill="{ACCENT}"/>
  <line x1="88" y1="116" x2="104" y2="116" stroke="{STROKE}" stroke-width="8" stroke-linecap="round"/>
  <line x1="58" y1="140" x2="58" y2="156" stroke="{STROKE}" stroke-width="10" stroke-linecap="round"/>
  <line x1="134" y1="140" x2="134" y2="156" stroke="{STROKE}" stroke-width="10" stroke-linecap="round"/>
</svg>''',

    "ic_econdos": f'''<svg xmlns="http://www.w3.org/2000/svg" width="192" height="192" viewBox="0 0 192 192">
  <rect x="42" y="64" width="46" height="88" rx="6" fill="none" stroke="{STROKE}" stroke-width="9"/>
  <rect x="94" y="40" width="56" height="112" rx="6" fill="none" stroke="{STROKE}" stroke-width="9"/>
  <rect x="108" y="54" width="12" height="12" rx="2" fill="{ACCENT}"/>
  <rect x="126" y="54" width="12" height="12" rx="2" fill="{ACCENT}"/>
  <rect x="108" y="74" width="12" height="12" rx="2" fill="{ACCENT}"/>
  <rect x="126" y="74" width="12" height="12" rx="2" fill="{ACCENT}"/>
  <rect x="56" y="80" width="10" height="10" rx="2" fill="{STROKE}"/>
  <rect x="56" y="100" width="10" height="10" rx="2" fill="{STROKE}"/>
  <line x1="32" y1="152" x2="160" y2="152" stroke="{STROKE}" stroke-width="9" stroke-linecap="round"/>
</svg>''',

    "ic_ampla": f'''<svg xmlns="http://www.w3.org/2000/svg" width="192" height="192" viewBox="0 0 192 192">
  <line x1="96" y1="62" x2="96" y2="152" stroke="{STROKE}" stroke-width="10" stroke-linecap="round"/>
  <polygon points="96,68 64,152 128,152" fill="none" stroke="{STROKE}" stroke-width="8" stroke-linejoin="round"/>
  <line x1="76" y1="120" x2="116" y2="120" stroke="{STROKE}" stroke-width="8"/>
  <circle cx="96" cy="50" r="12" fill="{ACCENT}"/>
  <path d="M72 40 C80 30 112 30 120 40" fill="none" stroke="{ACCENT}" stroke-width="6" stroke-linecap="round"/>
  <path d="M58 26 C76 10 116 10 134 26" fill="none" stroke="{STROKE}" stroke-width="6" stroke-linecap="round"/>
</svg>''',

    "ic_eleve_telecom": f'''<svg xmlns="http://www.w3.org/2000/svg" width="192" height="192" viewBox="0 0 192 192">
  <path d="M44 148 L148 44" stroke="{STROKE}" stroke-width="12" stroke-linecap="round"/>
  <polygon points="96,44 148,44 148,96" fill="{ACCENT}" stroke="{STROKE}" stroke-width="6" stroke-linejoin="round"/>
  <circle cx="64" cy="128" r="10" fill="{ACCENT}"/>
  <circle cx="96" cy="96" r="8" fill="{ACCENT}"/>
  <circle cx="128" cy="64" r="6" fill="{ACCENT}"/>
</svg>''',

    "ic_fluke": f'''<svg xmlns="http://www.w3.org/2000/svg" width="192" height="192" viewBox="0 0 192 192">
  <path d="M54 36 H114 L142 64 V156 H54 Z" fill="none" stroke="{STROKE}" stroke-width="10" stroke-linejoin="round"/>
  <polygon points="102,68 84,106 100,106 94,136 118,98 104,98" fill="{ACCENT}"/>
</svg>''',

    # 4. IA & Modelos de Linguagem
    "ic_gemini": f'''<svg xmlns="http://www.w3.org/2000/svg" width="192" height="192" viewBox="0 0 192 192">
  <path d="M96 28 C96 66 126 96 164 96 C126 96 96 126 96 164 C96 126 66 96 28 96 C66 96 96 66 96 28 Z" fill="{ACCENT}" stroke="{STROKE}" stroke-width="8" stroke-linejoin="round"/>
  <circle cx="96" cy="96" r="12" fill="#FFFFFF"/>
</svg>''',

    "ic_assistant": f'''<svg xmlns="http://www.w3.org/2000/svg" width="192" height="192" viewBox="0 0 192 192">
  <circle cx="48" cy="96" r="14" fill="{ACCENT}"/>
  <circle cx="82" cy="74" r="22" fill="none" stroke="{STROKE}" stroke-width="10"/>
  <circle cx="122" cy="116" r="18" fill="none" stroke="{STROKE}" stroke-width="9"/>
  <circle cx="150" cy="84" r="10" fill="{ACCENT}"/>
</svg>''',

    "ic_notebooklm": f'''<svg xmlns="http://www.w3.org/2000/svg" width="192" height="192" viewBox="0 0 192 192">
  <rect x="52" y="36" width="98" height="124" rx="14" fill="none" stroke="{STROKE}" stroke-width="10"/>
  <line x1="42" y1="56" x2="62" y2="56" stroke="{STROKE}" stroke-width="8" stroke-linecap="round"/>
  <line x1="42" y1="84" x2="62" y2="84" stroke="{STROKE}" stroke-width="8" stroke-linecap="round"/>
  <line x1="42" y1="112" x2="62" y2="112" stroke="{STROKE}" stroke-width="8" stroke-linecap="round"/>
  <line x1="42" y1="140" x2="62" y2="140" stroke="{STROKE}" stroke-width="8" stroke-linecap="round"/>
  <polygon points="106,66 110,80 124,84 110,88 106,102 102,88 88,84 102,80" fill="{ACCENT}"/>
  <line x1="78" y1="126" x2="124" y2="126" stroke="{STROKE}" stroke-width="8" stroke-linecap="round"/>
</svg>''',

    "ic_google_labs": f'''<svg xmlns="http://www.w3.org/2000/svg" width="192" height="192" viewBox="0 0 192 192">
  <path d="M84 36 H108 M96 36 V76 L138 142 C144 150 138 160 128 160 H64 C54 160 48 150 54 142 L96 76" fill="none" stroke="{STROKE}" stroke-width="10" stroke-linecap="round" stroke-linejoin="round"/>
  <polygon points="68,146 124,146 108,120 84,120" fill="{ACCENT}"/>
  <circle cx="96" cy="104" r="8" fill="{ACCENT}"/>
  <circle cx="112" cy="92" r="5" fill="{ACCENT}"/>
</svg>''',

    "ic_google_whisk": f'''<svg xmlns="http://www.w3.org/2000/svg" width="192" height="192" viewBox="0 0 192 192">
  <circle cx="96" cy="96" r="62" fill="none" stroke="{STROKE}" stroke-width="10"/>
  <path d="M96 46 C70 46 54 68 54 96 C54 124 70 146 96 146" fill="none" stroke="{STROKE}" stroke-width="8" stroke-linecap="round"/>
  <path d="M96 58 C116 58 128 74 128 96 C128 118 116 134 96 134" fill="none" stroke="{ACCENT}" stroke-width="8" stroke-linecap="round"/>
  <circle cx="96" cy="96" r="14" fill="{ACCENT}"/>
</svg>''',

    "ic_llmproxy": f'''<svg xmlns="http://www.w3.org/2000/svg" width="192" height="192" viewBox="0 0 192 192">
  <rect x="40" y="40" width="112" height="42" rx="8" fill="none" stroke="{STROKE}" stroke-width="9"/>
  <rect x="40" y="110" width="112" height="42" rx="8" fill="none" stroke="{STROKE}" stroke-width="9"/>
  <circle cx="62" cy="61" r="6" fill="{ACCENT}"/>
  <circle cx="82" cy="61" r="6" fill="{STROKE}"/>
  <circle cx="62" cy="131" r="6" fill="{ACCENT}"/>
  <circle cx="82" cy="131" r="6" fill="{STROKE}"/>
  <line x1="96" y1="82" x2="96" y2="110" stroke="{ACCENT}" stroke-width="8" stroke-linecap="round"/>
  <polygon points="96,90 86,102 106,102" fill="{ACCENT}"/>
</svg>''',

    "ic_aifriend": f'''<svg xmlns="http://www.w3.org/2000/svg" width="192" height="192" viewBox="0 0 192 192">
  <rect x="46" y="66" width="100" height="84" rx="20" fill="none" stroke="{STROKE}" stroke-width="10"/>
  <line x1="96" y1="42" x2="96" y2="66" stroke="{STROKE}" stroke-width="8"/>
  <circle cx="96" cy="38" r="8" fill="{ACCENT}"/>
  <circle cx="76" cy="102" r="10" fill="{ACCENT}"/>
  <circle cx="116" cy="102" r="10" fill="{ACCENT}"/>
  <path d="M82 128 Q96 138 110 128" fill="none" stroke="{STROKE}" stroke-width="8" stroke-linecap="round"/>
</svg>''',

    # 5. Jogos & Controles
    "ic_eightbitdo": f'''<svg xmlns="http://www.w3.org/2000/svg" width="192" height="192" viewBox="0 0 192 192">
  <rect x="34" y="58" width="124" height="76" rx="24" fill="none" stroke="{STROKE}" stroke-width="10"/>
  <line x1="68" y1="84" x2="68" y2="108" stroke="{STROKE}" stroke-width="8" stroke-linecap="round"/>
  <line x1="56" y1="96" x2="80" y2="96" stroke="{STROKE}" stroke-width="8" stroke-linecap="round"/>
  <circle cx="120" cy="102" r="7" fill="{ACCENT}"/>
  <circle cx="136" cy="90" r="7" fill="{ACCENT}"/>
  <line x1="90" y1="108" x2="102" y2="108" stroke="{STROKE}" stroke-width="4" stroke-linecap="round"/>
</svg>''',

    "ic_moto_game": f'''<svg xmlns="http://www.w3.org/2000/svg" width="192" height="192" viewBox="0 0 192 192">
  <path d="M52 64 C36 84 32 132 48 144 C60 152 74 138 86 116 H106 C118 138 132 152 144 144 C160 132 156 84 140 64 C124 56 68 56 52 64 Z" fill="none" stroke="{STROKE}" stroke-width="10" stroke-linejoin="round"/>
  <polygon points="96,56 86,88 106,88" fill="{ACCENT}"/>
  <circle cx="70" cy="96" r="8" fill="{ACCENT}"/>
  <circle cx="122" cy="96" r="8" fill="{ACCENT}"/>
</svg>''',

    "ic_better_xcloud": f'''<svg xmlns="http://www.w3.org/2000/svg" width="192" height="192" viewBox="0 0 192 192">
  <path d="M64 142 H136 C152 142 164 130 164 114 C164 100 154 88 140 88 C138 68 120 54 100 54 C82 54 68 66 64 82 C50 84 40 96 40 110 C40 128 50 142 64 142 Z" fill="none" stroke="{STROKE}" stroke-width="10" stroke-linejoin="round"/>
  <line x1="84" y1="90" x2="116" y2="122" stroke="{ACCENT}" stroke-width="10" stroke-linecap="round"/>
  <line x1="116" y1="90" x2="84" y2="122" stroke="{ACCENT}" stroke-width="10" stroke-linecap="round"/>
</svg>''',

    "ic_nebula": f'''<svg xmlns="http://www.w3.org/2000/svg" width="192" height="192" viewBox="0 0 192 192">
  <path d="M34 82 L42 118 C44 126 52 132 62 132 H82 L90 112 H102 L110 132 H130 C140 132 148 126 150 118 L158 82 H34 Z" fill="none" stroke="{STROKE}" stroke-width="10" stroke-linejoin="round"/>
  <line x1="38" y1="82" x2="154" y2="82" stroke="{STROKE}" stroke-width="10" stroke-linecap="round"/>
  <circle cx="68" cy="106" r="12" fill="{ACCENT}"/>
  <circle cx="124" cy="106" r="12" fill="{ACCENT}"/>
</svg>''',

    "ic_pearlabyss": f'''<svg xmlns="http://www.w3.org/2000/svg" width="192" height="192" viewBox="0 0 192 192">
  <circle cx="96" cy="42" r="14" fill="{ACCENT}"/>
  <path d="M52 82 C52 66 70 56 96 56 C122 56 140 66 140 82 V122 C140 146 118 156 96 156 C74 156 52 146 52 122 Z" fill="none" stroke="{STROKE}" stroke-width="10" stroke-linejoin="round"/>
  <line x1="72" y1="96" x2="120" y2="96" stroke="{STROKE}" stroke-width="10" stroke-linecap="round"/>
  <line x1="96" y1="96" x2="96" y2="136" stroke="{STROKE}" stroke-width="10" stroke-linecap="round"/>
</svg>''',

    "ic_mtisland": f'''<svg xmlns="http://www.w3.org/2000/svg" width="192" height="192" viewBox="0 0 192 192">
  <polygon points="40,146 82,78 112,126 132,96 156,146" fill="none" stroke="{STROKE}" stroke-width="10" stroke-linejoin="round"/>
  <path d="M82 78 L96 46 L108 72" fill="{ACCENT}"/>
  <line x1="32" y1="152" x2="160" y2="152" stroke="{STROKE}" stroke-width="10" stroke-linecap="round"/>
  <circle cx="132" cy="62" r="12" fill="{ACCENT}"/>
</svg>''',

    # 6. Launchers & Customização
    "ic_niagara": f'''<svg xmlns="http://www.w3.org/2000/svg" width="192" height="192" viewBox="0 0 192 192">
  <path d="M60 148 V44 L132 148 V44" fill="none" stroke="{STROKE}" stroke-width="12" stroke-linecap="round" stroke-linejoin="round"/>
  <circle cx="132" cy="44" r="14" fill="{ACCENT}"/>
  <path d="M60 84 C84 94 108 108 132 128" fill="none" stroke="{ACCENT}" stroke-width="8" stroke-linecap="round"/>
</svg>''',

    "ic_kwgt": f'''<svg xmlns="http://www.w3.org/2000/svg" width="192" height="192" viewBox="0 0 192 192">
  <rect x="36" y="44" width="120" height="104" rx="20" fill="none" stroke="{STROKE}" stroke-width="10"/>
  <line x1="74" y1="70" x2="74" y2="122" stroke="{STROKE}" stroke-width="10" stroke-linecap="round"/>
  <line x1="116" y1="70" x2="74" y2="96" stroke="{STROKE}" stroke-width="10" stroke-linecap="round"/>
  <line x1="88" y1="88" x2="118" y2="122" stroke="{STROKE}" stroke-width="10" stroke-linecap="round"/>
  <circle cx="136" cy="64" r="10" fill="{ACCENT}"/>
</svg>''',

    "ic_retro_iconpack": f'''<svg xmlns="http://www.w3.org/2000/svg" width="192" height="192" viewBox="0 0 192 192">
  <rect x="42" y="42" width="46" height="46" rx="12" fill="none" stroke="{STROKE}" stroke-width="8"/>
  <rect x="104" y="42" width="46" height="46" rx="12" fill="{ACCENT}"/>
  <rect x="42" y="104" width="46" height="46" rx="12" fill="{ACCENT}"/>
  <rect x="104" y="104" width="46" height="46" rx="12" fill="none" stroke="{STROKE}" stroke-width="8"/>
</svg>''',

    "ic_retro_wallpaper": f'''<svg xmlns="http://www.w3.org/2000/svg" width="192" height="192" viewBox="0 0 192 192">
  <circle cx="96" cy="88" r="44" fill="{ACCENT}"/>
  <line x1="56" y1="88" x2="136" y2="88" stroke="#FFFFFF" stroke-width="5"/>
  <line x1="64" y1="102" x2="128" y2="102" stroke="#FFFFFF" stroke-width="5"/>
  <polygon points="34,152 78,106 112,136 134,116 160,152" fill="none" stroke="{STROKE}" stroke-width="10" stroke-linejoin="round"/>
  <line x1="30" y1="154" x2="162" y2="154" stroke="{STROKE}" stroke-width="10" stroke-linecap="round"/>
</svg>''',

    "ic_minimal_widgets": f'''<svg xmlns="http://www.w3.org/2000/svg" width="192" height="192" viewBox="0 0 192 192">
  <circle cx="96" cy="84" r="46" fill="none" stroke="{STROKE}" stroke-width="10"/>
  <line x1="96" y1="58" x2="96" y2="84" stroke="{ACCENT}" stroke-width="8" stroke-linecap="round"/>
  <line x1="96" y1="84" x2="116" y2="84" stroke="{ACCENT}" stroke-width="8" stroke-linecap="round"/>
  <rect x="52" y="144" width="88" height="16" rx="8" fill="none" stroke="{STROKE}" stroke-width="6"/>
  <rect x="56" y="148" width="52" height="8" rx="4" fill="{ACCENT}"/>
</svg>''',

    "ic_nothing_icons": f'''<svg xmlns="http://www.w3.org/2000/svg" width="192" height="192" viewBox="0 0 192 192">
  <circle cx="96" cy="96" r="62" fill="none" stroke="{STROKE}" stroke-width="10" stroke-dasharray="2 18" stroke-linecap="round"/>
  <circle cx="96" cy="96" r="36" fill="none" stroke="{STROKE}" stroke-width="8"/>
  <circle cx="96" cy="96" r="14" fill="{ACCENT}"/>
  <circle cx="96" cy="48" r="6" fill="{ACCENT}"/>
</svg>''',

    # 7. Carteiras, Cripto & Autenticadores
    "ic_trustwallet": f'''<svg xmlns="http://www.w3.org/2000/svg" width="192" height="192" viewBox="0 0 192 192">
  <path d="M96 36 L144 56 V102 C144 132 122 152 96 160 C70 152 48 132 48 102 V56 Z" fill="none" stroke="{STROKE}" stroke-width="10" stroke-linejoin="round"/>
  <path d="M96 36 V160 C122 152 144 132 144 102 V56 Z" fill="{ACCENT}"/>
</svg>''',

    "ic_google_wallet": f'''<svg xmlns="http://www.w3.org/2000/svg" width="192" height="192" viewBox="0 0 192 192">
  <rect x="36" y="64" width="120" height="88" rx="18" fill="none" stroke="{STROKE}" stroke-width="10"/>
  <path d="M54 64 V48 C54 44 58 40 62 40 H130 C134 40 138 44 138 48 V64" fill="none" stroke="{STROKE}" stroke-width="8"/>
  <path d="M120 92 H156 V124 H120 C112 124 106 118 106 108 C106 98 112 92 120 92 Z" fill="{ACCENT}" stroke="{STROKE}" stroke-width="6"/>
  <circle cx="126" cy="108" r="5" fill="#FFFFFF"/>
</svg>''',

    "ic_binance": f'''<svg xmlns="http://www.w3.org/2000/svg" width="192" height="192" viewBox="0 0 192 192">
  <polygon points="96,74 118,96 96,118 74,96" fill="{ACCENT}"/>
  <polygon points="96,36 114,54 96,72 78,54" fill="none" stroke="{STROKE}" stroke-width="8" stroke-linejoin="round"/>
  <polygon points="96,120 114,138 96,156 78,138" fill="none" stroke="{STROKE}" stroke-width="8" stroke-linejoin="round"/>
  <polygon points="44,96 62,78 80,96 62,114" fill="none" stroke="{STROKE}" stroke-width="8" stroke-linejoin="round"/>
  <polygon points="148,96 130,78 112,96 130,114" fill="none" stroke="{STROKE}" stroke-width="8" stroke-linejoin="round"/>
</svg>''',

    "ic_gateio": f'''<svg xmlns="http://www.w3.org/2000/svg" width="192" height="192" viewBox="0 0 192 192">
  <circle cx="96" cy="96" r="62" fill="none" stroke="{STROKE}" stroke-width="10"/>
  <path d="M140 96 A44 44 0 1 1 96 52 H124" fill="none" stroke="{STROKE}" stroke-width="10" stroke-linecap="round"/>
  <circle cx="96" cy="96" r="18" fill="{ACCENT}"/>
</svg>''',

    "ic_aegis": f'''<svg xmlns="http://www.w3.org/2000/svg" width="192" height="192" viewBox="0 0 192 192">
  <polygon points="96,32 152,56 142,126 96,160 50,126 40,56" fill="none" stroke="{STROKE}" stroke-width="10" stroke-linejoin="round"/>
  <circle cx="96" cy="96" r="28" fill="none" stroke="{STROKE}" stroke-width="8"/>
  <path d="M96 68 A28 28 0 0 1 124 96" fill="none" stroke="{ACCENT}" stroke-width="10" stroke-linecap="round"/>
  <circle cx="96" cy="96" r="6" fill="{ACCENT}"/>
</svg>''',

    "ic_ms_authenticator": f'''<svg xmlns="http://www.w3.org/2000/svg" width="192" height="192" viewBox="0 0 192 192">
  <rect x="44" y="80" width="104" height="84" rx="18" fill="none" stroke="{STROKE}" stroke-width="10"/>
  <path d="M68 80 V56 C68 40 80 28 96 28 C112 28 124 40 124 56 V80" fill="none" stroke="{STROKE}" stroke-width="10" stroke-linecap="round"/>
  <rect x="72" y="102" width="18" height="18" rx="3" fill="{ACCENT}"/>
  <rect x="102" y="102" width="18" height="18" rx="3" fill="{STROKE}"/>
  <rect x="72" y="128" width="18" height="18" rx="3" fill="{STROKE}"/>
  <rect x="102" y="128" width="18" height="18" rx="3" fill="{ACCENT}"/>
</svg>''',

    "ic_proton_auth": f'''<svg xmlns="http://www.w3.org/2000/svg" width="192" height="192" viewBox="0 0 192 192">
  <polygon points="96,36 154,136 38,136" fill="none" stroke="{STROKE}" stroke-width="10" stroke-linejoin="round"/>
  <circle cx="96" cy="102" r="22" fill="none" stroke="{STROKE}" stroke-width="7"/>
  <path d="M96 80 A22 22 0 0 1 118 102" fill="none" stroke="{ACCENT}" stroke-width="8" stroke-linecap="round"/>
  <circle cx="96" cy="102" r="5" fill="{ACCENT}"/>
</svg>''',

    "ic_proton_pass": f'''<svg xmlns="http://www.w3.org/2000/svg" width="192" height="192" viewBox="0 0 192 192">
  <path d="M64 156 V40 H112 C134 40 148 54 148 76 C148 98 134 112 112 112 H64" fill="none" stroke="{STROKE}" stroke-width="12" stroke-linecap="round" stroke-linejoin="round"/>
  <circle cx="106" cy="76" r="16" fill="{ACCENT}"/>
  <line x1="64" y1="126" x2="88" y2="126" stroke="{STROKE}" stroke-width="10" stroke-linecap="round"/>
  <line x1="64" y1="142" x2="82" y2="142" stroke="{STROKE}" stroke-width="10" stroke-linecap="round"/>
</svg>''',

    "ic_tailscale": f'''<svg xmlns="http://www.w3.org/2000/svg" width="192" height="192" viewBox="0 0 192 192">
  <circle cx="56" cy="56" r="12" fill="{STROKE}"/>
  <circle cx="96" cy="56" r="12" fill="{STROKE}"/>
  <circle cx="136" cy="56" r="12" fill="{ACCENT}"/>
  <circle cx="56" cy="96" r="12" fill="{STROKE}"/>
  <circle cx="96" cy="96" r="14" fill="{ACCENT}"/>
  <circle cx="136" cy="96" r="12" fill="{STROKE}"/>
  <circle cx="56" cy="136" r="12" fill="{ACCENT}"/>
  <circle cx="96" cy="136" r="12" fill="{STROKE}"/>
  <circle cx="136" cy="136" r="12" fill="{STROKE}"/>
  <line x1="56" y1="56" x2="136" y2="136" stroke="{STROKE}" stroke-width="4" stroke-dasharray="6 6"/>
</svg>''',

    # 8. Rede, Telecom & Segurança
    "ic_proton_vpn": f'''<svg xmlns="http://www.w3.org/2000/svg" width="192" height="192" viewBox="0 0 192 192">
  <polygon points="96,34 156,138 36,138" fill="none" stroke="{STROKE}" stroke-width="10" stroke-linejoin="round"/>
  <polygon points="96,62 136,132 56,132" fill="{ACCENT}"/>
  <path d="M84 156 Q96 164 108 156" fill="none" stroke="{STROKE}" stroke-width="8" stroke-linecap="round"/>
</svg>''',

    "ic_vivo": f'''<svg xmlns="http://www.w3.org/2000/svg" width="192" height="192" viewBox="0 0 192 192">
  <circle cx="96" cy="50" r="18" fill="{ACCENT}"/>
  <path d="M52 88 C70 80 82 86 96 86 C110 86 122 80 140 88" fill="none" stroke="{STROKE}" stroke-width="10" stroke-linecap="round"/>
  <path d="M74 152 C74 116 84 94 96 94 C108 94 118 116 118 152" fill="none" stroke="{STROKE}" stroke-width="10" stroke-linecap="round"/>
  <circle cx="96" cy="116" r="10" fill="{ACCENT}"/>
</svg>''',

    "ic_vivo_easy": f'''<svg xmlns="http://www.w3.org/2000/svg" width="192" height="192" viewBox="0 0 192 192">
  <path d="M136 48 H68 C56 48 48 56 48 68 V124 C48 136 56 144 68 144 H136" fill="none" stroke="{STROKE}" stroke-width="11" stroke-linecap="round"/>
  <line x1="52" y1="96" x2="118" y2="96" stroke="{STROKE}" stroke-width="11" stroke-linecap="round"/>
  <polygon points="126,72 108,102 122,102 114,126 142,92 124,92" fill="{ACCENT}"/>
</svg>''',

    "ic_antigravity_remote": f'''<svg xmlns="http://www.w3.org/2000/svg" width="192" height="192" viewBox="0 0 192 192">
  <ellipse cx="96" cy="96" rx="66" ry="24" fill="none" stroke="{STROKE}" stroke-width="9" transform="rotate(-30 96 96)"/>
  <ellipse cx="96" cy="96" rx="66" ry="24" fill="none" stroke="{STROKE}" stroke-width="9" transform="rotate(30 96 96)"/>
  <circle cx="96" cy="96" r="18" fill="{ACCENT}"/>
  <circle cx="96" cy="96" r="6" fill="#FFFFFF"/>
</svg>''',

    "ic_daremote": f'''<svg xmlns="http://www.w3.org/2000/svg" width="192" height="192" viewBox="0 0 192 192">
  <rect x="42" y="34" width="108" height="124" rx="14" fill="none" stroke="{STROKE}" stroke-width="10"/>
  <circle cx="96" cy="86" r="32" fill="none" stroke="{STROKE}" stroke-width="8"/>
  <line x1="96" y1="86" x2="114" y2="72" stroke="{ACCENT}" stroke-width="6" stroke-linecap="round"/>
  <circle cx="96" cy="86" r="6" fill="{ACCENT}"/>
  <line x1="60" y1="134" x2="132" y2="134" stroke="{STROKE}" stroke-width="8" stroke-linecap="round"/>
  <circle cx="68" cy="134" r="4" fill="{ACCENT}"/>
</svg>''',

    "ic_moto_secure": f'''<svg xmlns="http://www.w3.org/2000/svg" width="192" height="192" viewBox="0 0 192 192">
  <path d="M38 58 C38 48 46 42 56 42 H84 L102 60 H136 C146 60 154 68 154 78 V142 C154 152 146 160 136 160 H56 C46 160 38 152 38 142 Z" fill="none" stroke="{STROKE}" stroke-width="10" stroke-linejoin="round"/>
  <rect x="80" y="96" width="32" height="26" rx="6" fill="{ACCENT}"/>
  <path d="M86 96 V84 C86 78 90 74 96 74 C102 74 106 78 106 84 V96" fill="none" stroke="{STROKE}" stroke-width="6"/>
</svg>''',

    "ic_safety_hub": f'''<svg xmlns="http://www.w3.org/2000/svg" width="192" height="192" viewBox="0 0 192 192">
  <path d="M96 34 L146 54 V102 C146 134 124 154 96 162 C68 154 46 134 46 102 V54 Z" fill="none" stroke="{STROKE}" stroke-width="10" stroke-linejoin="round"/>
  <polygon points="90,72 102,72 102,88 118,88 118,100 102,100 102,116 90,116 90,100 74,100 74,88 90,88" fill="{ACCENT}"/>
</svg>''',

    "ic_find_device": f'''<svg xmlns="http://www.w3.org/2000/svg" width="192" height="192" viewBox="0 0 192 192">
  <circle cx="96" cy="96" r="62" fill="none" stroke="{STROKE}" stroke-width="10"/>
  <circle cx="96" cy="96" r="34" fill="none" stroke="{STROKE}" stroke-width="8"/>
  <line x1="96" y1="26" x2="96" y2="46" stroke="{STROKE}" stroke-width="8" stroke-linecap="round"/>
  <line x1="96" y1="146" x2="96" y2="166" stroke="{STROKE}" stroke-width="8" stroke-linecap="round"/>
  <line x1="26" y1="96" x2="46" y2="96" stroke="{STROKE}" stroke-width="8" stroke-linecap="round"/>
  <line x1="146" y1="96" x2="166" y2="96" stroke="{STROKE}" stroke-width="8" stroke-linecap="round"/>
  <circle cx="96" cy="96" r="14" fill="{ACCENT}"/>
</svg>''',

    # 9. Produtividade, Caixa & Notas
    "ic_caixatem": f'''<svg xmlns="http://www.w3.org/2000/svg" width="192" height="192" viewBox="0 0 192 192">
  <path d="M42 46 H150 C158 46 164 52 164 60 V124 C164 132 158 138 150 138 H82 L52 158 V138 H42 C34 138 28 132 28 124 V60 C28 52 34 46 42 46 Z" fill="none" stroke="{STROKE}" stroke-width="10" stroke-linejoin="round"/>
  <line x1="78" y1="74" x2="114" y2="110" stroke="{ACCENT}" stroke-width="12" stroke-linecap="round"/>
  <line x1="114" y1="74" x2="78" y2="110" stroke="{ACCENT}" stroke-width="12" stroke-linecap="round"/>
</svg>''',

    "ic_fgts": f'''<svg xmlns="http://www.w3.org/2000/svg" width="192" height="192" viewBox="0 0 192 192">
  <rect x="42" y="38" width="108" height="124" rx="14" fill="none" stroke="{STROKE}" stroke-width="10"/>
  <circle cx="96" cy="92" r="30" fill="none" stroke="{STROKE}" stroke-width="8"/>
  <line x1="84" y1="80" x2="108" y2="104" stroke="{ACCENT}" stroke-width="8" stroke-linecap="round"/>
  <line x1="108" y1="80" x2="84" y2="104" stroke="{ACCENT}" stroke-width="8" stroke-linecap="round"/>
  <polygon points="96,44 110,64 82,64" fill="{ACCENT}"/>
  <line x1="64" y1="138" x2="128" y2="138" stroke="{STROKE}" stroke-width="8" stroke-linecap="round"/>
</svg>''',

    "ic_keep": f'''<svg xmlns="http://www.w3.org/2000/svg" width="192" height="192" viewBox="0 0 192 192">
  <path d="M44 38 H148 V126 L120 154 H44 Z" fill="none" stroke="{STROKE}" stroke-width="10" stroke-linejoin="round"/>
  <path d="M96 62 C82 62 72 72 72 86 C72 96 78 104 84 110 V118 H108 V110 C114 104 120 96 120 86 C120 72 110 62 96 62 Z" fill="{ACCENT}"/>
  <line x1="86" y1="126" x2="106" y2="126" stroke="{STROKE}" stroke-width="6" stroke-linecap="round"/>
</svg>''',

    "ic_tasks": f'''<svg xmlns="http://www.w3.org/2000/svg" width="192" height="192" viewBox="0 0 192 192">
  <circle cx="96" cy="96" r="62" fill="none" stroke="{STROKE}" stroke-width="10"/>
  <path d="M64 96 L86 118 L134 70" fill="none" stroke="{ACCENT}" stroke-width="14" stroke-linecap="round" stroke-linejoin="round"/>
</svg>''',

    "ic_onenote": f'''<svg xmlns="http://www.w3.org/2000/svg" width="192" height="192" viewBox="0 0 192 192">
  <rect x="44" y="36" width="104" height="120" rx="14" fill="none" stroke="{STROKE}" stroke-width="10"/>
  <line x1="72" y1="36" x2="72" y2="156" stroke="{STROKE}" stroke-width="8"/>
  <path d="M92 126 V70 L128 126 V70" fill="none" stroke="{ACCENT}" stroke-width="10" stroke-linecap="round" stroke-linejoin="round"/>
</svg>''',

    # 10. E-mail, Nuvem & Busca
    "ic_outlook": f'''<svg xmlns="http://www.w3.org/2000/svg" width="192" height="192" viewBox="0 0 192 192">
  <rect x="36" y="52" width="120" height="92" rx="16" fill="none" stroke="{STROKE}" stroke-width="10"/>
  <path d="M38 56 L96 102 L154 56" fill="none" stroke="{STROKE}" stroke-width="10" stroke-linejoin="round"/>
  <circle cx="68" cy="98" r="24" fill="{ACCENT}" stroke="{STROKE}" stroke-width="8"/>
  <circle cx="68" cy="98" r="10" fill="#FFFFFF"/>
</svg>''',

    "ic_proton_mail": f'''<svg xmlns="http://www.w3.org/2000/svg" width="192" height="192" viewBox="0 0 192 192">
  <rect x="34" y="54" width="124" height="88" rx="16" fill="none" stroke="{STROKE}" stroke-width="10"/>
  <path d="M36 58 L96 106 L156 58" fill="none" stroke="{STROKE}" stroke-width="10" stroke-linejoin="round"/>
  <polygon points="96,88 116,100 110,124 96,134 82,124 76,100" fill="{ACCENT}"/>
</svg>''',

    "ic_onedrive": f'''<svg xmlns="http://www.w3.org/2000/svg" width="192" height="192" viewBox="0 0 192 192">
  <path d="M56 128 H120 C134 128 144 118 144 104 C144 92 136 82 124 80 C122 66 108 56 94 56 C82 56 70 64 66 76 C54 78 44 88 44 102 C44 116 50 128 56 128 Z" fill="none" stroke="{STROKE}" stroke-width="9"/>
  <path d="M84 144 H146 C158 144 166 136 166 124 C166 114 160 106 150 104 C148 94 138 86 126 86 C120 86 112 90 108 96" fill="none" stroke="{ACCENT}" stroke-width="9" stroke-linecap="round"/>
</svg>''',

    "ic_proton_drive": f'''<svg xmlns="http://www.w3.org/2000/svg" width="192" height="192" viewBox="0 0 192 192">
  <path d="M60 144 H134 C150 144 162 132 162 116 C162 102 152 90 138 90 C136 70 118 56 98 56 C80 56 66 68 62 84 C48 86 38 98 38 112 C38 130 48 144 60 144 Z" fill="none" stroke="{STROKE}" stroke-width="10" stroke-linejoin="round"/>
  <polygon points="98,82 118,124 78,124" fill="{ACCENT}"/>
  <circle cx="98" cy="112" r="4" fill="#FFFFFF"/>
</svg>''',

    "ic_bing": f'''<svg xmlns="http://www.w3.org/2000/svg" width="192" height="192" viewBox="0 0 192 192">
  <path d="M60 38 V154 L108 126 L134 140 L146 116 L98 94 L126 66 Z" fill="none" stroke="{STROKE}" stroke-width="10" stroke-linejoin="round"/>
  <polygon points="84,80 120,66 98,94" fill="{ACCENT}"/>
</svg>''',

    # 11. Especializados & Mídia
    "ic_riocard": f'''<svg xmlns="http://www.w3.org/2000/svg" width="192" height="192" viewBox="0 0 192 192">
  <rect x="34" y="52" width="124" height="88" rx="16" fill="none" stroke="{STROKE}" stroke-width="10"/>
  <path d="M72 84 C84 96 84 108 72 120" fill="none" stroke="{ACCENT}" stroke-width="8" stroke-linecap="round"/>
  <path d="M86 74 C104 92 104 112 86 130" fill="none" stroke="{STROKE}" stroke-width="8" stroke-linecap="round"/>
  <circle cx="132" cy="112" r="14" fill="{ACCENT}"/>
  <line x1="132" y1="104" x2="132" y2="120" stroke="#FFFFFF" stroke-width="4" stroke-linecap="round"/>
  <line x1="124" y1="112" x2="140" y2="112" stroke="#FFFFFF" stroke-width="4" stroke-linecap="round"/>
</svg>''',

    "ic_flightradar": f'''<svg xmlns="http://www.w3.org/2000/svg" width="192" height="192" viewBox="0 0 192 192">
  <circle cx="96" cy="96" r="64" fill="none" stroke="{STROKE}" stroke-width="10"/>
  <circle cx="96" cy="96" r="36" fill="none" stroke="{STROKE}" stroke-width="7"/>
  <line x1="96" y1="96" x2="142" y2="50" stroke="{ACCENT}" stroke-width="8" stroke-linecap="round"/>
  <polygon points="126,58 138,50 142,62 134,66" fill="{ACCENT}"/>
</svg>''',

    "ic_etchdroid": f'''<svg xmlns="http://www.w3.org/2000/svg" width="192" height="192" viewBox="0 0 192 192">
  <rect x="68" y="74" width="56" height="84" rx="12" fill="none" stroke="{STROKE}" stroke-width="10"/>
  <rect x="78" y="34" width="36" height="40" rx="4" fill="none" stroke="{STROKE}" stroke-width="8"/>
  <line x1="88" y1="48" x2="88" y2="56" stroke="{STROKE}" stroke-width="4"/>
  <line x1="104" y1="48" x2="104" y2="56" stroke="{STROKE}" stroke-width="4"/>
  <polygon points="98,92 84,116 96,116 92,138 112,110 100,110" fill="{ACCENT}"/>
</svg>''',

    "ic_nfc_tools": f'''<svg xmlns="http://www.w3.org/2000/svg" width="192" height="192" viewBox="0 0 192 192">
  <rect x="36" y="54" width="120" height="84" rx="14" fill="none" stroke="{STROKE}" stroke-width="10"/>
  <path d="M68 84 C76 92 76 100 68 108" fill="none" stroke="{ACCENT}" stroke-width="8" stroke-linecap="round"/>
  <path d="M80 76 C94 90 94 110 80 124" fill="none" stroke="{STROKE}" stroke-width="8" stroke-linecap="round"/>
  <circle cx="128" cy="96" r="16" fill="{ACCENT}"/>
  <line x1="120" y1="88" x2="136" y2="104" stroke="#FFFFFF" stroke-width="4"/>
</svg>''',

    "ic_youcine": f'''<svg xmlns="http://www.w3.org/2000/svg" width="192" height="192" viewBox="0 0 192 192">
  <rect x="36" y="80" width="120" height="78" rx="14" fill="none" stroke="{STROKE}" stroke-width="10"/>
  <path d="M36 76 L152 48 L156 70 L40 98 Z" fill="{ACCENT}" stroke="{STROKE}" stroke-width="6" stroke-linejoin="round"/>
  <path d="M80 106 L96 122 L112 106 M96 122 V142" fill="none" stroke="{STROKE}" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"/>
</svg>''',

    "ic_edjing": f'''<svg xmlns="http://www.w3.org/2000/svg" width="192" height="192" viewBox="0 0 192 192">
  <circle cx="86" cy="106" r="52" fill="none" stroke="{STROKE}" stroke-width="10"/>
  <circle cx="86" cy="106" r="28" fill="none" stroke="{STROKE}" stroke-width="6"/>
  <circle cx="86" cy="106" r="12" fill="{ACCENT}"/>
  <path d="M148 48 V86 L118 106" fill="none" stroke="{STROKE}" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"/>
  <circle cx="148" cy="48" r="8" fill="{ACCENT}"/>
</svg>''',

    "ic_avid_cue": f'''<svg xmlns="http://www.w3.org/2000/svg" width="192" height="192" viewBox="0 0 192 192">
  <path d="M48 106 C48 70 70 48 96 48 C122 48 144 70 144 106" fill="none" stroke="{STROKE}" stroke-width="10" stroke-linecap="round"/>
  <rect x="38" y="104" width="22" height="42" rx="10" fill="{ACCENT}" stroke="{STROKE}" stroke-width="8"/>
  <rect x="132" y="104" width="22" height="42" rx="10" fill="{ACCENT}" stroke="{STROKE}" stroke-width="8"/>
  <line x1="82" y1="120" x2="82" y2="136" stroke="{STROKE}" stroke-width="6" stroke-linecap="round"/>
  <line x1="96" y1="108" x2="96" y2="148" stroke="{STROKE}" stroke-width="6" stroke-linecap="round"/>
  <line x1="110" y1="116" x2="110" y2="140" stroke="{STROKE}" stroke-width="6" stroke-linecap="round"/>
</svg>''',

    "ic_fitbit": f'''<svg xmlns="http://www.w3.org/2000/svg" width="192" height="192" viewBox="0 0 192 192">
  <circle cx="96" cy="52" r="8" fill="{ACCENT}"/>
  <circle cx="96" cy="140" r="8" fill="{ACCENT}"/>
  <circle cx="52" cy="96" r="8" fill="{STROKE}"/>
  <circle cx="140" cy="96" r="8" fill="{STROKE}"/>
  <circle cx="74" cy="74" r="7" fill="{STROKE}"/>
  <circle cx="118" cy="74" r="7" fill="{ACCENT}"/>
  <circle cx="74" cy="118" r="7" fill="{ACCENT}"/>
  <circle cx="118" cy="118" r="7" fill="{STROKE}"/>
  <circle cx="96" cy="96" r="10" fill="{ACCENT}"/>
</svg>''',

    # 12. Resolução de Colisões Finais (Moto G35 180 Atividades)
    "ic_xbox_beta": f'''<svg xmlns="http://www.w3.org/2000/svg" width="192" height="192" viewBox="0 0 192 192">
  <circle cx="92" cy="100" r="58" fill="none" stroke="{STROKE}" stroke-width="10"/>
  <path d="M58 68 C71 90 82 116 92 148 C102 116 113 90 126 68 C111 58 73 58 58 68 Z" fill="{STROKE}"/>
  <path d="M48 88 C65 108 80 125 92 154" fill="none" stroke="{STROKE}" stroke-width="8" stroke-linecap="round"/>
  <path d="M136 88 C119 108 104 125 92 154" fill="none" stroke="{STROKE}" stroke-width="8" stroke-linecap="round"/>
  <circle cx="144" cy="48" r="24" fill="{ACCENT}"/>
  <path d="M138 38 V58 M138 38 C144 38 149 41 149 45 C149 48 145 50 138 50 C146 50 151 53 151 57 C151 61 144 61 138 61" fill="none" stroke="#FFFFFF" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>
</svg>''',

    "ic_wifi_ar": f'''<svg xmlns="http://www.w3.org/2000/svg" width="192" height="192" viewBox="0 0 192 192">
  <path d="M68 50 C84 36 108 36 124 50" fill="none" stroke="{STROKE}" stroke-width="8" stroke-linecap="round"/>
  <path d="M80 64 C89 56 103 56 112 64" fill="none" stroke="{STROKE}" stroke-width="8" stroke-linecap="round"/>
  <path d="M46 58 H36 V68 M146 58 H156 V68 M36 134 V144 H46 M156 134 V144 H146" fill="none" stroke="{STROKE}" stroke-width="8" stroke-linecap="round"/>
  <path d="M96 82 L124 98 V128 L96 144 L68 128 V98 Z" fill="none" stroke="{STROKE}" stroke-width="8" stroke-linejoin="round"/>
  <path d="M96 82 V144 M96 112 L124 98 M96 112 L68 98" fill="none" stroke="{STROKE}" stroke-width="7" stroke-linecap="round"/>
  <circle cx="96" cy="112" r="10" fill="{ACCENT}"/>
</svg>''',

    "ic_wifi_heatmap": f'''<svg xmlns="http://www.w3.org/2000/svg" width="192" height="192" viewBox="0 0 192 192">
  <path d="M56 46 C80 26 112 26 136 46" fill="none" stroke="{STROKE}" stroke-width="8" stroke-linecap="round"/>
  <path d="M72 62 C86 50 106 50 120 62" fill="none" stroke="{STROKE}" stroke-width="8" stroke-linecap="round"/>
  <circle cx="96" cy="74" r="6" fill="{STROKE}"/>
  <path d="M36 146 L66 100 H126 L156 146 Z" fill="none" stroke="{STROKE}" stroke-width="8" stroke-linejoin="round"/>
  <line x1="80" y1="100" x2="68" y2="146" stroke="{STROKE}" stroke-width="6"/>
  <line x1="112" y1="100" x2="124" y2="146" stroke="{STROKE}" stroke-width="6"/>
  <line x1="51" y1="124" x2="141" y2="124" stroke="{STROKE}" stroke-width="6"/>
  <ellipse cx="96" cy="124" rx="26" ry="13" fill="{ACCENT}" opacity="0.85"/>
  <circle cx="96" cy="124" r="6" fill="#FFFFFF"/>
</svg>''',

    "ic_steam_chat": f'''<svg xmlns="http://www.w3.org/2000/svg" width="192" height="192" viewBox="0 0 192 192">
  <circle cx="66" cy="126" r="22" fill="none" stroke="{STROKE}" stroke-width="8"/>
  <circle cx="66" cy="126" r="8" fill="{STROKE}"/>
  <line x1="82" y1="110" x2="106" y2="86" stroke="{STROKE}" stroke-width="8" stroke-linecap="round"/>
  <path d="M98 38 H144 C152 38 158 44 158 52 V78 C158 86 152 92 144 92 H122 L106 106 V92 H98 C90 92 84 86 84 78 V52 C84 44 90 38 98 38 Z" fill="none" stroke="{STROKE}" stroke-width="8" stroke-linejoin="round"/>
  <circle cx="106" cy="65" r="5" fill="{STROKE}"/>
  <circle cx="121" cy="65" r="7" fill="{ACCENT}"/>
  <circle cx="136" cy="65" r="5" fill="{STROKE}"/>
</svg>''',

    "ic_termux_api": f'''<svg xmlns="http://www.w3.org/2000/svg" width="192" height="192" viewBox="0 0 192 192">
  <rect x="34" y="38" width="124" height="104" rx="16" fill="none" stroke="{STROKE}" stroke-width="10"/>
  <line x1="34" y1="68" x2="158" y2="68" stroke="{STROKE}" stroke-width="6"/>
  <circle cx="50" cy="53" r="4" fill="{STROKE}"/>
  <circle cx="64" cy="53" r="4" fill="{STROKE}"/>
  <path d="M54 88 L72 102 L54 116" fill="none" stroke="{STROKE}" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"/>
  <line x1="84" y1="116" x2="106" y2="116" stroke="{STROKE}" stroke-width="8" stroke-linecap="round"/>
  <line x1="64" y1="142" x2="64" y2="158" stroke="{STROKE}" stroke-width="6" stroke-linecap="round"/>
  <line x1="86" y1="142" x2="86" y2="158" stroke="{ACCENT}" stroke-width="6" stroke-linecap="round"/>
  <line x1="108" y1="142" x2="108" y2="158" stroke="{ACCENT}" stroke-width="6" stroke-linecap="round"/>
  <line x1="130" y1="142" x2="130" y2="158" stroke="{STROKE}" stroke-width="6" stroke-linecap="round"/>
  <circle cx="134" cy="102" r="14" fill="{ACCENT}"/>
  <path d="M129 108 L134 96 L139 108 M130 105 H138" fill="none" stroke="#FFFFFF" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"/>
</svg>''',

    "ic_termux_boot": f'''<svg xmlns="http://www.w3.org/2000/svg" width="192" height="192" viewBox="0 0 192 192">
  <rect x="34" y="38" width="124" height="114" rx="16" fill="none" stroke="{STROKE}" stroke-width="10"/>
  <line x1="34" y1="68" x2="158" y2="68" stroke="{STROKE}" stroke-width="6"/>
  <path d="M52 92 L68 104 L52 116" fill="none" stroke="{STROKE}" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"/>
  <line x1="78" y1="116" x2="94" y2="116" stroke="{STROKE}" stroke-width="8" stroke-linecap="round"/>
  <circle cx="126" cy="106" r="22" fill="none" stroke="{ACCENT}" stroke-width="7"/>
  <path d="M116 98 A13 13 0 1 0 136 98" fill="none" stroke="{ACCENT}" stroke-width="5" stroke-linecap="round"/>
  <line x1="126" y1="90" x2="126" y2="106" stroke="{ACCENT}" stroke-width="5" stroke-linecap="round"/>
</svg>''',

    "ic_tiktok_studio": f'''<svg xmlns="http://www.w3.org/2000/svg" width="192" height="192" viewBox="0 0 192 192">
  <path d="M42 46 H150 V74 H42 Z" fill="none" stroke="{STROKE}" stroke-width="8" stroke-linejoin="round"/>
  <line x1="68" y1="46" x2="56" y2="74" stroke="{STROKE}" stroke-width="6" stroke-linecap="round"/>
  <line x1="98" y1="46" x2="86" y2="74" stroke="{ACCENT}" stroke-width="6" stroke-linecap="round"/>
  <line x1="128" y1="46" x2="116" y2="74" stroke="{STROKE}" stroke-width="6" stroke-linecap="round"/>
  <ellipse cx="78" cy="142" rx="22" ry="16" fill="{ACCENT}" stroke="{STROKE}" stroke-width="6"/>
  <path d="M100 142 V74" stroke="{STROKE}" stroke-width="8" stroke-linecap="round"/>
  <path d="M100 90 C112 104 128 110 142 110" fill="none" stroke="{STROKE}" stroke-width="8" stroke-linecap="round"/>
  <circle cx="140" cy="136" r="10" fill="{ACCENT}"/>
  <line x1="120" y1="136" x2="156" y2="136" stroke="{STROKE}" stroke-width="6" stroke-linecap="round"/>
</svg>''',

    "ic_tiktok_video": f'''<svg xmlns="http://www.w3.org/2000/svg" width="192" height="192" viewBox="0 0 192 192">
  <rect x="44" y="32" width="104" height="128" rx="16" fill="none" stroke="{STROKE}" stroke-width="10"/>
  <ellipse cx="78" cy="122" rx="18" ry="13" fill="none" stroke="{STROKE}" stroke-width="6"/>
  <path d="M96 122 V64 C106 76 118 80 128 80" fill="none" stroke="{STROKE}" stroke-width="7" stroke-linecap="round"/>
  <polygon points="88,78 116,94 88,110" fill="{ACCENT}"/>
</svg>''',

    "ic_material_files": f'''<svg xmlns="http://www.w3.org/2000/svg" width="192" height="192" viewBox="0 0 192 192">
  <path d="M36 56 C36 48 42 42 50 42 H84 L100 58 H142 C150 58 156 64 156 72 V140 C156 148 150 154 142 154 H50 C42 154 36 148 36 140 Z" fill="none" stroke="{STROKE}" stroke-width="10" stroke-linejoin="round"/>
  <path d="M60 76 H132 V126 H60 Z" fill="none" stroke="{STROKE}" stroke-width="6"/>
  <polygon points="120,58 140,58 140,94 130,84 120,94" fill="{ACCENT}"/>
  <line x1="72" y1="94" x2="108" y2="94" stroke="{STROKE}" stroke-width="6" stroke-linecap="round"/>
  <line x1="72" y1="108" x2="100" y2="108" stroke="{STROKE}" stroke-width="6" stroke-linecap="round"/>
</svg>''',

    "ic_paypal": f'''<svg xmlns="http://www.w3.org/2000/svg" width="192" height="192" viewBox="0 0 192 192">
  <path d="M64 42 H102 C118 42 128 52 128 66 C128 80 118 90 102 90 H82 L72 150 H52 Z" fill="none" stroke="{STROKE}" stroke-width="10" stroke-linejoin="round"/>
  <path d="M84 64 H122 C138 64 148 74 148 88 C148 102 138 112 122 112 H102 L92 164 H72 Z" fill="{ACCENT}" opacity="0.9" stroke="{STROKE}" stroke-width="8" stroke-linejoin="round"/>
  <path d="M98 84 H116 C122 84 126 88 126 94 C126 100 122 104 116 104 H104 Z" fill="#FFFFFF"/>
</svg>''',

    "ic_sftp": f'''<svg xmlns="http://www.w3.org/2000/svg" width="192" height="192" viewBox="0 0 192 192">
  <rect x="42" y="38" width="108" height="34" rx="8" fill="none" stroke="{STROKE}" stroke-width="8"/>
  <circle cx="62" cy="55" r="4" fill="{STROKE}"/>
  <circle cx="76" cy="55" r="4" fill="{STROKE}"/>
  <line x1="106" y1="55" x2="134" y2="55" stroke="{STROKE}" stroke-width="6" stroke-linecap="round"/>
  <rect x="42" y="120" width="108" height="34" rx="8" fill="none" stroke="{STROKE}" stroke-width="8"/>
  <circle cx="62" cy="137" r="4" fill="{STROKE}"/>
  <circle cx="76" cy="137" r="4" fill="{STROKE}"/>
  <line x1="106" y1="137" x2="134" y2="137" stroke="{STROKE}" stroke-width="6" stroke-linecap="round"/>
  <path d="M68 80 V110 M68 80 L60 88 M68 80 L76 88" fill="none" stroke="{STROKE}" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M124 110 V80 M124 110 L116 102 M124 110 L132 102" fill="none" stroke="{STROKE}" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M96 78 C106 78 112 82 112 90 C112 106 96 114 96 114 C96 114 80 106 80 90 C80 82 86 78 96 78 Z" fill="{ACCENT}"/>
  <circle cx="96" cy="94" r="3" fill="#FFFFFF"/>
</svg>''',

    "ic_pulse_player": f'''<svg xmlns="http://www.w3.org/2000/svg" width="192" height="192" viewBox="0 0 192 192">
  <line x1="42" y1="84" x2="42" y2="108" stroke="{STROKE}" stroke-width="8" stroke-linecap="round"/>
  <line x1="60" y1="64" x2="60" y2="128" stroke="{STROKE}" stroke-width="8" stroke-linecap="round"/>
  <line x1="78" y1="46" x2="78" y2="146" stroke="{STROKE}" stroke-width="8" stroke-linecap="round"/>
  <line x1="114" y1="46" x2="114" y2="146" stroke="{STROKE}" stroke-width="8" stroke-linecap="round"/>
  <line x1="132" y1="64" x2="132" y2="128" stroke="{STROKE}" stroke-width="8" stroke-linecap="round"/>
  <line x1="150" y1="84" x2="150" y2="108" stroke="{STROKE}" stroke-width="8" stroke-linecap="round"/>
  <circle cx="96" cy="96" r="26" fill="{ACCENT}" stroke="{STROKE}" stroke-width="8"/>
  <polygon points="91,84 107,96 91,108" fill="#FFFFFF"/>
</svg>''',

    "ic_sim_card": f'''<svg xmlns="http://www.w3.org/2000/svg" width="192" height="192" viewBox="0 0 192 192">
  <path d="M50 36 H118 L142 60 V156 H50 Z" fill="none" stroke="{STROKE}" stroke-width="10" stroke-linejoin="round"/>
  <rect x="70" y="80" width="52" height="50" rx="8" fill="{ACCENT}"/>
  <line x1="70" y1="105" x2="122" y2="105" stroke="#FFFFFF" stroke-width="4"/>
  <line x1="96" y1="80" x2="96" y2="130" stroke="#FFFFFF" stroke-width="4"/>
  <rect x="86" y="95" width="20" height="20" rx="4" fill="{ACCENT}" stroke="#FFFFFF" stroke-width="3"/>
</svg>''',

    "ic_ai_studio": f'''<svg xmlns="http://www.w3.org/2000/svg" width="192" height="192" viewBox="0 0 192 192">
  <path d="M56 68 L36 96 L56 124" fill="none" stroke="{STROKE}" stroke-width="10" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M136 68 L156 96 L136 124" fill="none" stroke="{STROKE}" stroke-width="10" stroke-linecap="round" stroke-linejoin="round"/>
  <line x1="106" y1="64" x2="86" y2="128" stroke="{STROKE}" stroke-width="8" stroke-linecap="round"/>
  <path d="M96 52 C96 68 102 76 118 76 C102 76 96 84 96 100 C96 84 90 76 74 76 C90 76 96 68 96 52 Z" fill="{ACCENT}"/>
  <circle cx="134" cy="54" r="5" fill="{ACCENT}"/>
</svg>''',

    "ic_cloud_gaming": f'''<svg xmlns="http://www.w3.org/2000/svg" width="192" height="192" viewBox="0 0 192 192">
  <path d="M56 106 C44 106 34 96 34 84 C34 72 44 64 54 64 C56 46 72 34 90 34 C106 34 120 44 124 58 C132 56 144 62 148 72 C156 76 160 84 158 94 C156 106 146 110 136 110" fill="none" stroke="{STROKE}" stroke-width="8" stroke-linecap="round"/>
  <rect x="52" y="104" width="88" height="52" rx="20" fill="none" stroke="{STROKE}" stroke-width="8"/>
  <path d="M68 122 H78 M73 117 V127" stroke="{STROKE}" stroke-width="4" stroke-linecap="round"/>
  <circle cx="118" cy="120" r="4" fill="{ACCENT}"/>
  <circle cx="126" cy="128" r="4" fill="{ACCENT}"/>
  <circle cx="118" cy="136" r="4" fill="{ACCENT}"/>
  <circle cx="110" cy="128" r="4" fill="{ACCENT}"/>
  <line x1="88" y1="164" x2="104" y2="164" stroke="{ACCENT}" stroke-width="6" stroke-linecap="round"/>
</svg>''',

    "ic_david_herick": f'''<svg xmlns="http://www.w3.org/2000/svg" width="192" height="192" viewBox="0 0 192 192">
  <path d="M48 48 V144 H80 C104 144 118 130 118 108 C118 86 104 48 80 48 Z" fill="none" stroke="{STROKE}" stroke-width="10" stroke-linejoin="round"/>
  <line x1="110" y1="48" x2="110" y2="144" stroke="{STROKE}" stroke-width="10" stroke-linecap="round"/>
  <line x1="144" y1="48" x2="144" y2="144" stroke="{STROKE}" stroke-width="10" stroke-linecap="round"/>
  <line x1="110" y1="96" x2="144" y2="96" stroke="{ACCENT}" stroke-width="12" stroke-linecap="round"/>
  <circle cx="82" cy="96" r="12" fill="{ACCENT}"/>
</svg>''',

    "ic_google_one": f'''<svg xmlns="http://www.w3.org/2000/svg" width="192" height="192" viewBox="0 0 192 192">
  <circle cx="96" cy="96" r="62" fill="none" stroke="{STROKE}" stroke-width="10"/>
  <path d="M96 34 A62 62 0 0 1 158 96" fill="none" stroke="{ACCENT}" stroke-width="12" stroke-linecap="round"/>
  <path d="M84 78 L96 68 V126" fill="none" stroke="{STROKE}" stroke-width="12" stroke-linecap="round" stroke-linejoin="round"/>
  <line x1="78" y1="126" x2="114" y2="126" stroke="{STROKE}" stroke-width="10" stroke-linecap="round"/>
  <circle cx="136" cy="56" r="8" fill="{ACCENT}"/>
</svg>''',

    "ic_moto_feed": f'''<svg xmlns="http://www.w3.org/2000/svg" width="192" height="192" viewBox="0 0 192 192">
  <rect x="42" y="36" width="108" height="120" rx="14" fill="none" stroke="{STROKE}" stroke-width="10"/>
  <path d="M42 42 H150 V80 H42 Z" fill="{ACCENT}" opacity="0.85"/>
  <polygon points="56,72 74,54 88,68 104,50 126,72" fill="#FFFFFF"/>
  <line x1="60" y1="100" x2="132" y2="100" stroke="{STROKE}" stroke-width="8" stroke-linecap="round"/>
  <line x1="60" y1="118" x2="114" y2="118" stroke="{STROKE}" stroke-width="8" stroke-linecap="round"/>
  <line x1="60" y1="136" x2="96" y2="136" stroke="{ACCENT}" stroke-width="8" stroke-linecap="round"/>
</svg>''',

    "ic_moto_marketplace": f'''<svg xmlns="http://www.w3.org/2000/svg" width="192" height="192" viewBox="0 0 192 192">
  <path d="M48 68 H144 L136 152 H56 Z" fill="none" stroke="{STROKE}" stroke-width="10" stroke-linejoin="round"/>
  <path d="M74 68 V50 C74 38 84 30 96 30 C108 30 118 38 118 50 V68" fill="none" stroke="{STROKE}" stroke-width="8" stroke-linecap="round"/>
  <polygon points="96,86 118,86 126,104 114,122 92,122 84,104" fill="{ACCENT}"/>
  <circle cx="102" cy="104" r="4" fill="#FFFFFF"/>
  <line x1="96" y1="72" x2="96" y2="86" stroke="{STROKE}" stroke-width="6"/>
</svg>''',

    "ic_motopay": f'''<svg xmlns="http://www.w3.org/2000/svg" width="192" height="192" viewBox="0 0 192 192">
  <rect x="40" y="70" width="112" height="84" rx="14" fill="none" stroke="{STROKE}" stroke-width="10"/>
  <path d="M124 96 H152 V128 H124 C116 128 110 122 110 112 C110 102 116 96 124 96 Z" fill="none" stroke="{STROKE}" stroke-width="8" stroke-linejoin="round"/>
  <circle cx="126" cy="112" r="5" fill="{ACCENT}"/>
  <path d="M58 70 V48 C58 42 62 38 68 38 H124 C130 38 134 42 134 48 V70" fill="none" stroke="{STROKE}" stroke-width="8"/>
  <path d="M84 56 C88 52 94 52 98 56" fill="none" stroke="{ACCENT}" stroke-width="4" stroke-linecap="round"/>
  <path d="M80 62 C88 56 104 56 112 62" fill="none" stroke="{ACCENT}" stroke-width="4" stroke-linecap="round"/>
</svg>''',

    "ic_clube_vantagens": f'''<svg xmlns="http://www.w3.org/2000/svg" width="192" height="192" viewBox="0 0 192 192">
  <circle cx="96" cy="80" r="44" fill="none" stroke="{STROKE}" stroke-width="10"/>
  <polygon points="96,52 103,68 120,68 106,78 111,94 96,84 81,94 86,78 72,68 89,68" fill="{ACCENT}"/>
  <path d="M76 116 L64 162 L88 150 L100 162 L94 122" fill="{ACCENT}" stroke="{STROKE}" stroke-width="6" stroke-linejoin="round"/>
  <path d="M116 116 L128 162 L104 150 L96 162 L102 122" fill="none" stroke="{STROKE}" stroke-width="6" stroke-linejoin="round"/>
</svg>''',

    "ic_meta_view": f'''<svg xmlns="http://www.w3.org/2000/svg" width="192" height="192" viewBox="0 0 192 192">
  <rect x="34" y="74" width="50" height="42" rx="16" fill="none" stroke="{STROKE}" stroke-width="10"/>
  <rect x="108" y="74" width="50" height="42" rx="16" fill="none" stroke="{STROKE}" stroke-width="10"/>
  <path d="M84 82 C88 78 104 78 108 82" fill="none" stroke="{STROKE}" stroke-width="8" stroke-linecap="round"/>
  <line x1="34" y1="84" x2="22" y2="70" stroke="{STROKE}" stroke-width="8" stroke-linecap="round"/>
  <line x1="158" y1="84" x2="170" y2="70" stroke="{STROKE}" stroke-width="8" stroke-linecap="round"/>
  <circle cx="44" cy="84" r="6" fill="{ACCENT}"/>
  <circle cx="148" cy="84" r="6" fill="{ACCENT}"/>
  <circle cx="44" cy="84" r="2" fill="#FFFFFF"/>
</svg>''',

    "ic_alarm_health": f'''<svg xmlns="http://www.w3.org/2000/svg" width="192" height="192" viewBox="0 0 192 192">
  <path d="M44 54 C38 46 44 36 54 42 L64 50" fill="none" stroke="{STROKE}" stroke-width="8" stroke-linecap="round"/>
  <path d="M148 54 C154 46 148 36 138 42 L128 50" fill="none" stroke="{STROKE}" stroke-width="8" stroke-linecap="round"/>
  <line x1="60" y1="146" x2="48" y2="160" stroke="{STROKE}" stroke-width="8" stroke-linecap="round"/>
  <line x1="132" y1="146" x2="144" y2="160" stroke="{STROKE}" stroke-width="8" stroke-linecap="round"/>
  <circle cx="96" cy="102" r="50" fill="none" stroke="{STROKE}" stroke-width="10"/>
  <path d="M54 102 H76 L84 86 L92 118 L102 78 L110 112 L116 102 H138" fill="none" stroke="{ACCENT}" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/>
  <circle cx="102" cy="78" r="4" fill="{ACCENT}"/>
</svg>''',

    # 10. Atualização v2.1.0 (Novos Apps Moto G35)
    "ic_google_voice": f'''<svg xmlns="http://www.w3.org/2000/svg" width="192" height="192" viewBox="0 0 192 192">
  <path d="M96 34 C61 34 34 61 34 94 C34 108 39 121 48 131 L38 158 L67 148 C76 152 86 154 96 154 C131 154 158 127 158 94 C158 61 131 34 96 34 Z" fill="none" stroke="{STROKE}" stroke-width="10" stroke-linejoin="round"/>
  <path d="M72 68 C66 68 64 76 68 88 C74 104 88 118 104 124 C116 128 124 126 124 120 L114 110 L104 114 C94 110 84 100 80 90 L84 80 Z" fill="{ACCENT}" stroke="{ACCENT}" stroke-width="4" stroke-linejoin="round"/>
  <path d="M108 64 C118 68 126 76 130 86" fill="none" stroke="{STROKE}" stroke-width="7" stroke-linecap="round"/>
  <path d="M104 78 C110 80 114 84 116 90" fill="none" stroke="{ACCENT}" stroke-width="7" stroke-linecap="round"/>
</svg>''',

    "ic_monitorworld": f'''<svg xmlns="http://www.w3.org/2000/svg" width="192" height="192" viewBox="0 0 192 192">
  <circle cx="96" cy="96" r="60" fill="none" stroke="{STROKE}" stroke-width="10"/>
  <ellipse cx="96" cy="96" rx="28" ry="60" fill="none" stroke="{STROKE}" stroke-width="7"/>
  <line x1="38" y1="74" x2="154" y2="74" stroke="{STROKE}" stroke-width="6"/>
  <line x1="38" y1="118" x2="154" y2="118" stroke="{STROKE}" stroke-width="6"/>
  <polyline points="34,96 66,96 78,72 94,122 110,82 122,96 158,96" fill="none" stroke="{ACCENT}" stroke-width="9" stroke-linecap="round" stroke-linejoin="round"/>
  <circle cx="110" cy="82" r="7" fill="{ACCENT}"/>
</svg>''',

    "ic_polymtrade": f'''<svg xmlns="http://www.w3.org/2000/svg" width="192" height="192" viewBox="0 0 192 192">
  <polygon points="96,34 152,66 152,126 96,158 40,126 40,66" fill="none" stroke="{STROKE}" stroke-width="10" stroke-linejoin="round"/>
  <polyline points="62,118 86,94 104,108 130,74" fill="none" stroke="{ACCENT}" stroke-width="10" stroke-linecap="round" stroke-linejoin="round"/>
  <polyline points="112,74 130,74 130,92" fill="none" stroke="{ACCENT}" stroke-width="10" stroke-linecap="round" stroke-linejoin="round"/>
  <circle cx="62" cy="118" r="6" fill="{STROKE}"/>
  <circle cx="86" cy="94" r="6" fill="{ACCENT}"/>
  <circle cx="104" cy="108" r="6" fill="{STROKE}"/>
</svg>''',

    "ic_dofus_touch": f'''<svg xmlns="http://www.w3.org/2000/svg" width="192" height="192" viewBox="0 0 192 192">
  <path d="M96 34 C72 34 46 74 46 112 C46 142 68 158 96 158 C124 158 146 142 146 112 C146 74 120 34 96 34 Z" fill="none" stroke="{STROKE}" stroke-width="10" stroke-linejoin="round"/>
  <path d="M96 68 C84 82 78 96 82 110 C86 122 96 128 96 128 C96 128 106 122 110 110 C114 96 108 82 96 68 Z" fill="{ACCENT}"/>
  <circle cx="72" cy="126" r="8" fill="{ACCENT}" opacity="0.7"/>
  <circle cx="122" cy="104" r="7" fill="{ACCENT}" opacity="0.7"/>
  <path d="M68 82 C76 74 84 68 96 62" fill="none" stroke="{STROKE}" stroke-width="6" stroke-linecap="round"/>
</svg>''',

    "ic_edge_gallery": f'''<svg xmlns="http://www.w3.org/2000/svg" width="192" height="192" viewBox="0 0 192 192">
  <rect x="36" y="36" width="120" height="120" rx="24" fill="none" stroke="{STROKE}" stroke-width="10"/>
  <line x1="36" y1="112" x2="156" y2="112" stroke="{STROKE}" stroke-width="8"/>
  <line x1="96" y1="112" x2="96" y2="156" stroke="{STROKE}" stroke-width="8"/>
  <polygon points="96,50 104,70 124,78 104,86 96,106 88,86 68,78 88,70" fill="{ACCENT}"/>
  <circle cx="66" cy="134" r="7" fill="{ACCENT}"/>
  <circle cx="126" cy="134" r="7" fill="{STROKE}"/>
</svg>''',

    "ic_everything_widgets": f'''<svg xmlns="http://www.w3.org/2000/svg" width="192" height="192" viewBox="0 0 192 192">
  <rect x="34" y="34" width="54" height="54" rx="14" fill="none" stroke="{STROKE}" stroke-width="10"/>
  <circle cx="131" cy="61" r="27" fill="{ACCENT}"/>
  <circle cx="123" cy="55" r="4" fill="#FFFFFF"/>
  <circle cx="139" cy="55" r="4" fill="#FFFFFF"/>
  <circle cx="131" cy="69" r="4" fill="#FFFFFF"/>
  <rect x="34" y="106" width="124" height="52" rx="16" fill="none" stroke="{STROKE}" stroke-width="10"/>
  <circle cx="62" cy="132" r="6" fill="{STROKE}"/>
  <circle cx="84" cy="132" r="6" fill="{STROKE}"/>
  <circle cx="106" cy="132" r="6" fill="{ACCENT}"/>
  <circle cx="128" cy="132" r="6" fill="{ACCENT}"/>
</svg>''',

    "ic_globealert": f'''<svg xmlns="http://www.w3.org/2000/svg" width="192" height="192" viewBox="0 0 192 192">
  <circle cx="86" cy="106" r="52" fill="none" stroke="{STROKE}" stroke-width="10"/>
  <ellipse cx="86" cy="106" rx="24" ry="52" fill="none" stroke="{STROKE}" stroke-width="7"/>
  <line x1="34" y1="106" x2="138" y2="106" stroke="{STROKE}" stroke-width="7"/>
  <polygon points="134,34 162,84 106,84" fill="{ACCENT}" stroke="{STROKE}" stroke-width="6" stroke-linejoin="round"/>
  <line x1="134" y1="50" x2="134" y2="66" stroke="#FFFFFF" stroke-width="6" stroke-linecap="round"/>
  <circle cx="134" cy="75" r="3.5" fill="#FFFFFF"/>
</svg>''',

    "ic_alice_studio": f'''<svg xmlns="http://www.w3.org/2000/svg" width="192" height="192" viewBox="0 0 192 192">
  <circle cx="96" cy="96" r="62" fill="none" stroke="{STROKE}" stroke-width="8" stroke-dasharray="14 10" stroke-linecap="round"/>
  <path d="M56 144 L96 44 L136 144" fill="none" stroke="{STROKE}" stroke-width="11" stroke-linecap="round" stroke-linejoin="round"/>
  <polygon points="96,86 106,104 124,112 106,120 96,138 86,120 68,112 86,104" fill="{ACCENT}"/>
  <circle cx="96" cy="44" r="8" fill="{ACCENT}"/>
</svg>''',

    # v2.2.0 — Novos ícones (Enxame 14/12/2026)
    "ic_github": f'''<svg xmlns="http://www.w3.org/2000/svg" width="192" height="192" viewBox="0 0 192 192">
  <path d="M76 154 A62 62 0 1 1 116 154 V120 C132 114 138 100 136 82 C135 73 132 64 126 59 C119 61 113 65 109 69 C101 67 91 67 83 69 C79 65 73 61 66 59 C60 64 57 73 56 82 C54 100 60 114 76 120 Z" fill="none" stroke="{STROKE}" stroke-width="9" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M76 135 C65 136 61 129 54 126" fill="none" stroke="{STROKE}" stroke-width="8" stroke-linecap="round"/>
  <rect x="77" y="88" width="10" height="16" rx="5" fill="{ACCENT}"/>
  <rect x="105" y="88" width="10" height="16" rx="5" fill="{ACCENT}"/>
</svg>''',

    "ic_twitch": f'''<svg xmlns="http://www.w3.org/2000/svg" width="192" height="192" viewBox="0 0 192 192">
  <path d="M52 36 H152 V104 L122 134 H94 L70 156 V134 H40 V54 Z" fill="none" stroke="{STROKE}" stroke-width="10" stroke-linecap="round" stroke-linejoin="round"/>
  <rect x="84" y="62" width="12" height="36" rx="6" fill="{ACCENT}"/>
  <rect x="116" y="62" width="12" height="36" rx="6" fill="{ACCENT}"/>
</svg>''',

    "ic_meta_muse": f'''<svg xmlns="http://www.w3.org/2000/svg" width="192" height="192" viewBox="0 0 192 192">
  <path d="M43 72 A58 58 0 0 1 101 38" fill="none" stroke="{STROKE}" stroke-width="9" stroke-linecap="round"/>
  <path d="M149 120 A58 58 0 0 1 91 154" fill="none" stroke="{STROKE}" stroke-width="9" stroke-linecap="round"/>
  <ellipse cx="96" cy="96" rx="58" ry="33" transform="rotate(-30 96 96)" fill="none" stroke="{STROKE}" stroke-width="9" stroke-linecap="round"/>
  <path d="M96 70 C99 87 105 93 122 96 C105 99 99 105 96 122 C93 105 87 99 70 96 C87 93 93 87 96 70 Z" fill="{ACCENT}"/>
</svg>''',

    "ic_zenith_nora": f'''<svg xmlns="http://www.w3.org/2000/svg" width="192" height="192" viewBox="0 0 192 192">
  <path d="M126 59 A54 54 0 1 1 66 59" fill="none" stroke="{STROKE}" stroke-width="9" stroke-linecap="round"/>
  <path d="M74 128 V82 L118 128 V82" fill="none" stroke="{STROKE}" stroke-width="9.5" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M96 30 C99 42 102 45 114 48 C102 51 99 54 96 66 C93 54 90 51 78 48 C90 45 93 42 96 30 Z" fill="{ACCENT}"/>
</svg>''',

    "ic_stripe_link": f'''<svg xmlns="http://www.w3.org/2000/svg" width="192" height="192" viewBox="0 0 192 192">
  <rect x="34" y="48" width="124" height="96" rx="48" fill="none" stroke="{STROKE}" stroke-width="10"/>
  <line x1="65" y1="96" x2="123" y2="96" stroke="{ACCENT}" stroke-width="11" stroke-linecap="round"/>
  <path d="M101 72 L127 96 L101 120" fill="none" stroke="{ACCENT}" stroke-width="11" stroke-linecap="round" stroke-linejoin="round"/>
</svg>''',

    "ic_tinder": f'''<svg xmlns="http://www.w3.org/2000/svg" width="192" height="192" viewBox="0 0 192 192">
  <path d="M96 36 C132 56 148 84 146 114 C144 138 124 156 96 156 C66 156 46 136 46 110 C46 92 54 78 63 69 C62 82 67 90 76 90 C86 76 95 58 96 36 Z" fill="none" stroke="{STROKE}" stroke-width="10" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M99 80 C115 93 121 108 119 122 C117 133 108 140 95 140 C82 140 73 131 73 119 C73 110 77 103 83 98 C83 105 86 110 91 110 C96 102 99 92 99 80 Z" fill="{ACCENT}"/>
</svg>''',

    "ic_write_in_runic": f'''<svg xmlns="http://www.w3.org/2000/svg" width="192" height="192" viewBox="0 0 192 192">
  <path d="M58 155 L134 75 L96 35 L58 75 L134 155" fill="none" stroke="{STROKE}" stroke-width="10" stroke-linecap="round" stroke-linejoin="round"/>
  <polygon points="96,55 113,75 96,95 79,75" fill="{ACCENT}" stroke="{ACCENT}" stroke-width="3" stroke-linejoin="round"/>
  <circle cx="40" cy="96" r="5" fill="{STROKE}"/>
  <circle cx="152" cy="96" r="5" fill="{STROKE}"/>
</svg>''',

    "ic_photo_manager": f'''<svg xmlns="http://www.w3.org/2000/svg" width="192" height="192" viewBox="0 0 192 192">
  <path d="M52 56 V52 A14 14 0 0 1 66 38 H142 A14 14 0 0 1 156 52 V122 A14 14 0 0 1 142 136 H138" fill="none" stroke="{STROKE}" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M36 138 L70 100 L92 124 L108 108 L136 138" fill="none" stroke="{STROKE}" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"/>
  <rect x="34" y="56" width="104" height="98" rx="16" fill="none" stroke="{STROKE}" stroke-width="10" stroke-linejoin="round"/>
  <circle cx="108" cy="82" r="13" fill="{ACCENT}"/>
</svg>''',

    "ic_caixa_superapp": f'''<svg xmlns="http://www.w3.org/2000/svg" width="192" height="192" viewBox="0 0 192 192">
  <polygon points="52,40 86,40 140,152 106,152" fill="none" stroke="{STROKE}" stroke-width="10" stroke-linejoin="round"/>
  <polygon points="120,38 156,38 123.4,83 109,53.2" fill="{ACCENT}" stroke="{ACCENT}" stroke-width="6" stroke-linejoin="round"/>
  <polygon points="72,154 36,154 68.6,109 83,138.8" fill="{ACCENT}" stroke="{ACCENT}" stroke-width="6" stroke-linejoin="round"/>
</svg>''',
}
