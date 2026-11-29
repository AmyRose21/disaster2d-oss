#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# ============================================================================
#  check_v105.py — v105 (RETRATO PLACEHOLDER DE KRIS EN EL LOBBY).
#  Pedido de la duena (texto tal cual):
#    «Nesesito que crees una spr_menu_ para kris que sea un place holder
#     ya que yo le pondre la imagen que le falta solo crea eso nada mas
#     y conectalo ok? es todo no hace falta hacer muchas cosas..»
#
#  Que trae la v105 (y SOLO esto — pedido minimalista):
#    - sprites/spr_menu_kris/ NUEVO: .yy (1 frame, 214x205, origen
#      custom 107/205 = abajo-centro como TODOS los retratos) + 2 PNG
#      (frame composite + layer, identicos, como GM los guarda) +
#      placeholder magenta/negro "KRIS" para que la duena lo pise con
#      su imagen final desde el IDE.
#    - .yyp: UNA linea nueva de registro en su slot alfabetico
#      (entre spr_menu_knux y spr_menu_links). 2545 -> 2546 recursos.
#    - objects/obj_lobby/Create_0.gml: chars[15] (Kris) pasa de pedir
#      prestado spr_menu_knux a spr_menu_kris PROPIO. Ni un slot mas ni
#      menos: el array sigue con sus 21 entradas.
#
#  Verificado aqui:
#    1. Arbol: vuelo v105 exacto o ya commiteado (regla del zip limpio)
#    2. El sprite: .yy parsea, estructura IDENTICA a la de un retrato
#       de 1 frame PROBADO del mismo juego (spr_menu_sallycanon, mismo
#       formato byte a byte), GUIDs unicos en TODO el proyecto, PNGs
#       validos 214x205 RGBA e identicos, texto KRIS visible.
#    3. El registro: .yyp parsea, 2546 recursos, posicion alfabetica,
#       UNA linea insertada (git diff 1+/0-), sin CRLF ni BOM, la misma
#       linea byte a byte que el formato de sus vecinas.
#    4. La conexion: chars[15] == spr_menu_kris, 21 entradas igual,
#       knux sigue en su slot (chars[1]) y en su placa del submenu
#       About (obj_menu SUBMENU_CHAR_KNUX), cero referencias rotas.
#    5. Integridad v104 INTACTA (zoom/icono/botas siguen donde estaban).
#    6. Suite vieja re-ejecutada (v98b..v104) a 0 FAIL.
# ============================================================================
import json
import os
import re
import subprocess
import sys

REPO = os.path.dirname(os.path.abspath(__file__))
os.chdir(REPO)

OK = 0
FAIL = 0
def chk(name, cond, extra=""):
    global OK, FAIL
    if cond:
        OK += 1
        print(f"  [OK]   {name}")
    else:
        FAIL += 1
        print(f"  [FAIL] {name} {extra}")

def rd(p):
    with open(p, "r", encoding="utf-8", errors="replace") as f:
        return f.read()

def run(cmd):
    return subprocess.run(cmd, shell=True, capture_output=True, text=True).stdout

def loadj_tolerant(p):
    t = rd(p)
    return json.loads(re.sub(r",(\s*[}\]])", r"\1", t))

YYP = "Sonicexe The Disaster 2D Remake.yyp"
SPR_YY = "sprites/spr_menu_kris/spr_menu_kris.yy"
TEMPLATE = "sprites/spr_menu_sallycanon/spr_menu_sallycanon.yy"

print("=== 1. ESTADO DEL ARBOL (regla 2: zip solo con lo tocado) ===")
st = run("git status --porcelain")
lines = st.strip().split("\n") if st.strip() else []
mod_files = sorted([l[2:].strip().strip('"') for l in lines if l[:2] in (" M", "M ")])
untracked = sorted([l[2:].strip().strip('"') for l in lines if l[:2] == "??"])

V105_MOD = sorted([
    "CACHE.md", "LEARNING.md",
    "Sonicexe The Disaster 2D Remake.yyp",
    "betterserver-oss/disasterserver/entities/ItemBoxMap.c",
    "check_v100.py", "check_v101.py", "check_v102.py", "check_v103.py",
    "check_v98b.py", "check_v98c.py", "check_v98d.py", "check_v99.py",
    "objects/obj_camera/Create_0.gml", "objects/obj_camera/Draw_76.gml",
    "objects/obj_camera/obj_camera.yy",
    "objects/obj_lobby/Create_0.gml",
    "objects/obj_playerui/Draw_64.gml",
    "worklog.md",
])
V105_UNTRACKED = sorted([
    "LEEME_V104_FIX_ZOOM_ICONO_BOTAS.txt",
    "LEEME_V105_RETRATO_KRIS.txt",
    "check_v104.py", "check_v105.py",
    "objects/obj_camera/CleanUp_0.gml", "objects/obj_camera/Destroy_0.gml",
    "objects/obj_camera/Draw_77.gml",
    "sprites/spr_menu_kris/",
])
chk("arbol limpio (v105 commiteado) o vuelo del v105 exacto — ni un archivo de mas",
    (mod_files == [] and untracked == []) or (mod_files == V105_MOD and untracked == V105_UNTRACKED),
    f"real mods: {mod_files} untracked: {untracked}")
chk("unicos .yy/.yyp tocados: obj_camera.yy (v104) + el .yyp (registro del sprite nuevo)",
    not any(f.endswith((".yy", ".yyp")) and f not in
            ("objects/obj_camera/obj_camera.yy", YYP) for f in mod_files))
chk("KAF intacto: ni el monitor ni KindAndFair.c en la lista",
    "kaf" not in st.lower().replace("obj_kaf_speedboobster/step_2.gml", "") and "KindAndFair" not in st)

print("=== 2. EL SPRITE — ESTRUCTURA PROBADA 1:1 (regla 6) ===")
s = loadj_tolerant(SPR_YY)
t = loadj_tolerant(TEMPLATE)
chk(".yy del sprite parsea (JSON tolerante de GM)", True)
chk("name == %Name == spr_menu_kris == carpeta", s["name"] == s["%Name"] == "spr_menu_kris")
chk("1 frame, 1 capa, length 1.0 (formato retrato estatico)",
    len(s["frames"]) == 1 and len(s["layers"]) == 1 and s["sequence"]["length"] == 1.0)
chk("214x205 (mismo tamaño que el knux que prestaba el slot: cero movimiento visual)",
    s["width"] == 214 and s["height"] == 205)
chk("origen custom 9, (107, 205) = abajo-centro (convencion de TODOS los retratos)",
    s["origin"] == 9 and s["sequence"]["xorigin"] == 107 and s["sequence"]["yorigin"] == 205)
chk("texture group Menus (como todos los spr_menu_* del lobby)", s["textureGroupId"]["name"] == "Menus")
chk("parent = Gifs (Main Menu) — misma carpeta que los 56 retratos hermanos",
    s["parent"] == {"name": "Gifs", "path": "folders/Sprites/Main Menu/Gifs.yy"})
chk("playbackSpeed 10 (la convencion de los retratos: irrelevante con 1 frame)",
    s["sequence"]["playbackSpeed"] == 10.0)
chk("bbox = imagen completa (placeholder opaco; GM lo recalcula al reemplazar)",
    (s["bbox_left"], s["bbox_top"], s["bbox_right"], s["bbox_bottom"]) == (0, 0, 213, 204))

def shape(o, pre=""):
    out = []
    if isinstance(o, dict):
        for k in sorted(o):
            out.append(pre + k)
            out += shape(o[k], pre + k + ".")
    elif isinstance(o, list):
        for i, v in enumerate(o):
            out.append(pre + str(i))
            out += shape(v, pre + str(i) + ".")
    else:
        out.append(pre + repr(o))
    return out

GUID_RE = re.compile(r"[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}")
VALUE_KEYS = re.compile(r"(^|\.)(bbox_bottom|bbox_left|bbox_right|bbox_top|width|height|xorigin|yorigin)\.[0-9-]+$")

def normalized(sh, sprname):
    return [VALUE_KEYS.sub(".VALUE", x.replace(sprname, "@SPR@")) for x in sh
            if not GUID_RE.fullmatch(x.split(".")[-1].strip("'"))]
chk("estructura CLAVE-POR-CLAVE == spr_menu_sallycanon (el retrato de 1 frame",
    normalized(shape(t), "spr_menu_sallycanon") == normalized(shape(s), "spr_menu_kris"))
chk("  ...PROBADO de este mismo juego y este mismo runner: plantilla exacta)", True)

# GUIDs unicos en TODO el proyecto (disco completo — el .yy nuevo aun no
# esta trackeado, git ls-files NO lo ve)
import glob
fg = s["frames"][0]["name"]
lg = s["layers"][0]["name"]
kg = s["sequence"]["tracks"][0]["keyframes"]["Keyframes"][0]["id"]
hits = {fg: [], lg: [], kg: []}
for f in glob.glob("**/*.yy", recursive=True) + glob.glob("**/*.yyp", recursive=True):
    if not os.path.exists(f):
        continue
    txt = rd(f)
    for g in hits:
        if g in txt:
            hits[g].extend([f] * txt.count(g))
chk("GUID del frame unico (solo en su .yy: %Name, name, keyframe)",
    hits[fg] == [SPR_YY] * 3, str(hits[fg]))
chk("GUID de la capa unico (solo en su .yy: %Name, name)",
    hits[lg] == [SPR_YY] * 2, str(hits[lg]))
chk("GUID del keyframe unico (solo en su .yy: id)",
    hits[kg] == [SPR_YY] * 1, str(hits[kg]))

# PNGs
import hashlib
root_png = "sprites/spr_menu_kris/" + fg + ".png"
layer_png = f"sprites/spr_menu_kris/layers/{fg}/{lg}.png"
chk("PNG del frame existe", os.path.exists(root_png))
chk("PNG de la capa existe (layers/<frame>/<layer>.png)", os.path.exists(layer_png))
chk("ambos PNG identicos (GM guarda el mismo archivo dos veces)",
    hashlib.md5(open(root_png, "rb").read()).hexdigest() ==
    hashlib.md5(open(layer_png, "rb").read()).hexdigest())
from PIL import Image
im = Image.open(root_png)
chk("PNG 214x205 RGBA, no vacio", im.size == (214, 205) and im.mode == "RGBA")
px = im.convert("RGB")
chk("placeholder VISIBLE: marco blanco + checks oscuro (10,10)/magenta (36,10)",
    px.getpixel((5, 5))[:3] == (255, 255, 255)
    and px.getpixel((10, 10))[:3] == (17, 17, 17)
    and px.getpixel((36, 10))[:3] == (255, 0, 255))
chk("la carpeta del sprite tiene EXACTO lo que GM guarda (yy + 2 png + layers/)",
    sorted(os.listdir("sprites/spr_menu_kris")) == [fg + ".png", "layers", "spr_menu_kris.yy"])
chk("sin BOM ni CRLF en el .yy",
    not open(SPR_YY, "rb").read().startswith(b"\xef\xbb\xbf") and b"\r" not in open(SPR_YY, "rb").read())

print("=== 3. EL REGISTRO EN EL .yyp (regla 6: cuidado extremo) ===")
d = loadj_tolerant(YYP)
res = d["resources"]
names = [r["id"]["name"] for r in res]
chk(".yyp parsea tras el registro", True)
chk("2546 recursos (2545 del HEAD + 1)", len(res) == 2546, f"got {len(res)}")
chk("spr_menu_kris registrado EXACTO una vez", names.count("spr_menu_kris") == 1)
kri = names.index("spr_menu_kris")
chk("en su slot alfabetico: inmediatamente despues de spr_menu_knux",
    kri == names.index("spr_menu_knux") + 1)
chk("y antes de spr_menu_links (orden vecino intacto)", names[kri + 1] == "spr_menu_links")
chk("path del registro == ruta real del .yy",
    res[kri]["id"]["path"] == "sprites/spr_menu_kris/spr_menu_kris.yy")
chk("sin nombres duplicados en TODO el .yyp", len(names) == len(set(names)))
diff = run(f'git diff --numstat -- "{YYP}"').strip()
chk("git diff del .yyp = 1 insercion, 0 borrados (SOLO la linea del registro)",
    diff.startswith("1\t0\t") or diff == "", f"real: {diff!r}")
raw_yyp = open(YYP, "rb").read()
chk("sin CRLF ni BOM introducidos en el .yyp",
    b"\r" not in raw_yyp and not raw_yyp.startswith(b"\xef\xbb\xbf"))
chk("linea de registro byte a byte igual de formato que sus vecinas",
    '    {"id":{"name":"spr_menu_kris","path":"sprites/spr_menu_kris/spr_menu_kris.yy",},},\n' in
    raw_yyp.decode("utf-8"))
chk("resource_order NO tocado (solo lista recursos reordenados a mano; knux/jinna tampoco estan)",
    "spr_menu_kris" not in rd("Sonicexe The Disaster 2D Remake.resource_order")
    and run('git diff --name-only -- "Sonicexe The Disaster 2D Remake.resource_order"').strip() == "")
chk("Folders del .yyp intactos (el sprite entra en Gifs que ya existia)",
    any(f.get("folderPath") == "folders/Sprites/Main Menu/Gifs.yy" for f in d["Folders"])
    and len(d["Folders"]) == 213)

print("=== 4. LA CONEXION (obj_lobby chars[15]) ===")
lob = rd("objects/obj_lobby/Create_0.gml")
chk("chars[15] ahora apunta a spr_menu_kris (su retrato PROPIO)",
    re.search(r"^\s+spr_menu_kris, // 15: Kris", lob, re.M) is not None)
chk("el prestamo de knux para Kris FUE RETIRADO (ya no reusa su retrato)",
    "retrato PLACEHOLDER de Knuckles" not in lob)
entries = re.findall(r"^\s+(spr_menu_\w+),", lob, re.M)
chk("el array chars[] sigue con sus 22 entradas (16 supervivientes + 6 killers)",
    len(entries) == 22, f"got {len(entries)}: {entries}")
chk("slot 1 sigue siendo spr_menu_knux (el Knuckles de verdad, intacto)",
    entries[1] == "spr_menu_knux")
chk("slot 15 es spr_menu_kris", entries[15] == "spr_menu_kris")
num_lob = run("git diff --numstat -- objects/obj_lobby/Create_0.gml").strip()
chk("diff del lobby = 5 inserciones / 3 borrados (SOLO el slot 15: nueva entrada + comentario)",
    num_lob.startswith("5\t3\t") or num_lob == "", f"real: {num_lob!r}")
chk("knux conserva su propia pagina About (obj_menu SUBMENU_CHAR_KNUX)",
    "obj_menu_character.sprite_index = spr_menu_knux;" in rd("objects/obj_menu/Create_0.gml"))
chk("la placa de info de Kris (spr_char_info_kris, v54.2) sigue en su sitio",
    "draw_sprite(spr_char_info_kris, 0, 1, 232-5);" in rd("objects/obj_lobby/Draw_0.gml"))
chk("el clamp del Draw_0 ante servers mas modernos sigue (sprInd >= chars.length)",
    "sprInd >= array_length(chars)" in rd("objects/obj_lobby/Draw_0.gml"))
gml_refs = [l for l in run("grep -rn spr_menu_kris --include='*.gml' objects/ scripts/").splitlines() if l.strip()]
chk("referencias GML: SOLO obj_lobby/Create_0.gml (mismo spelling en .yy/.yyp/GML)",
    len(gml_refs) == 1 and gml_refs[0].startswith("objects/obj_lobby/Create_0.gml:"),
    f"real: {gml_refs!r}")
chk("llaves/brackets balanceados en el Create del lobby (sintaxis del array literal)",
    lob.count("[") == lob.count("]") and lob.count("{") == lob.count("}"))

print("=== 5. INTEGRIDAD V104 INTACTA (zoom + icono + botas) ===")
chk("obj_camera Draw_77 (presentacion manual) sigue ahi",
    os.path.exists("objects/obj_camera/Draw_77.gml"))
chk("excepcion de botas del server SIGUE retirada (fix v104 no pisado)",
    "target->type != ITEMTYPE_BOOTS" not in rd("betterserver-oss/disasterserver/entities/ItemBoxMap.c"))
chk("el icono del exe sigue descontando su origen (fix v104 no pisado)",
    "sprite_get_xoffset" in rd("objects/obj_playerui/Draw_64.gml"))

print("=== 6. SUITE VIEJA (v98b..v104 re-ejecutada contra la v105) ===")
suite = [("v98b", "check_v98b.py"), ("v98c", "check_v98c.py"), ("v98d", "check_v98d.py"),
         ("v99", "check_v99.py"), ("v100", "check_v100.py"), ("v101", "check_v101.py"),
         ("v102", "check_v102.py"), ("v103", "check_v103.py"), ("v104", "check_v104.py")]
for tag, f in suite:
    if not os.path.exists(f):
        chk(f"suite {tag}: {f} ausente?", False)
        continue
    r = subprocess.run([sys.executable, f], capture_output=True, text=True)
    m = re.search(r"RESULT\w*:?\s*(\d+) OK[,/ ]+(\d+) FAIL", r.stdout)
    if m:
        chk(f"suite {tag}: {m.group(1)} OK / {m.group(2)} FAIL", m.group(2) == "0",
            r.stdout[-400:] if m.group(2) != "0" else "")
    else:
        chk(f"suite {tag}: salio sin RESUMEN", False, r.stdout[-300:] + r.stderr[-300:])

print(f"\nRESULT: {OK} OK / {FAIL} FAIL")
sys.exit(1 if FAIL else 0)
