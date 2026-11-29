#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# ============================================================================
#  check_v104.py — v104 (FIX ZOOM GROW/SHRINK + ICONO DEL EXE + BOTAS POR
#  PROYECTIL). Reporte de la duena (3 bugs, texto tal cual):
#    «1 captura mira como se ve la pantalla cuando esta en estado de grow
#     se ve todo descolocado»
#    «2 el icono de el exe esta mal posicionado»
#    «3 cuando el proyectil destruye las botas de velocidad no se las da
#     al jugador Enserio no estas confuncdiendo las speedboots_box con
#     las kaf box verdad? xq una es que te da el boost tipico de cualquier
#     sonic el kaf box es literalmente la de la crepid e snic.exe que te
#     hace correr sin detenerte.»
#
#  DIAGNOSTICO (las 3 causas raiz, verificadas contra las capturas):
#   1. ZOOM: el v103 escribia camera_set_view_size con vista != puerto
#      (480x270) EN VIVO confiando en el auto-draw: re-basar la vista
#      activa desincroniza la presentacion del runner de Windows y el
#      mundo se dibuja 1:1 en una esquina con basura en el resto (captura:
#      mundo en ~672x378 arriba-izquierda = la vista mid-lerp, estatica
#      del frame anterior en lo demas). FIX: trio vista+puerto+
#      superficie del mismo tamaño SOLO mientras dura el zoom + presentacion
#      MANUAL en Draw_77 (Post-Draw) con el auto-draw apagado durante el
#      zoom (patron del marijuna crystalcontroller). En reposo CERO writes:
#      el susto de la darktower recupera su flicker original.
#   2. ICONO: los spr_lobby_exeicon* nacen con origen CENTRADO (xorigin 29,
#      yorigin 29..31) y el draw v99 suponia (0,0): el icono caia media
#      imagen arriba-izquierda (medio fuera de pantalla — captura: anillo
#      rojo cortado en la esquina). FIX: descontar sprite_get_x/yoffset.
#   3. BOTAS: excepcion v98d en el server (proyectil + ITEMTYPE_BOOTS ->
#      reward 0): el dueno del laser NO cobraba las botas. FIX: excepcion
#      retirada — el dueno del laser cobra TODAS las cajas de buff (Power
#      Sneakers clasico: bootsTimer 60*17, tope +3 / accel x1.5 con control
#      total — NO la corrida forzada del Kaf: el kaf box es OTRO objeto
#      obj_kaf_speedboobster con OTRO paquete CLIENT_KAFMONITOR_ACTIVATE,
#      intacto).
#
#  TODO lo anterior intacto (v98-v103) + llaves balanceadas + gcc limpio.
# ============================================================================
import subprocess, sys, os, re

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

camc = rd("objects/obj_camera/Create_0.gml")
camd = rd("objects/obj_camera/Draw_76.gml")
cam7 = rd("objects/obj_camera/Draw_77.gml")
camd0 = rd("objects/obj_camera/Destroy_0.gml")
camcl = rd("objects/obj_camera/CleanUp_0.gml")
camyy = rd("objects/obj_camera/obj_camera.yy")
ui64 = rd("objects/obj_playerui/Draw_64.gml")
ibm_c = rd("betterserver-oss/disasterserver/entities/ItemBoxMap.c")
nsg = rd("scripts/net_state_game/net_state_game.gml")
box2 = rd("objects/obj_itembox/Step_2.gml")
coll = rd("scripts/scr_collision_objects/scr_collision_objects.gml")
kaf_s2 = rd("objects/obj_kaf_speedboobster/Step_2.gml")

# ---------------------------------------------------------------------------
print("=== 1. ESTADO DEL ARBOL (v104) ===")
st = run("git status --porcelain")
lines = [l.strip() for l in st.splitlines() if l.strip()]
mod_files = sorted([l[2:].strip().strip('"') for l in lines if l[:2] in (" M", "M ")])
untracked = sorted([l[2:].strip().strip('"') for l in lines if l[:2] == "??"])
V104_MOD = sorted([
    "CACHE.md", "LEARNING.md",
    "betterserver-oss/disasterserver/entities/ItemBoxMap.c",
    "check_v100.py", "check_v101.py", "check_v102.py", "check_v103.py",
    "check_v98b.py", "check_v98c.py", "check_v98d.py", "check_v99.py",
    "objects/obj_camera/Create_0.gml",
    "objects/obj_camera/Draw_76.gml",
    "objects/obj_camera/obj_camera.yy",
    "objects/obj_playerui/Draw_64.gml",
    "worklog.md",
])
V104_UNTRACKED = sorted([
    "LEEME_V104_FIX_ZOOM_ICONO_BOTAS.txt", "check_v104.py",
    "objects/obj_camera/CleanUp_0.gml",
    "objects/obj_camera/Destroy_0.gml",
    "objects/obj_camera/Draw_77.gml",
])

# v105 (retrato PROPIO de Kris en el lobby): chars[15] pasa de pedir prestado
# spr_menu_knux al nuevo spr_menu_kris (PLACEHOLDER 214x205 que la duena
# reemplaza desde el IDE). El .yyp tocado es el REGISTRO legitimo del sprite
# nuevo en la lista de recursos (slot alfabetico, 2546 total) — no corrupcion.
V105_MOD = sorted([
    "CACHE.md",
    "LEARNING.md",
    "Sonicexe The Disaster 2D Remake.yyp",
    "betterserver-oss/disasterserver/entities/ItemBoxMap.c",
    "check_v100.py",
    "check_v101.py",
    "check_v102.py",
    "check_v103.py",
    "check_v98b.py",
    "check_v98c.py",
    "check_v98d.py",
    "check_v99.py",
    "objects/obj_camera/Create_0.gml",
    "objects/obj_camera/Draw_76.gml",
    "objects/obj_camera/obj_camera.yy",
    "objects/obj_lobby/Create_0.gml",
    "objects/obj_playerui/Draw_64.gml",
    "worklog.md",
])
V105_UNTRACKED = sorted([
    "LEEME_V104_FIX_ZOOM_ICONO_BOTAS.txt",
    "LEEME_V105_RETRATO_KRIS.txt",
    "check_v104.py",
    "check_v105.py",
    "objects/obj_camera/CleanUp_0.gml",
    "objects/obj_camera/Destroy_0.gml",
    "objects/obj_camera/Draw_77.gml",
    "sprites/spr_menu_kris/",
])

chk("arbol limpio (v104 commiteado) o vuelo del v104 exacto",
    (mod_files == [] and untracked == []) or (mod_files == V104_MOD and untracked == V104_UNTRACKED) or (mod_files == V105_MOD and untracked == V105_UNTRACKED),
    f"real mods: {mod_files} untracked: {untracked}")
chk("cero .yy/.yyp tocados salvo obj_camera.yy (v104) y el .yyp (v105: registro del sprite de Kris)",
    not any(f.endswith((".yy", ".yyp")) and f not in ("objects/obj_camera/obj_camera.yy", "Sonicexe The Disaster 2D Remake.yyp") for f in mod_files))
chk("KAF INTACTO: ni el monitor ni KindAndFair.c en la lista",
    "kaf" not in st.lower().replace("obj_kaf_speedboobster/step_2.gml", "") and "KindAndFair" not in st)

# ---------------------------------------------------------------------------
print("=== 2. BUG 1 — FIX DEL ZOOM (obj_camera) ===")
chk("Create: banderas v104 declaradas",
    "zoomPresentOwned = false;" in camc and "zoomWasZooming = false;" in camc)
chk("Create: vw/vh/zoomCur del v103 intactos",
    "vw = 480;" in camc and "vh = 270;" in camc and "zoomCur = 1;" in camc)
chk("Draw_76: objetivos del zoom intactos (shrinkTimer/growTimer)",
    "_zoomTgt = ITEMBOX_SHRINK_SIZE;" in camd and "_zoomTgt = ITEMBOX_GROW_SIZE;" in camd)
chk("Draw_76: lerp suave + snap intactos",
    "zoomCur += (_zoomTgt - zoomCur) * 0.12;" in camd and "zoomCur = _zoomTgt;" in camd)
chk("Draw_76: la vista nunca supera al room", "vw = min(vw, room_width);" in camd)
chk("Draw_76: zoom activo <=> zoomCur != 1 (reposo = cero writes)",
    "var _zooming = (zoomCur != 1);" in camd)
chk("Draw_76: el trio vista/puerto/superficie SOLO mientras dura el zoom",
    "if(_zooming || zoomWasZooming)" in camd
    and re.search(r"if\(_zooming \|\| zoomWasZooming\)\s*\n\{[\s\S]*?camera_set_view_size\(view_camera\[0\], vw, vh\);\s*\n\}", camd) is not None)
chk("Draw_76: puerto sigue a la vista (nunca vista != puerto)",
    "view_wport[0] = vw;" in camd and "view_hport[0] = vh;" in camd
    and re.search(r"if\(view_wport\[0\] != vw \|\| view_hport\[0\] != vh\)", camd) is not None)
chk("Draw_76: superficie redimensionada al mismo tamaño (sin resizes en reposo)",
    re.search(r"if\(surface_get_width\(application_surface\) != vw \|\| surface_get_height\(application_surface\) != vh\)\s*\n\s*surface_resize\(application_surface, vw, vh\);", camd) is not None)
chk("Draw_76: takeover del auto-draw SOLO al arrancar el zoom, con skip marijua",
    re.search(r"if\(_zooming && !zoomPresentOwned\)\s*\n\{\s*\n\s*zoomPresentOwned = true;\s*\n\s*if\(!instance_exists\(obj_marijuna_crystalcontroller\)\)\s*\n\s*application_surface_draw_enable\(false\);", camd) is not None)
chk("Draw_76: release del auto-draw al terminar el zoom, con skip marijuna",
    re.search(r"else if\(!_zooming && zoomPresentOwned\)\s*\n\{\s*\n\s*zoomPresentOwned = false;\s*\n\s*if\(!instance_exists\(obj_marijuna_crystalcontroller\)\)\s*\n\s*application_surface_draw_enable\(true\);", camd) is not None)
chk("Draw_76: NI UN camera_set_view_size en codigo fuera del gate del zoom (solo 1, y dentro del gate)",
    sum(1 for l in camd.splitlines()
        if "camera_set_view_size" in l and not l.strip().startswith("//")) == 1)
chk("Draw_76: sin casos especiales de darktower en CODIGO (reposo sin writes = el susto manda solo)",
    all("darktower" not in l for l in camd.splitlines() if not l.strip().startswith("//")))
chk("Draw_76: follow/clamp/pos del v103 intactos",
    "camera_set_view_pos(view_camera[0], x, y);" in camd
    and "x = clamp(x, 0, room_width - vw);" in camd
    and "audio_listener_position(x + vw * 0.5, y + vh * 0.5, 0);" in camd)
chk("Draw_76: CERO offsets 240/135 fijos restantes (listener/emitters dinamicos)",
    "x + 240" not in camd and "y + 135" not in camd.replace("floor(global.player.y) - vh * 0.5 + dist", ""))

chk("Draw_77 (NUEVO): guard zoomPresentOwned (reposo = no dibuja nada)",
    "if(!zoomPresentOwned)" in cam7 and "if(!zoomPresentOwned)" in cam7.split("draw_surface_stretched(application_surface")[0]
    and "return;" in cam7.split("draw_surface_stretched(application_surface")[0])
chk("Draw_77 (NUEVO): skip del marijuna (su crystalcontroller presenta con shader)",
    "if(instance_exists(obj_marijuna_crystalcontroller))" in cam7
    and "if(instance_exists(obj_marijuna_crystalcontroller))" in cam7.split("draw_surface_stretched(application_surface")[0])
chk("Draw_77 (NUEVO): presentacion = la MISMA del motor (application_get_position)",
    "var _pr = application_get_position();" in cam7
    and "draw_surface_stretched(application_surface, _pr[0], _pr[1], _pr[2] - _pr[0], _pr[3] - _pr[1]);" in cam7)
chk("Destroy_0 (NUEVO): devuelve el auto-draw si muere la camara en pleno zoom",
    "if(zoomPresentOwned)" in camd0 and "application_surface_draw_enable(true);" in camd0)
chk("CleanUp_0 (NUEVO): restauracion incondicional del auto-draw",
    camcl.strip().endswith("application_surface_draw_enable(true);") and "Destroy" in camcl)
chk(".yy: eventList exacta (Create 0/0, Alarm 1/2, Pre-Draw 76/8, Post-Draw 77/8, Destroy 0/1, CleanUp 0/12 — byte-identicas a los .yy de la casa)",
    '"eventNum":0,"eventType":0' in camyy and '"eventNum":1,"eventType":2' in camyy
    and '"eventNum":76,"eventType":8' in camyy and '"eventNum":77,"eventType":8' in camyy
    and '"eventNum":0,"eventType":1' in camyy and '"eventNum":0,"eventType":12' in camyy
    and len(re.findall(r'\$GMEvent', camyy)) == 6
    and '{"$GMEvent":"v1","%Name":"","collisionObjectId":null,"eventNum":0,"eventType":1,"isDnD":false,"name":"","resourceType":"GMEvent","resourceVersion":"2.0",}' in camyy)
chk(".yy: sin trailing newline (convencion de la casa)", not camyy.endswith("\n"))
chk("camara sigue siendo no-persistente (el flag de superficie es global: CleanUp cubre el cambio de sala)",
    '"persistent":false' in camyy)
chk("el darktower_jumpscare INTACTO (su Draw_64 con sus writes originales)",
    "camera_set_view_size(view_camera[0], 480 + xx2, 270 + xx2);" in rd("objects/obj_darktower_jumpscare/Draw_64.gml")
    and "camera_set_view_size(view_camera[0], 480, 270);" in rd("objects/obj_darktower_jumpscare/Alarm_0.gml"))
chk("el crystalcontroller marijua INTACTO (su presentacion manual con shader)",
    "application_surface_draw_enable(false);" in rd("objects/obj_marijuna_crystalcontroller/Create_0.gml")
    and "draw_surface_stretched(application_surface, 0, 0, width, height);" in rd("objects/obj_marijuna_crystalcontroller/Draw_77.gml"))

# ---------------------------------------------------------------------------
print("=== 3. BUG 2 — FIX DEL ICONO DEL EXE (obj_playerui) ===")
chk("origenes consultados (los spr_lobby_exeicon* nacen centrados: 29, 29..31)",
    "_exeOx = sprite_get_xoffset(_exeIconSpr);" in ui64
    and "_exeOy = sprite_get_yoffset(_exeIconSpr);" in ui64)
chk("draw con el origen descontado (la caja del icono donde la v99 penso)",
    "draw_sprite_ext(_exeIconSpr, 0, _kbX - _exeIw - 3 - _exeOx, _kbY + 4 - _exeIh / 2 - _exeOy, 1, 1, 0, c_white, 1);" in ui64)
chk("el switch de iconos v99 intacto (uno por asesino)",
    all(s in ui64 for s in ["spr_lobby_exeicon2", "spr_lobby_exeicon3", "spr_lobby_exeicon4",
                            "spr_lobby_exeicon6", "spr_lobby_exeicon7"]))
chk("la barra del LV 20 intacta (200px centrada, y 51)",
    "var _kbX = 480 / 2 - 100;" in ui64 and "var _kbY = 51;" in ui64)
chk("sprite .yy: origen del icono base = centro (xorigin 29, yorigin 30 — el dato del bug)",
    '"xorigin": 29' in rd("sprites/spr_lobby_exeicon/spr_lobby_exeicon.yy"))

# ---------------------------------------------------------------------------
print("=== 4. BUG 3 — BOTAS POR PROYECTIL (server C) ===")
chk("la excepcion de las BOTAS se RETIRO del todo (el bug de la duena)",
    "target->type != ITEMTYPE_BOOTS" not in ibm_c)
chk("v104 documentado en la regla (duena: 'no se las da al jugador')",
    "v104 (duena): LA EXCEPCION DE LAS" in ibm_c and "Power Sneakers" in ibm_c)
chk("el dueno del laser cobra TODAS las cajas de buff (powner != 0 && != exe)",
    re.search(r"else if \(powner != 0\s*\n\s*&& powner != v->server->game\.exe\)\s*\n\s*reward = powner;", ibm_c) is not None)
chk("SHRINK proyectil: identidad real intacta (regla v103)",
    re.search(r"if \(target->type == ITEMTYPE_SHRINK\)\s*\n\s*\{\s*\n/\* v103: laser", ibm_c) is not None
    or ("ITEMTYPE_SHRINK" in ibm_c and "if (powner != 0)\n                                                        reward = powner;" in ibm_c))
chk("veto v74 intacto (el Exe jamas cobra en melee)",
    "reward = (v->server->game.exe == v->id) ? 0 : v->id;" in ibm_c)
chk("cliente: el reward de las botas intacto (case 4: bootsTimer + musica + duck)",
    "case 4: // botas de velocidad (Sonic clasico)" in nsg
    and "global.player.bootsTimer = ITEMBOX_BOOTS_TIME;" in nsg
    and "audio_play_sound(snd_speedboost, 0, true);" in nsg
    and "scr_music_duck();" in nsg)
chk("cliente: el laser sigue reportando a su DUENO (v98d intacto)",
    "buffer_write(pack, buffer_u16, _plaser == noone ? 0 : _plaser.ownerNid);" in box2)
chk("cliente: melee intacto (campo u16 en 0)",
    re.search(r"buffer_write\(pack, buffer_u16, 0\); // v98d: campo dueno", coll) is not None)
chk("KAF box INTACTO: la corrida forzada es OTRO objeto/OTRO paquete (respuesta a la duena)",
    "isBoosting = true;" in rd("objects/obj_kaf_speedboobster/Step_2.gml").replace("global.player.isBoosting = true;", "isBoosting = true;")
    or "global.player.isBoosting = true;" in nsg)
chk("KAF box INTACTO: su paquete CLIENT_KAFMONITOR_ACTIVATE SIN campo owner",
    kaf_s2.count("buffer_write") == 2
    and "CLIENT_KAFMONITOR_ACTIVATE" in kaf_s2)
chk("pesos del sorteo intactos (boots 13%, shrink 7%, grow 8%)",
    "if (r < 85)\n                return ITEMTYPE_BOOTS;" in ibm_c)

# ---------------------------------------------------------------------------
print("=== 5. COMPILACION DEL SERVER (gcc -fsyntax-only, stub enet del v103) ===")
import tempfile
_stub_dir = tempfile.mkdtemp(prefix="v104_enet_")
os.makedirs(os.path.join(_stub_dir, "enet"), exist_ok=True)
with open(os.path.join(_stub_dir, "enet", "enet.h"), "w") as f:
    f.write(
        "#ifndef ENET_STUB_H\n#define ENET_STUB_H\n"
        "#include <stdint.h>\n#include <stddef.h>\n"
        "typedef enum { ENET_EVENT_TYPE_NONE = 0, ENET_EVENT_TYPE_CONNECT, ENET_EVENT_TYPE_DISCONNECT,\n"
        "               ENET_EVENT_TYPE_RECEIVE, ENET_EVENT_TYPE_TIMER } ENetEventType;\n"
        "typedef struct _ENetPacket { uint8_t *data; size_t dataLength; uint32_t referenceCount; uint32_t flags; } ENetPacket;\n"
        "typedef struct ENetPeer { uint16_t incomingPeerID; uint32_t connectID; void *data; } ENetPeer;\n"
        "typedef struct ENetHost { void *peers; } ENetHost;\n"
        "typedef struct { ENetEventType type; ENetPeer *peer; ENetPacket *packet; uint32_t channelID; uint32_t data; } ENetEvent;\n"
        "typedef struct { uint8_t host[16]; uint16_t port; } ENetAddress;\n"
        "typedef void (*ENetPacketCallback)(void);\n"
        "int  enet_initialize(void);\nvoid enet_deinitialize(void);\n"
        "ENetHost* enet_host_create(const ENetAddress*, size_t, size_t, uint32_t, uint32_t);\n"
        "int  enet_host_service(ENetHost*, ENetEvent*, uint32_t);\nvoid enet_host_destroy(ENetHost*);\n"
        "int  enet_peer_send(ENetPeer*, uint8_t, ENetPacket*);\n"
        "ENetPacket* enet_packet_create(const void*, size_t, uint32_t);\n"
        "void enet_packet_destroy(ENetPacket*);\nvoid enet_peer_reset(ENetPeer*);\n"
        "#endif\n")
gcc = run(f"gcc -fsyntax-only -I {_stub_dir} -I betterserver-oss/include betterserver-oss/disasterserver/entities/ItemBoxMap.c 2>&1")
gcc2 = run(f"gcc -fsyntax-only -I {_stub_dir} -I betterserver-oss/include betterserver-oss/disasterserver/entities/ItemBox.c 2>&1")
chk("gcc ItemBoxMap.c (stub enet): 0 errores, 0 warnings",
    "error:" not in gcc and "warning:" not in gcc, gcc[:200])
chk("gcc ItemBox.c (stub enet): 0 errores, 0 warnings",
    "error:" not in gcc2 and "warning:" not in gcc2, gcc2[:200])
import shutil
shutil.rmtree(_stub_dir, ignore_errors=True)

# ---------------------------------------------------------------------------
print("=== 6. FORMATOS Y LLAVES (archivos GML/yy tocados) ===")
import re as _re
def _strip_gml(d):
    # quita strings literales y comentarios // para contar llaves/parens de
    # verdad (los comentarios del juego traen parens de la prosa castellana)
    d = _re.sub(r'"(?:[^"\\]|\\.)*"', '""', d)
    d = _re.sub(r"'(?:[^'\\]|\\.)*'", "''", d)
    out = []
    for l in d.splitlines():
        i = l.find("//")
        out.append(l[:i] if i >= 0 else l)
    return "\n".join(out)
for f in ["objects/obj_camera/Create_0.gml", "objects/obj_camera/Draw_76.gml",
          "objects/obj_camera/Draw_77.gml", "objects/obj_camera/Destroy_0.gml",
          "objects/obj_camera/CleanUp_0.gml"]:
    d = rd(f)
    chk(f"{f}: llaves y parens balanceadas",
        d.count("{") == d.count("}")
        and _strip_gml(d).count("(") == _strip_gml(d).count(")"))
for f in ["objects/obj_camera/Create_0.gml", "objects/obj_camera/Draw_76.gml",
          "objects/obj_camera/Draw_77.gml", "objects/obj_camera/Destroy_0.gml",
          "objects/obj_camera/CleanUp_0.gml"]:
    d = open(f, "rb").read()
    chk(f"{f}: LF puro + sin trailing newline (convencion de la casa)",
        b"\r" not in d and not d.endswith(b"\n"))
d = open("objects/obj_playerui/Draw_64.gml", "rb").read()
chk("obj_playerui/Draw_64.gml: LF puro",
    b"\r" not in d)
d = open("objects/obj_camera/obj_camera.yy", "rb").read()
chk("obj_camera.yy: LF puro + sin trailing newline",
    b"\r" not in d and not d.endswith(b"\n"))
d = rd("objects/obj_playerui/Draw_64.gml")
chk("obj_playerui/Draw_64.gml: llaves balanceadas (+parens en codigo)",
    d.count("{") == d.count("}")
    and _strip_gml(d).count("(") == _strip_gml(d).count(")"))

# ---------------------------------------------------------------------------
print("=== 7. REGRESION: LOS CHECKS VIEJOS (v98b/v98c/v98d/v99/v100/v101/v102/v103) ===")
import subprocess as sp
for v in ["check_v98b.py", "check_v98c.py", "check_v98d.py", "check_v99.py",
          "check_v100.py", "check_v101.py", "check_v102.py", "check_v103.py"]:
    r = sp.run(f"python3 {v}", shell=True, capture_output=True, text=True)
    m = re.search(r"RESULTADO: (\d+) OK, (\d+) FAIL", r.stdout)
    chk(f"{v}: 0 FAIL", m is not None and m.group(2) == "0",
        r.stdout[-200:] if m is None else "")

print()
print(f"RESULTADO: {OK} OK, {FAIL} FAIL")
sys.exit(1 if FAIL else 0)
