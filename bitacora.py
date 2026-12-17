import streamlit as st
import streamlit.components.v1 as components
import json
import os
import base64
from pathlib import Path

# ==============================================================================
# CONFIGURACIÓN DE PÁGINA Y RUTAS DE PERSISTENCIA
# ==============================================================================
st.set_page_config(
    page_title="Bitácora VHS — Para Ti",
    page_icon="📼",
    layout="wide",
    initial_sidebar_state="collapsed"
)

DATA_FILE = Path("data_bitacora.json")
MEDIA_DIR = Path("media_uploads")
MEDIA_DIR.mkdir(exist_ok=True)
PASSWORD_CORRECTA = "Aldo590"

# ==============================================================================
# DATOS POR DEFECTO (ESTRUCTURA INICIAL)
# ==============================================================================
DEFAULT_DATA = {
    "globalTitle": "Toma Única — Para Ti",
    "globalDate": "DIC 13 2026",
    "musicMode": "synth",  # 'synth' o 'custom'
    "customMusicFile": "",
    "customMusicName": "Melodía Nostálgica (Sintetizador VHS)",
    "scenes": [
        {
            "emotion": "Escena 01 • Nostalgia",
            "timecode": "TC 00:01:14:08",
            "dateStamp": "13.12.96",
            "title": "El inicio de esta cinta",
            "caption": "Fotograma #01 — Cuando empezaste a quedarte en mi mente",
            "text": "Hay cosas que si se dicen con prisa pierden su forma, como una fotografía que se mueve justo antes del clic.\n\nNo fue de golpe, pero poco a poco empezaste a llamar mi atención de una manera distinta: cada charla contigo se volvió mi parte favorita del día.",
            "marginNote": "«Quería que este archivo se sintiera como encontrar una carta doblada dentro de un libro viejo.»",
            "mediaType": "default",
            "mediaFile": "",
            "svgColors": ["#cfa67b", "#875638", "#fff1d0", "ESCENA 01 // NOSTALGIA", "El comienzo de todo"],
            "theme": {
                "bgColor": "#f4ebd9", "cardBg": "#fcf8f0", "textPrimary": "#3b2e28",
                "textSecondary": "#6e5c53", "accentColor": "#9e6240",
                "accentSoft": "rgba(158, 98, 64, 0.13)", "borderColor": "#d6c4b2",
                "scanlineOpacity": "0.11", "vignetteOpacity": "0.24", "isFinal": False
            }
        },
        {
            "emotion": "Escena 02 • Ternura",
            "timecode": "TC 00:05:29:14",
            "dateStamp": "13.12.96",
            "title": "Pequeños detalles",
            "caption": "Fotograma #02 — Lo que provoca compartir tiempo contigo",
            "text": "Son los detalles chiquitos los que más se quedan: la forma en que cuentas tus cosas, tu sentido del humor y cómo una plática sencilla contigo alcanza para alegrarme toda la tarde.\n\nHay conversaciones que se quedan dando vueltas mucho después de cerrar el chat... y las tuyas son exactamente de esas.",
            "marginNote": "«A veces me sorprendo sonriendo frente a la pantalla sin darme cuenta.»",
            "mediaType": "default",
            "mediaFile": "",
            "svgColors": ["#ebb47c", "#c26e42", "#fff5dc", "ESCENA 02 // TERNURA", "Luz tibia en días comunes"],
            "theme": {
                "bgColor": "#f7e5d2", "cardBg": "#fffaf3", "textPrimary": "#42291c",
                "textSecondary": "#7a5440", "accentColor": "#c96a32",
                "accentSoft": "rgba(201, 106, 50, 0.13)", "borderColor": "#e2c2a8",
                "scanlineOpacity": "0.10", "vignetteOpacity": "0.22", "isFinal": False
            }
        },
        {
            "emotion": "Escena 03 • Admiración",
            "timecode": "TC 00:10:42:03",
            "dateStamp": "13.12.96",
            "title": "Lo que admiro de ti",
            "caption": "Fotograma #03 — Tu mente, tu calma y tu forma de ser",
            "text": "Admiro muchísimo la manera en que miras el mundo, tu sensibilidad y esa calma tan tuya que hace que todo alrededor se sienta más amable.\n\nContigo siento que no hace falta fingir nada ni medir cada palabra; simplemente se puede existir en paz.",
            "marginNote": "«Si pudiera grabar un sonido en esta cinta, sería la tranquilidad que da platicar contigo.»",
            "mediaType": "default",
            "mediaFile": "",
            "svgColors": ["#495678", "#273047", "#dce2f5", "ESCENA 03 // ADMIRACIÓN", "Bajo una noche tranquila"],
            "theme": {
                "bgColor": "#e2e6f2", "cardBg": "#f5f7fc", "textPrimary": "#22293b",
                "textSecondary": "#4d5873", "accentColor": "#4c6499",
                "accentSoft": "rgba(76, 100, 153, 0.13)", "borderColor": "#bec7de",
                "scanlineOpacity": "0.09", "vignetteOpacity": "0.22", "isFinal": False
            }
        },
        {
            "emotion": "Escena 04 • Complicidad",
            "timecode": "TC 00:15:18:21",
            "dateStamp": "13.12.96",
            "title": "Nuestros momentos",
            "caption": "Fotograma #04 — Guiños y recuerdos compartidos",
            "text": "Me encanta esa cercanía que se ha ido formando entre nosotros, incluso en las bromas simples o en los momentos donde sobran las explicaciones.\n\nCada recuerdo compartido me deja con las mismas ganas: seguir sumando escenas nuevas a esta cinta, paso a paso.",
            "marginNote": "«Aquí va ese guiño nuestro que no necesito explicar porque tú ya sabes cuál es.»",
            "mediaType": "default",
            "mediaFile": "",
            "svgColors": ["#93ab96", "#566e59", "#edf5ee", "ESCENA 04 // COMPLICIDAD", "Lo que solo nosotros entendemos"],
            "theme": {
                "bgColor": "#e4ece3", "cardBg": "#f6faf5", "textPrimary": "#233325",
                "textSecondary": "#4d6350", "accentColor": "#4e7a55",
                "accentSoft": "rgba(78, 122, 85, 0.13)", "borderColor": "#bed0bf",
                "scanlineOpacity": "0.08", "vignetteOpacity": "0.20", "isFinal": False
            }
        },
        {
            "emotion": "Escena 05 • Confesión Íntima",
            "timecode": "TC 00:19:59:29",
            "dateStamp": "13.12.96",
            "title": "Lo que quería decirte",
            "caption": "Fotograma #05 — Sin prisa y con el corazón abierto",
            "text": "Tal vez suene un poco loco haber armado toda una cinta retro para decirlo, pero preferí ser valiente con ternura antes que callarme algo tan bonito:\n\nMe gustas muchísimo. No escribo esto para pedirte prisa ni respuestas inmediatas, solo porque sentía que merecías saber lo mucho que significas para mí.",
            "marginNote": "«Pase lo que pase, me alegra infinito haber coincidido contigo.»",
            "secretPostscript": "P.D. Si algún día quieres ver una película vieja, tomar un café sin mirar el reloj o simplemente seguir platicando... aquí estoy para ti. ♡",
            "mediaType": "default",
            "mediaFile": "",
            "svgColors": ["#d69691", "#995753", "#fff0ee", "ESCENA 05 // PARA TI", "De corazón abierto"],
            "theme": {
                "bgColor": "#f4e2e0", "cardBg": "#fdf8f7", "textPrimary": "#3d2222",
                "textSecondary": "#734a4a", "accentColor": "#b55a57",
                "accentSoft": "rgba(181, 90, 87, 0.13)", "borderColor": "#dfc0bd",
                "scanlineOpacity": "0.04", "vignetteOpacity": "0.14", "isFinal": True
            }
        }
    ]
}

# ==============================================================================
# FUNCIONES DE LECTURA Y GUARDADO PERSISTENTE
# ==============================================================================
def load_data():
    if DATA_FILE.exists():
        try:
            with open(DATA_FILE, "r", encoding="utf-8") as f:
                return json.load(f)
        except Exception:
            pass
    save_data(DEFAULT_DATA)
    return DEFAULT_DATA

def save_data(data):
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

def file_to_data_uri(filepath_str):
    path = Path(filepath_str)
    if not path.exists():
        return ""
    ext = path.suffix.lower()
    mime_map = {
        ".jpg": "image/jpeg", ".jpeg": "image/jpeg", ".png": "image/png",
        ".webp": "image/webp", ".gif": "image/gif", ".mp4": "video/mp4",
        ".webm": "video/webm", ".mp3": "audio/mpeg", ".wav": "audio/wav",
        ".ogg": "audio/ogg", ".m4a": "audio/mp4"
    }
    mime = mime_map.get(ext, "application/octet-stream")
    encoded = base64.b64encode(path.read_bytes()).decode("utf-8")
    return f"data:{mime};base64,{encoded}"

# ==============================================================================
# ESTADO DE SESIÓN STREAMLIT
# ==============================================================================
if "edit_unlocked" not in st.session_state:
    st.session_state.edit_unlocked = False
if "show_admin_panel" not in st.session_state:
    st.session_state.show_admin_panel = False

data = load_data()

# Ocultar márgenes excesivos de Streamlit para que luzca inmersivo
st.markdown("""
    <style>
        .block-container {
            padding-top: 1rem !important;
            padding-bottom: 1rem !important;
            max-width: 1100px;
        }
        header[data-testid="stHeader"] {
            background: transparent;
        }
    </style>
""", unsafe_allow_html=True)

# ==============================================================================
# BARRA SUPERIOR DE CONTROL (ACCESO A PERSONALIZAR CON CONTRASEÑA)
# ==============================================================================
col_spacer, col_btn = st.columns([6, 2])
with col_btn:
    btn_label = "🔒 Cerrar Editor" if st.session_state.show_admin_panel else "✎ Personalizar"
    if st.button(btn_label, use_container_width=True):
        st.session_state.show_admin_panel = not st.session_state.show_admin_panel
        st.rerun()

# ==============================================================================
# PANEL DE PERSONALIZACIÓN PROTEGIDO POR CONTRASEÑA (Aldo590)
# ==============================================================================
if st.session_state.show_admin_panel:
    with st.container(border=True):
        if not st.session_state.edit_unlocked:
            st.subheader("🔐 Acceso Restringido — Personalizar Bitácora")
            st.caption("Ingresa la contraseña de administrador para editar textos, fotos, videos o música.")
            pwd_input = st.text_input("Contraseña:", type="password", key="pwd_field")
            if st.button("Desbloquear Editor", type="primary"):
                if pwd_input == PASSWORD_CORRECTA:
                    st.session_state.edit_unlocked = True
                    st.rerun()
                else:
                    st.error("❌ Contraseña incorrecta.")
        else:
            st.subheader("📼 Editor Persistente — Bitácora VHS")
            st.info("Todos los cambios que guardes aquí se almacenan en disco y permanecerán activos para quien abra el enlace.")

            tab_general, tab_musica, tab_escenas = st.tabs([
                "📌 General", "🎵 Música de Fondo", "🎞️ Escenas (01 - 05)"
            ])

            # --- PESTAÑA 1: GENERAL ---
            with tab_general:
                new_title = st.text_input("Título principal de la cinta", value=data["globalTitle"])
                new_date = st.text_input("Fecha en pantalla (HUD)", value=data["globalDate"])
                if st.button("Guardar datos generales", type="primary"):
                    data["globalTitle"] = new_title
                    data["globalDate"] = new_date
                    save_data(data)
                    st.success("✅ Título y fecha guardados permanentemente.")
                    st.rerun()

            # --- PESTAÑA 2: MÚSICA ---
            with tab_musica:
                st.write(f"**Pista actual:** `{data.get('customMusicName', 'Sintetizador VHS')}`")
                music_mode = st.radio(
                    "Modo de música ambiental:",
                    options=["synth", "custom"],
                    format_func=lambda x: "🎹 Melodía nostálgica integrada (Sintetizador VHS)" if x == "synth" else "🎧 Archivo de audio personalizado (.mp3 / .wav / .ogg)",
                    index=0 if data.get("musicMode", "synth") == "synth" else 1
                )

                uploaded_audio = None
                custom_track_name = data.get("customMusicName", "")
                if music_mode == "custom":
                    uploaded_audio = st.file_uploader(
                        "Sube tu canción favorita (MP3, WAV, OGG, M4A)",
                        type=["mp3", "wav", "ogg", "m4a"]
                    )
                    custom_track_name = st.text_input(
                        "Nombre visible de la canción:",
                        value=data.get("customMusicName", "Nuestra canción")
                    )

                if st.button("Guardar configuración de música", type="primary"):
                    data["musicMode"] = music_mode
                    if music_mode == "custom":
                        if uploaded_audio is not None:
                            audio_path = MEDIA_DIR / f"bg_music_{uploaded_audio.name}"
                            audio_path.write_bytes(uploaded_audio.getvalue())
                            data["customMusicFile"] = str(audio_path)
                        data["customMusicName"] = custom_track_name
                    else:
                        data["customMusicName"] = "Melodía Nostálgica (Sintetizador VHS)"
                    save_data(data)
                    st.success("✅ Configuración musical guardada.")
                    st.rerun()

            # --- PESTAÑA 3: ESCENAS ---
            with tab_escenas:
                scene_idx = st.selectbox(
                    "Selecciona la escena a editar:",
                    options=list(range(len(data["scenes"]))),
                    format_func=lambda i: f"Escena 0{i+1}: {data['scenes'][i]['title']}"
                )
                sc = data["scenes"][scene_idx]

                c1, c2 = st.columns(2)
                with c1:
                    sc_title = st.text_input("Título de la escena", value=sc["title"], key=f"t_{scene_idx}")
                    sc_emotion = st.text_input("Etiqueta superior (Emoción)", value=sc["emotion"], key=f"e_{scene_idx}")
                with c2:
                    sc_caption = st.text_input("Pie de fotograma", value=sc["caption"], key=f"c_{scene_idx}")
                    sc_stamp = st.text_input("Sello de fecha en cámara", value=sc["dateStamp"], key=f"d_{scene_idx}")

                sc_text = st.text_area("Texto principal", value=sc["text"], height=130, key=f"txt_{scene_idx}")
                sc_note = st.text_input("Nota al margen (manuscrita)", value=sc["marginNote"], key=f"n_{scene_idx}")

                sc_postscript = sc.get("secretPostscript", "")
                if sc["theme"].get("isFinal"):
                    sc_postscript = st.text_area(
                        "Posdata secreta (se abre al elegir una señal al final)",
                        value=sc_postscript,
                        height=80,
                        key=f"ps_{scene_idx}"
                    )

                uploaded_media = st.file_uploader(
                    "Cambiar foto o video de esta escena (opcional)",
                    type=["jpg", "jpeg", "png", "webp", "gif", "mp4", "webm"],
                    key=f"med_{scene_idx}"
                )

                col_save, col_reset_med = st.columns([3, 2])
                with col_save:
                    if st.button("💾 Guardar cambios de esta escena", type="primary", use_container_width=True):
                        sc["title"] = sc_title
                        sc["emotion"] = sc_emotion
                        sc["caption"] = sc_caption
                        sc["dateStamp"] = sc_stamp
                        sc["text"] = sc_text
                        sc["marginNote"] = sc_note
                        if sc["theme"].get("isFinal"):
                            sc["secretPostscript"] = sc_postscript

                        if uploaded_media is not None:
                            ext = Path(uploaded_media.name).suffix.lower()
                            media_path = MEDIA_DIR / f"scene_{scene_idx+1}_{uploaded_media.name}"
                            media_path.write_bytes(uploaded_media.getvalue())
                            sc["mediaType"] = "video" if ext in [".mp4", ".webm"] else "image"
                            sc["mediaFile"] = str(media_path)

                        save_data(data)
                        st.success(f"✅ Escena 0{scene_idx+1} actualizada y guardada.")
                        st.rerun()

                with col_reset_med:
                    if st.button("Restaurar ilustración retro por defecto", use_container_width=True):
                        sc["mediaType"] = "default"
                        sc["mediaFile"] = ""
                        save_data(data)
                        st.rerun()

# ==============================================================================
# PREPARAR PAYLOAD SERIALIZADO PARA EL VISOR HTML/JS
# ==============================================================================
payload = json.loads(json.dumps(data))  # Copia profunda

# Incrustar audio personalizado en Base64 si existe
if payload.get("musicMode") == "custom" and payload.get("customMusicFile"):
    payload["customMusicDataUri"] = file_to_data_uri(payload["customMusicFile"])
else:
    payload["customMusicDataUri"] = ""

# Incrustar imágenes o videos de cada escena en Base64
for sc in payload["scenes"]:
    if sc.get("mediaType") in ["image", "video"] and sc.get("mediaFile"):
        uri = file_to_data_uri(sc["mediaFile"])
        if uri:
            sc["mediaSrc"] = uri
        else:
            sc["mediaType"] = "default"
            sc["mediaSrc"] = ""
    else:
        sc["mediaSrc"] = ""

payload_json = json.dumps(payload, ensure_ascii=False)

# ==============================================================================
# PLANTILLA HTML / CSS / JS COMPLETA (BITÁCORA VHS)
# ==============================================================================
html_template = f"""
<!DOCTYPE html>
<html lang="es">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <script src="https://cdn.tailwindcss.com"></script>
  <link rel="preconnect" href="https://fonts.googleapis.com" />
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
  <link href="https://fonts.googleapis.com/css2?family=Caveat:wght@500;600&family=Courier+Prime:ital,wght@0,400;0,700;1,400&family=Lora:ital,wght@0,400;0,600;1,400&family=VT323&display=swap" rel="stylesheet" />
  <style>
    :root {{
      --bg-color: #f4ebd9;
      --card-bg: #fcf8f0;
      --text-primary: #3b2e28;
      --text-secondary: #6e5c53;
      --accent-color: #9e6240;
      --accent-soft: rgba(158, 98, 64, 0.13);
      --border-color: #d6c4b2;
      --scanline-opacity: 0.11;
      --vignette-opacity: 0.25;
    }}
    * {{ box-sizing: border-box; }}
    body {{
      margin: 0; padding: 0;
      background-color: var(--bg-color);
      color: var(--text-primary);
      transition: background-color 0.9s ease, color 0.9s ease;
      overflow-x: hidden;
      min-height: 100vh;
      border-radius: 16px;
    }}
    .font-retro {{ font-family: 'Courier Prime', 'Courier New', monospace; }}
    .font-vhs {{ font-family: 'VT323', 'Courier New', monospace; }}
    .font-editorial {{ font-family: 'Lora', Georgia, serif; }}
    .font-handwritten {{ font-family: 'Caveat', cursive, sans-serif; }}

    .vhs-scanlines {{
      position: fixed; inset: 0; pointer-events: none; z-index: 40;
      background: repeating-linear-gradient(
        to bottom,
        rgba(0, 0, 0, 0) 0px, rgba(0, 0, 0, 0) 2px,
        rgba(18, 14, 12, var(--scanline-opacity)) 3px,
        rgba(18, 14, 12, var(--scanline-opacity)) 4px
      );
      transition: opacity 0.9s ease;
    }}
    .vhs-vignette {{
      position: fixed; inset: 0; pointer-events: none; z-index: 41;
      background: radial-gradient(circle at center, transparent 58%, rgba(22, 16, 14, var(--vignette-opacity)) 100%);
      transition: opacity 0.9s ease;
    }}
    @keyframes recBlink {{ 0%, 49% {{ opacity: 1; }} 50%, 100% {{ opacity: 0.18; }} }}
    .rec-dot {{ animation: recBlink 1.25s infinite; }}
    @keyframes shutterFlashAnim {{ 0% {{ opacity: 0.72; }} 100% {{ opacity: 0; }} }}
    .shutter-flash-active {{ animation: shutterFlashAnim 0.42s ease-out forwards; }}

    .scene-card {{
      background-color: var(--card-bg);
      border: 1.5px solid var(--border-color);
      box-shadow: 0 18px 40px -15px rgba(35, 22, 16, 0.16);
      transition: background-color 0.9s ease, border-color 0.9s ease;
    }}
    .retro-btn {{
      background-color: var(--card-bg);
      border: 1.5px solid var(--border-color);
      color: var(--text-primary);
      transition: all 0.25s ease;
    }}
    .retro-btn:hover:not(:disabled) {{
      border-color: var(--accent-color);
      background-color: var(--accent-soft);
      transform: translateY(-1px);
    }}
    .retro-btn:disabled {{ opacity: 0.42; cursor: not-allowed; }}
    .accent-btn {{
      background-color: var(--accent-color);
      color: #fffaf5;
      border: 1.5px solid var(--accent-color);
      transition: all 0.25s ease;
    }}
    .accent-btn:hover {{ filter: brightness(1.08); transform: translateY(-1px); }}
    .analog-frame {{
      border: 1.5px solid var(--border-color);
      background-color: #1c1816;
      box-shadow: inset 0 0 24px rgba(0, 0, 0, 0.45);
      transition: all 0.4s ease;
    }}
    .vhs-media-filter {{ filter: contrast(1.04) saturate(1.08) sepia(0.08); }}
    .typing-cursor::after {{
      content: '▋'; display: inline-block; margin-left: 3px;
      color: var(--accent-color); animation: recBlink 0.8s infinite;
    }}
    .margin-note {{
      background-color: var(--accent-soft);
      border-left: 3px solid var(--accent-color);
      transition: background-color 0.9s ease, border-color 0.9s ease;
    }}
    @keyframes gentleReveal {{ from {{ opacity: 0; transform: translateY(8px); }} to {{ opacity: 1; transform: translateY(0); }} }}
    .animate-reveal {{ animation: gentleReveal 0.6s ease-out forwards; }}
    @keyframes slowSpin {{ from {{ transform: rotate(0deg); }} to {{ transform: rotate(360deg); }} }}
    .reel-spin {{ animation: slowSpin 9s linear infinite; }}
  </style>
</head>
<body class="antialiased">
  <div class="vhs-scanlines"></div>
  <div class="vhs-vignette"></div>

  <!-- Elemento de Audio Oculto para Pista Personalizada -->
  <audio id="customBgAudio" loop></audio>

  <!-- PANTALLA INICIAL -->
  <section id="introScreen" class="fixed inset-0 z-30 flex items-center justify-center p-4 sm:p-6 transition-opacity duration-700" style="background: radial-gradient(circle at center, #2d2420 0%, #171210 100%);">
    <div class="w-full max-w-lg rounded-2xl bg-[#241d1a] border-2 border-[#4a3c35] p-5 sm:p-7 shadow-2xl text-[#f4ebd9]">
      <div class="flex items-center justify-between text-xs font-retro text-[#b5a397] border-b border-[#3b302b] pb-3 mb-5">
        <span class="flex items-center gap-2"><span class="inline-block w-2.5 h-2.5 rounded-full bg-red-500 rec-dot"></span>VHS-C • HI-FI STEREO</span>
        <span id="introDateBadge"></span>
      </div>
      <div class="rounded-xl bg-[#f7efe2] text-[#2f241f] p-5 sm:p-6 border border-[#d4c2ae] shadow-inner">
        <div class="h-1.5 w-full rounded-full bg-gradient-to-r from-[#b85d43] via-[#d99b52] to-[#5c768d] mb-4"></div>
        <p class="font-retro text-xs uppercase tracking-widest text-[#7a6559] mb-1">Archivo Privado // Cinta #01</p>
        <h1 id="introMainTitle" class="font-editorial text-2xl sm:text-3xl font-semibold text-[#2d211c] mb-2"></h1>
        <p class="font-handwritten text-xl sm:text-2xl text-[#6e5244] leading-snug mb-4">
          «Un pequeño rincón retro hecho con calma, detalles y todo lo que a veces no cabe en un chat.»
        </p>
        <div class="my-4 rounded-lg bg-[#231d1a] py-3 px-5 flex items-center justify-around border border-[#4a3c35]">
          <div class="w-11 h-11 rounded-full border-4 border-dashed border-[#d9cbb8]/70 flex items-center justify-center reel-spin"><div class="w-3 h-3 rounded-full bg-[#f4ebd9]"></div></div>
          <div class="text-center font-vhs text-lg tracking-widest text-[#e6d5c1]">SP • 00:00:00</div>
          <div class="w-11 h-11 rounded-full border-4 border-dashed border-[#d9cbb8]/70 flex items-center justify-center reel-spin"><div class="w-3 h-3 rounded-full bg-[#f4ebd9]"></div></div>
        </div>
        <div class="h-1 w-full rounded-full bg-[#dfd0be] mt-3"></div>
      </div>
      <div class="mt-6 flex flex-col items-center gap-3">
        <button id="startTapeBtn" type="button" class="w-full sm:w-auto px-8 py-3.5 rounded-xl bg-[#c96a48] hover:bg-[#d67654] active:scale-95 text-[#fffaf4] font-retro font-bold text-sm sm:text-base tracking-wider shadow-lg transition cursor-pointer flex items-center justify-center gap-2.5">
          <span>▶</span><span>INSERTAR CINTA / PLAY</span>
        </button>
        <p id="introTrackHint" class="font-retro text-[11px] text-[#a69589] text-center"></p>
      </div>
    </div>
  </section>

  <!-- REPRODUCTOR PRINCIPAL -->
  <main id="mainExperience" class="hidden min-h-screen flex flex-col justify-between p-4 sm:p-6 max-w-5xl mx-auto relative z-10">
    <header class="flex flex-wrap items-center justify-between gap-3 pb-4 border-b border-[var(--border-color)]">
      <div class="flex items-center gap-3 sm:gap-4">
        <div class="flex items-center gap-2 px-3 py-1 rounded-lg bg-black/5 border border-[var(--border-color)]">
          <span class="w-2.5 h-2.5 rounded-full bg-red-600 rec-dot"></span>
          <span class="font-vhs text-xl tracking-wider font-bold">REC</span>
        </div>
        <div>
          <p id="hudMainTitle" class="font-editorial text-sm sm:text-base font-semibold leading-tight"></p>
          <p id="hudDateDisplay" class="font-retro text-xs opacity-75"></p>
        </div>
      </div>

      <!-- Controles de Audio y Volumen -->
      <div class="flex flex-wrap items-center gap-2">
        <div class="flex items-center gap-1.5 px-2.5 py-1 rounded-lg border border-[var(--border-color)] bg-black/5">
          <button id="musicToggleBtn" type="button" class="font-retro text-xs sm:text-sm font-bold flex items-center gap-1 cursor-pointer">
            <span id="musicIcon">♪</span><span>MÚSICA</span>
          </button>
          <input id="musicVolumeSlider" type="range" min="0" max="1" step="0.05" value="0.55" title="Volumen de música" class="w-16 accent-[#9e6240] cursor-pointer" />
        </div>

        <button id="sfxToggleBtn" type="button" class="retro-btn px-3 py-1.5 rounded-lg font-retro text-xs sm:text-sm font-bold flex items-center gap-1.5 cursor-pointer">
          <span id="sfxIcon">📷</span><span>SFX</span>
        </button>
      </div>
    </header>

    <section class="my-5">
      <div id="sceneCard" class="scene-card rounded-2xl p-5 sm:p-7 relative overflow-hidden">
        <div id="shutterFlash" class="pointer-events-none fixed inset-0 bg-white opacity-0 z-50"></div>

        <div class="flex flex-wrap items-center justify-between gap-2 mb-5 pb-3 border-b border-dashed border-[var(--border-color)]">
          <span id="emotionTag" class="px-3 py-1 rounded-full font-retro text-xs font-bold uppercase tracking-wider" style="background-color: var(--accent-soft); color: var(--accent-color);"></span>
          <span id="sceneTimecode" class="font-vhs text-xl tracking-widest opacity-75"></span>
        </div>

        <div class="grid grid-cols-1 md:grid-cols-12 gap-6 items-start">
          <div id="mediaColumn" class="md:col-span-5 flex flex-col transition-all duration-300">
            <div id="analogFrame" class="analog-frame rounded-xl overflow-hidden aspect-[4/3] relative flex items-center justify-center">
              <img id="sceneImage" src="" alt="Recuerdo visual" class="w-full h-full object-cover vhs-media-filter transition-all duration-500" />
              <video id="sceneVideo" class="hidden w-full h-full object-cover vhs-media-filter" loop muted playsinline></video>
              <div class="absolute bottom-2.5 left-3 right-3 flex items-center justify-between text-[11px] font-vhs tracking-widest text-white/85 drop-shadow">
                <span>PLAY ►</span><span id="frameDateStamp"></span>
              </div>
            </div>
            <p id="mediaCaption" class="mt-2.5 font-retro text-xs text-center opacity-75 italic"></p>
          </div>

          <div id="textColumn" class="md:col-span-7 flex flex-col justify-between transition-all duration-300">
            <div>
              <h2 id="sceneTitle" class="font-editorial text-2xl sm:text-3xl font-semibold leading-snug mb-3.5"></h2>
              <div id="typewriterBox" class="min-h-[145px] cursor-pointer">
                <p id="sceneText" class="font-editorial text-base sm:text-lg leading-relaxed whitespace-pre-line opacity-95"></p>
              </div>
              <div class="margin-note mt-4 p-3.5 rounded-r-xl">
                <span class="block font-retro text-[10px] uppercase tracking-widest opacity-70 mb-0.5">Nota al margen // pensamiento guardado</span>
                <p id="marginNoteText" class="font-handwritten text-xl sm:text-2xl leading-snug"></p>
              </div>

              <div id="finalConfessionBox" class="hidden mt-5 pt-4 border-t border-dashed border-[var(--border-color)] animate-reveal">
                <p class="font-retro text-xs uppercase tracking-wider opacity-80 mb-2.5">Elige una señal suave para abrir la posdata secreta:</p>
                <div class="flex flex-wrap gap-2">
                  <button type="button" data-signal="Guardar este recuerdo ♡" data-reply="Me encantó este detalle, voy a guardar este recuerdo ♡" class="signal-btn retro-btn px-3.5 py-1.5 rounded-full font-editorial text-xs sm:text-sm cursor-pointer">♡ Guardar este recuerdo</button>
                  <button type="button" data-signal="Me gustó leerte ✦" data-reply="Qué bonito leerte así, gracias por tomarte el tiempo de hacerlo ✦" class="signal-btn retro-btn px-3.5 py-1.5 rounded-full font-editorial text-xs sm:text-sm cursor-pointer">✦ Me gustó leerte</button>
                  <button type="button" data-signal="Rebobinar juntos 📼" data-reply="Rebobinemos esta cinta juntos cuando quieras platicar con calma 📼" class="signal-btn retro-btn px-3.5 py-1.5 rounded-full font-editorial text-xs sm:text-sm cursor-pointer">📼 Rebobinar juntos</button>
                </div>
                <div id="secretPostscriptBox" class="hidden mt-3.5 p-4 rounded-xl border border-[var(--border-color)] bg-white/60 animate-reveal">
                  <div class="flex flex-wrap items-center justify-between gap-2 mb-1.5">
                    <span id="selectedSignalBadge" class="font-retro text-[11px] font-bold uppercase tracking-wider" style="color: var(--accent-color);"></span>
                    <button id="copyReplyBtn" type="button" class="font-retro text-[11px] underline font-bold opacity-80 hover:opacity-100 cursor-pointer">Copiar mensaje para chat</button>
                  </div>
                  <p id="secretPostscriptText" class="font-editorial italic text-sm sm:text-base leading-relaxed"></p>
                  <p id="copyReplyFeedback" class="hidden mt-1.5 font-retro text-[11px] text-emerald-700 font-bold">✓ Mensaje copiado al portapapeles.</p>
                </div>
              </div>
            </div>
            <div class="mt-4 pt-2 flex items-center justify-between text-xs font-retro opacity-70">
              <span id="typewriterHint">Toca el texto para leer completo</span>
              <span id="sceneCounterDisplay"></span>
            </div>
          </div>
        </div>
      </div>
    </section>

    <footer class="flex flex-wrap items-center justify-between gap-3 pt-2 pb-4">
      <button id="prevSceneBtn" type="button" class="retro-btn px-4 py-2.5 rounded-xl font-retro text-xs sm:text-sm font-bold flex items-center gap-2 cursor-pointer"><span>«</span><span>ANTERIOR</span></button>
      <div id="sceneDotsContainer" class="flex items-center gap-2.5"></div>
      <button id="nextSceneBtn" type="button" class="accent-btn px-5 py-2.5 rounded-xl font-retro text-xs sm:text-sm font-bold flex items-center gap-2 shadow-sm cursor-pointer"><span id="nextBtnLabel">SIGUIENTE TOMA</span><span>»</span></button>
    </footer>
  </main>

  <script>
    const appState = {payload_json};
    appState.currentScene = 0;

    function buildAnalogFrameSVG(colors) {{
      const [topColor, bottomColor, glowColor, labelText, subText] = colors;
      const svg = `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 640 480" width="640" height="480">
        <defs>
          <linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0%" stop-color="${{topColor}}"/><stop offset="100%" stop-color="${{bottomColor}}"/></linearGradient>
          <radialGradient id="sun" cx="50%" cy="42%" r="45%"><stop offset="0%" stop-color="${{glowColor}}" stop-opacity="0.85"/><stop offset="100%" stop-color="${{glowColor}}" stop-opacity="0"/></radialGradient>
        </defs>
        <rect width="640" height="480" fill="url(#sky)"/><circle cx="320" cy="200" r="170" fill="url(#sun)"/><circle cx="320" cy="195" r="54" fill="${{glowColor}}" opacity="0.72"/>
        <path d="M0 340 Q160 295 320 335 T640 320 L640 480 L0 480 Z" fill="rgba(22,16,14,0.28)"/>
        <path d="M0 375 Q210 345 430 380 T640 365 L640 480 L0 480 Z" fill="rgba(22,16,14,0.42)"/>
        <rect x="26" y="26" width="588" height="428" rx="14" fill="none" stroke="rgba(255,250,240,0.32)" stroke-width="2"/>
        <text x="50%" y="255" text-anchor="middle" fill="#fffaf2" font-family="Courier New, monospace" font-size="23" font-weight="bold" letter-spacing="3">${{labelText}}</text>
        <text x="50%" y="285" text-anchor="middle" fill="rgba(255,250,242,0.82)" font-family="Georgia, serif" font-style="italic" font-size="16">${{subText}}</text>
      </svg>`.trim();
      return 'data:image/svg+xml;charset=UTF-8,' + encodeURIComponent(svg);
    }}

    class AnalogAudioController {{
      constructor() {{
        this.ctx = null;
        this.sfxEnabled = true;
        this.musicEnabled = false;
        this.musicInterval = null;
        this.stepIndex = 0;
        this.volume = 0.55;
        this.customAudio = document.getElementById('customBgAudio');
        this.isCustom = appState.musicMode === 'custom' && appState.customMusicDataUri;
        if (this.isCustom) {{
          this.customAudio.src = appState.customMusicDataUri;
          this.customAudio.volume = this.volume;
        }}
      }}
      unlock() {{
        if (!this.ctx) {{
          const AudioCtx = window.AudioContext || window.webkitAudioContext;
          this.ctx = new AudioCtx();
        }}
        if (this.ctx.state === 'suspended') this.ctx.resume();
      }}
      setVolume(val) {{
        this.volume = parseFloat(val);
        if (this.isCustom) this.customAudio.volume = this.volume;
      }}
      playTapeInsert() {{
        this.unlock();
        if (!this.sfxEnabled) return;
        const now = this.ctx.currentTime;
        const osc = this.ctx.createOscillator();
        const gain = this.ctx.createGain();
        osc.type = 'triangle';
        osc.frequency.setValueAtTime(115, now);
        osc.frequency.exponentialRampToValueAtTime(52, now + 0.16);
        gain.gain.setValueAtTime(0.18, now);
        gain.gain.exponentialRampToValueAtTime(0.001, now + 0.18);
        osc.connect(gain); gain.connect(this.ctx.destination);
        osc.start(now); osc.stop(now + 0.19);
      }}
      playShutterClick() {{
        this.unlock();
        if (!this.sfxEnabled) return;
        const now = this.ctx.currentTime;
        [0, 0.048].forEach((offset, idx) => {{
          const t = now + offset;
          const bufferSize = Math.floor(this.ctx.sampleRate * 0.032);
          const noiseBuffer = this.ctx.createBuffer(1, bufferSize, this.ctx.sampleRate);
          const data = noiseBuffer.getChannelData(0);
          for (let i = 0; i < bufferSize; i++) data[i] = (Math.random() * 2 - 1) * Math.exp(-i / (bufferSize * 0.28));
          const noise = this.ctx.createBufferSource();
          noise.buffer = noiseBuffer;
          const filter = this.ctx.createBiquadFilter();
          filter.type = 'bandpass'; filter.frequency.setValueAtTime(idx === 0 ? 1850 : 1350, t); filter.Q.setValueAtTime(2.4, t);
          const gain = this.ctx.createGain();
          gain.gain.setValueAtTime(idx === 0 ? 0.28 : 0.22, t);
          gain.gain.exponentialRampToValueAtTime(0.001, t + 0.032);
          noise.connect(filter); filter.connect(gain); gain.connect(this.ctx.destination);
          noise.start(t);
        }});
      }}
      startMusic() {{
        this.unlock();
        if (this.musicEnabled) return;
        this.musicEnabled = true;
        if (this.isCustom) {{
          this.customAudio.play().catch(() => {{}});
          return;
        }}
        const chords = [
          [174.61, 220.00, 261.63, 329.63, 523.25],
          [164.81, 196.00, 246.94, 293.66, 493.88],
          [146.83, 174.61, 220.00, 261.63, 440.00],
          [130.81, 164.81, 196.00, 246.94, 392.00]
        ];
        const triggerArpeggio = () => {{
          if (!this.musicEnabled || this.isCustom) return;
          this._playSoftChord(chords[this.stepIndex % chords.length]);
          this.stepIndex++;
          this.musicInterval = setTimeout(triggerArpeggio, 3800);
        }};
        triggerArpeggio();
      }}
      stopMusic() {{
        this.musicEnabled = false;
        if (this.isCustom) this.customAudio.pause();
        if (this.musicInterval) {{ clearTimeout(this.musicInterval); this.musicInterval = null; }}
      }}
      toggleMusic() {{
        if (this.musicEnabled) this.stopMusic(); else this.startMusic();
        return this.musicEnabled;
      }}
      toggleSfx() {{ this.sfxEnabled = !this.sfxEnabled; return this.sfxEnabled; }}
      _playSoftChord(freqs) {{
        if (!this.ctx || !this.musicEnabled) return;
        const now = this.ctx.currentTime;
        freqs.forEach((freq, i) => {{
          const start = now + i * 0.26;
          const osc = this.ctx.createOscillator();
          const filter = this.ctx.createBiquadFilter();
          const gain = this.ctx.createGain();
          osc.type = 'sine'; osc.frequency.setValueAtTime(freq, start);
          filter.type = 'lowpass'; filter.frequency.setValueAtTime(920, start);
          gain.gain.setValueAtTime(0.0001, start);
          gain.gain.linearRampToValueAtTime(0.04 * this.volume, start + 0.32);
          gain.gain.exponentialRampToValueAtTime(0.0001, start + 3.1);
          osc.connect(filter); filter.connect(gain); gain.connect(this.ctx.destination);
          osc.start(start); osc.stop(start + 3.1);
        }});
      }}
    }}

    const audio = new AnalogAudioController();
    let typewriterTimer = null, isTypingActive = false, currentReplyToCopy = '';

    document.getElementById('introMainTitle').textContent = appState.globalTitle;
    document.getElementById('introDateBadge').textContent = appState.globalDate;
    document.getElementById('introTrackHint').textContent = `♪ Pista lista: ${{appState.customMusicName}}`;

    function applyTheme(theme) {{
      const r = document.documentElement.style;
      r.setProperty('--bg-color', theme.bgColor);
      r.setProperty('--card-bg', theme.cardBg);
      r.setProperty('--text-primary', theme.textPrimary);
      r.setProperty('--text-secondary', theme.textSecondary);
      r.setProperty('--accent-color', theme.accentColor);
      r.setProperty('--accent-soft', theme.accentSoft);
      r.setProperty('--border-color', theme.borderColor);
      r.setProperty('--scanline-opacity', theme.scanlineOpacity);
      r.setProperty('--vignette-opacity', theme.vignetteOpacity);
    }}

    function triggerFlash() {{
      const flash = document.getElementById('shutterFlash');
      flash.classList.remove('shutter-flash-active');
      void flash.offsetWidth;
      flash.classList.add('shutter-flash-active');
    }}

    function runTypewriter(fullText) {{
      clearInterval(typewriterTimer);
      const el = document.getElementById('sceneText');
      const hint = document.getElementById('typewriterHint');
      el.textContent = ''; el.classList.add('typing-cursor');
      hint.textContent = 'Toca el texto para leer completo';
      isTypingActive = true;
      let idx = 0;
      typewriterTimer = setInterval(() => {{
        if (idx < fullText.length) {{ el.textContent += fullText.charAt(idx); idx++; }}
        else completeTypewriter(fullText);
      }}, 32);
    }}

    function completeTypewriter(fullText) {{
      clearInterval(typewriterTimer);
      const el = document.getElementById('sceneText');
      el.textContent = fullText; el.classList.remove('typing-cursor');
      document.getElementById('typewriterHint').textContent = 'Lectura completa';
      isTypingActive = false;
    }}

    function syncScene5FrameAspect(index) {{
      const mediaCol = document.getElementById('mediaColumn');
      const textCol = document.getElementById('textColumn');
      const frame = document.getElementById('analogFrame');
      const imgEl = document.getElementById('sceneImage');

      if (index === 4) {{
        // Solo para la Escena 05: formato vertical/amplio para apreciar todo el collage
        mediaCol.className = 'md:col-span-6 flex flex-col transition-all duration-300';
        textCol.className = 'md:col-span-6 flex flex-col justify-between transition-all duration-300';
        frame.className = 'analog-frame rounded-xl overflow-hidden aspect-[3/4] max-h-[540px] w-full relative flex items-center justify-center';
        imgEl.className = 'w-full h-full object-contain vhs-media-filter transition-all duration-500';
      }} else {{
        // Resto de escenas (01 a 04): formato original
        mediaCol.className = 'md:col-span-5 flex flex-col transition-all duration-300';
        textCol.className = 'md:col-span-7 flex flex-col justify-between transition-all duration-300';
        frame.className = 'analog-frame rounded-xl overflow-hidden aspect-[4/3] w-full relative flex items-center justify-center';
        imgEl.className = 'w-full h-full object-cover vhs-media-filter transition-all duration-500';
      }}
    }}

    function renderScene(index, playShutter = true) {{
      appState.currentScene = index;
      const sc = appState.scenes[index];
      if (playShutter) {{ audio.playShutterClick(); triggerFlash(); }}
      applyTheme(sc.theme);

      document.getElementById('hudMainTitle').textContent = appState.globalTitle;
      document.getElementById('hudDateDisplay').textContent = appState.globalDate;
      document.getElementById('emotionTag').textContent = sc.emotion;
      document.getElementById('sceneTimecode').textContent = sc.timecode;
      document.getElementById('frameDateStamp').textContent = sc.dateStamp;
      document.getElementById('mediaCaption').textContent = sc.caption;
      document.getElementById('sceneTitle').textContent = sc.title;
      document.getElementById('marginNoteText').textContent = sc.marginNote;
      document.getElementById('sceneCounterDisplay').textContent = `TOMA 0${{index + 1}} / 0${{appState.scenes.length}}`;

      syncScene5FrameAspect(index);

      const imgEl = document.getElementById('sceneImage');
      const vidEl = document.getElementById('sceneVideo');
      if (sc.mediaType === 'video' && sc.mediaSrc) {{
        imgEl.classList.add('hidden'); vidEl.classList.remove('hidden');
        vidEl.src = sc.mediaSrc; vidEl.play().catch(() => {{}});
      }} else {{
        vidEl.pause(); vidEl.classList.add('hidden'); imgEl.classList.remove('hidden');
        imgEl.src = (sc.mediaType === 'image' && sc.mediaSrc) ? sc.mediaSrc : buildAnalogFrameSVG(sc.svgColors);
      }}

      const finalBox = document.getElementById('finalConfessionBox');
      if (sc.theme.isFinal) {{
        finalBox.classList.remove('hidden');
        document.getElementById('secretPostscriptText').textContent = sc.secretPostscript || '';
      }} else {{
        finalBox.classList.add('hidden');
      }}

      runTypewriter(sc.text);
      document.getElementById('prevSceneBtn').disabled = index === 0;
      document.getElementById('nextBtnLabel').textContent = (index === appState.scenes.length - 1) ? 'REBOBINAR AL INICIO' : 'SIGUIENTE TOMA';

      const dots = document.getElementById('sceneDotsContainer');
      dots.innerHTML = '';
      appState.scenes.forEach((_, i) => {{
        const dot = document.createElement('button');
        dot.type = 'button';
        dot.className = `h-2.5 rounded-full transition-all cursor-pointer ${{i === index ? 'w-7' : 'w-2.5 opacity-40 hover:opacity-75'}}`;
        dot.style.backgroundColor = 'var(--accent-color)';
        dot.addEventListener('click', () => {{ if (i !== appState.currentScene) renderScene(i, true); }});
        dots.appendChild(dot);
      }});
    }}

    document.getElementById('startTapeBtn').addEventListener('click', () => {{
      audio.playTapeInsert(); audio.startMusic();
      const intro = document.getElementById('introScreen');
      intro.classList.add('opacity-0', 'pointer-events-none');
      setTimeout(() => {{
        intro.classList.add('hidden');
        document.getElementById('mainExperience').classList.remove('hidden');
        renderScene(0, false);
      }}, 650);
    }});

    document.getElementById('typewriterBox').addEventListener('click', () => {{
      if (isTypingActive) completeTypewriter(appState.scenes[appState.currentScene].text);
    }});
    document.getElementById('prevSceneBtn').addEventListener('click', () => {{
      if (appState.currentScene > 0) renderScene(appState.currentScene - 1, true);
    }});
    document.getElementById('nextSceneBtn').addEventListener('click', () => {{
      renderScene(appState.currentScene < appState.scenes.length - 1 ? appState.currentScene + 1 : 0, true);
    }});
    document.getElementById('musicToggleBtn').addEventListener('click', () => {{
      const active = audio.toggleMusic();
      document.getElementById('musicIcon').textContent = active ? '♪' : '✕';
    }});
    document.getElementById('musicVolumeSlider').addEventListener('input', (e) => audio.setVolume(e.target.value));
    document.getElementById('sfxToggleBtn').addEventListener('click', () => {{
      const active = audio.toggleSfx();
      document.getElementById('sfxIcon').textContent = active ? '📷' : '🔇';
    }});

    document.querySelectorAll('.signal-btn').forEach((btn) => {{
      btn.addEventListener('click', () => {{
        audio.playShutterClick();
        currentReplyToCopy = btn.getAttribute('data-reply');
        document.getElementById('selectedSignalBadge').textContent = `Señal elegida: ${{btn.getAttribute('data-signal')}}`;
        document.getElementById('secretPostscriptBox').classList.remove('hidden');
        document.getElementById('copyReplyFeedback').classList.add('hidden');
      }});
    }});

    document.getElementById('copyReplyBtn').addEventListener('click', () => {{
      if (!currentReplyToCopy) return;
      const temp = document.createElement('textarea');
      temp.value = currentReplyToCopy;
      document.body.appendChild(temp); temp.select(); document.execCommand('copy'); document.body.removeChild(temp);
      document.getElementById('copyReplyFeedback').classList.remove('hidden');
    }});
  </script>
</body>
</html>
"""

# Renderizar el visor interactivo
components.html(html_template, height=860, scrolling=True)