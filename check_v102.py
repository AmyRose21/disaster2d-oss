#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# ============================================================================
#  check_v102.py — v102 (AUDITORIA DE ESCUDOS). Pedido de la duena:
#  «aver que otro bug hay en el juego con los escudos y eso xq asi como
#   paso con el escudo electrico no quiero mas sorpresas».
#  AUDITORIA COMPLETA de los caminos de escudo/bloqueo/parry/proyectiles
#  (scr_player_hurt entero con sus 54 llamadas clasificadas, scr_parry,
#  scr_kris_special, puppet Step, los 4 proyectiles, el anti-cheat del
#  server y los 5 handlers de deflect).
#
#  HALLAZGO 1 — ZAP DEL ESCUDO ELECTRICO SIN GATE (scr_player_hurt):
#  corria por CUALQUIER dano > 0 (un peligro del MAPA rompia el escudo y
#  stuneaba al exe mas cercano atacando — castigo sin culpa) y sin
#  filtro de bando (un ALIADO saltando cerca le robaba el zap al exe
#  real: la senal moria en el gate de bando del receptor).
#  FIX: zap SOLO si el golpe vino del bando EXE (exeSource o dueno exacto
#  de proyectil) + busqueda filtrada a puppets globalExe||isDemonized.
#
#  HALLAZGO 2 — EL LASER FANTASMA (obj_tails_projectile): el server
#  permite hasta 3 tproj (cooldowns POR JUGADOR: 2+ Tails) pero el
#  cliente solo aceptaba UNA instancia (guard del spawn) — el 2.o laser
#  era INVISIBLE, sin dano e imposible de parrear. Ademas TODOS los
#  paquetes del tproj (destroy/deflect/tick/HIT) iban sin id: con 2+
#  lasers apuntaban a "la primera instancia" (un HIT mataba al laser
#  VISIBLE del otro Tails).
#  FIX (patron fwId): id u16 AL FINAL en TODOS los paquetes del tproj +
#  CLIENT_TPROJECTILE_DEFLECT_ID / CLIENT_TPROJECTILE_HIT_ID (al FINAL
#  del enum en los DOS lados; el server valida id+tag). Compatibilidad:
#  buffer_read_s devuelve -1 leyendo el id que no viene (server viejo)
#  -> fallback al comportamiento de siempre.
#  + todos los fixes anteriores intactos + tweak de la duena + llaves.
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

# ---------------------------------------------------------------------------
print("=== 1. ARCHIVOS TOCADOS (v102: auditoria de escudos) ===")
st = run("git status --porcelain")
lines = [l.strip() for l in st.splitlines() if l.strip()]
mod_files = sorted([l[2:].strip().strip('"') for l in lines if l[:2] in (" M", "M ")])
untracked = sorted([l[2:].strip().strip('"') for l in lines if l[:2] == "??"])
V102_MOD = sorted([
    # juego: los 2 fixes
    "betterserver-oss/disasterserver/entities/TailsProjectile.c",
    "betterserver-oss/disasterserver/states/Game.c",
    "betterserver-oss/include/Packet.h",
    "objects/obj_tails_projectile/Create_0.gml",
    "objects/obj_tails_projectile/Step_0.gml",
    "scripts/net_packets/net_packets.gml",
    "scripts/net_state_game/net_state_game.gml",
    "scripts/net_udpprocess/net_udpprocess.gml",
    "scripts/scr_parry/scr_parry.gml",
    "scripts/scr_player_hurt/scr_player_hurt.gml",
    # docs
    "worklog.md", "CACHE.md", "LEARNING.md",
    # checks viejos parcheados al vuelo v102
    "check_v98b.py", "check_v98c.py", "check_v98d.py",
    "check_v99.py", "check_v100.py", "check_v101.py",
])
V102_UNTRACKED = sorted([
    "check_v102.py", "LEEME_V102_AUDITORIA_DE_ESCUDOS.txt",
])
# v103 (cajas shrink/grow + GM2043 + bit 7 + metal amy)
V103_MOD = sorted([
    "CACHE.md",
    "LEARNING.md",
    "Suite_TD2D.html",
    "betterserver-oss/disasterserver/entities/ItemBoxMap.c",
    "betterserver-oss/include/entities/ItemBox.h",
    "check_v100.py",
    "check_v101.py",
    "check_v102.py",
    "check_v98b.py",
    "check_v98c.py",
    "check_v98d.py",
    "check_v99.py",
    "objects/obj_amelia/Step_0.gml",
    "objects/obj_amy/Step_0.gml",
    "objects/obj_amy_canon/Step_0.gml",
    "objects/obj_amy_fleetway/Step_0.gml",
    "objects/obj_blaze/Step_0.gml",
    "objects/obj_camera/Create_0.gml",
    "objects/obj_camera/Draw_76.gml",
    "objects/obj_chaos/Step_0.gml",
    "objects/obj_cream/Step_0.gml",
    "objects/obj_darktower_sisi/Step_2.gml",
    "objects/obj_darktower_tailsdoll/Step_2.gml",
    "objects/obj_egg/Step_0.gml",
    "objects/obj_exe/Step_0.gml",
    "objects/obj_exeller/Step_0.gml",
    "objects/obj_exetior/Step_0.gml",
    "objects/obj_itembox/Step_2.gml",
    "objects/obj_itembox/Create_0.gml",
    "objects/obj_jinna/Step_0.gml",
    "objects/obj_kaf_speedboobster/Step_2.gml",
    "objects/obj_knux/Step_0.gml",
    "objects/obj_kris/Step_0.gml",
    "objects/obj_metal/Step_0.gml",
    "objects/obj_metalamy/Step_0.gml",
    "objects/obj_netclient/Step_2.gml",
    "objects/obj_player_puppet/Create_0.gml",
    "objects/obj_player_puppet/Step_0.gml",
    "objects/obj_rouge/Step_0.gml",
    "objects/obj_sally/Step_0.gml",
    "objects/obj_sally_canon/Step_0.gml",
    "objects/obj_sonic/Step_0.gml",
    "objects/obj_soundemitter/Step_2.gml",
    "objects/obj_tails/Step_0.gml",
    "objects/obj_vanilla/Step_0.gml",
    "objects/obj_ycr_smokearea/Step_0.gml",
    "scripts/net_packets/net_packets.gml",
    "scripts/net_state_game/net_state_game.gml",
    "scripts/net_udpprocess/net_udpprocess.gml",
    "scripts/scr_metalamy_special/scr_metalamy_special.gml",
    "scripts/scr_move_basic/scr_move_basic.gml",
    "scripts/scr_player_hurt/scr_player_hurt.gml",
    "scripts/scr_wss/scr_wss.gml",
    "worklog.md",
])
V103_UNTRACKED = sorted([
    "check_v103.py", "LEEME_V103_SHRINK_Y_GROW.txt",
])
# v104 (fix zoom grow/shrink + icono del exe + botas por proyectil): el
# unico .yy tocado es el de obj_camera (3 eventos NUEVOS: Draw_77 Post-Draw,
# Destroy, CleanUp) — registro legitimo, no corrupcion.
V104_MOD = sorted([
    "CACHE.md",
    "LEARNING.md",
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


chk("modificados = 19 (10 de juego + 3 docs + 6 checks) o arbol limpio (ya commiteado)",
    mod_files == V102_MOD or mod_files == V103_MOD or mod_files == V104_MOD or mod_files == V105_MOD or (mod_files == [] and untracked == []),
    f"real: {mod_files}")
chk("nuevos sin trackear: check_v102 + LEEME_V102 (2) o arbol limpio",
    untracked == V102_UNTRACKED or untracked == V103_UNTRACKED or untracked == V104_UNTRACKED or untracked == V105_UNTRACKED or (mod_files == [] and untracked == []),
    f"real: {untracked}")
chk("cero .yy/.yyp tocados (v104: solo obj_camera.yy con sus 3 eventos nuevos)",
    not any(f.endswith((".yy", ".yyp")) and f not in ("objects/obj_camera/obj_camera.yy", "Sonicexe The Disaster 2D Remake.yyp") for f in mod_files))
chk("KAF INTACTO: ni el monitor ni KindAndFair.c en la lista",
    "kaf" not in st.lower().replace("obj_kaf_speedboobster/step_2.gml", "") and "KindAndFair" not in st)  # v103: el speedbooster SOLO cambia su centro de AUDIO (zoom de camara)
chk("tweak de la duena INTACTO: KRIS_LV_XP_NORMAL sigue en 3",
    re.search(r"#macro KRIS_LV_XP_NORMAL 3\b", rd("scripts/scr_kris_special/scr_kris_special.gml")) is not None)

hurt = rd("scripts/scr_player_hurt/scr_player_hurt.gml")
parry = rd("scripts/scr_parry/scr_parry.gml")
ksp = rd("scripts/scr_kris_special/scr_kris_special.gml")
pupst = rd("objects/obj_player_puppet/Step_0.gml")
npk = rd("scripts/net_packets/net_packets.gml")
nsg = rd("scripts/net_state_game/net_state_game.gml")
nup = rd("scripts/net_udpprocess/net_udpprocess.gml")
lcreate = rd("objects/obj_tails_projectile/Create_0.gml")
lstep = rd("objects/obj_tails_projectile/Step_0.gml")
tc = rd("betterserver-oss/disasterserver/entities/TailsProjectile.c")
gc = rd("betterserver-oss/disasterserver/states/Game.c")
ph = rd("betterserver-oss/include/Packet.h")

# ---------------------------------------------------------------------------
print("=== 2. FIX 1 — EL ZAP DEL ESCUDO ELECTRICO (solo el que la rompio) ===")
chk("el zap ya NO corre por cualquier dano: gate exeSource en el fallback",
    "else if(exeSource && instance_exists(obj_player_puppet))" in hurt)
chk("el dueno exacto del proyectil sigue PRIMERO (v98d intacto)",
    hurt.find("if(attackerNid >= 0)") < hurt.find("else if(exeSource && instance_exists(obj_player_puppet))"))
chk("filtro de bando: SOLO puppets del lado EXE pueden ser zappeados",
    "if(!(_pp.character == CHARACTER_EXE || _pp.isDemonized))" in hurt)
chk("el orden del filtro: bando primero, luego dead/hiding/inactive",
    hurt.find("if(!(_pp.globalExe || _pp.isDemonized))\n                                                        continue;")
    < hurt.find("if(_pp.isDead || _pp.isHiding || _pp.isInactive)"))
chk("el comentario del pedido (v102, auditoria de escudos) queda documentado",
    "AUDITORIA DE ESCUDOS" in hurt and "castigo SIN CULPA" in hurt)
chk("la senal del zap sigue saliendo solo con _zapNid valido",
    re.search(r"if\(_zapNid >= 0\)\s*\n\s+net_sound_emit_at\(snd_metal_stun, _zapNid\);", hurt) is not None)
chk("el escudo sigue ABSORBIENDO cualquier golpe (la rama cierra en return)",
    re.search(r"electricShieldTimer = 0;[\s\S]*?net_sound_emit_at\(snd_metal_stun, _zapNid\);[\s\S]{0,300}?\n\s+return;", hurt) is not None
    and "global.player.electricShieldTimer = 0;" in hurt)

# ---------------------------------------------------------------------------
print("=== 3. FIX 2 — EL LASER FANTASMA (ciclo con id, patron fwId) ===")
chk("TailsProjectile.c: los 3 broadcasts propios llevan el id (spawn/tick/destroy)",
    tc.count("packet_write16, tproj->id") == 3)
chk("Game.c: los 2 handlers de deflect difunden el id (viejo y nuevo)",
    gc.count("packet_write16, tproj->id") == 2)
chk("el id va AL FINAL del paquete (spawn: ultima escritura antes del broadcast)",
    re.search(r"packet_write8, tproj->charge\);\s*\n\s*/\* v102[\s\S]*?packet_write16, tproj->id\);\s*\n\tserver_broadcast", tc) is not None)
chk("Create_0: la instancia guarda projId (-1 = server viejo)",
    re.search(r"// v102 \(AUDITORIA DE ESCUDOS — laser fantasma\)[\s\S]*?projId = -1;", lcreate) is not None)
chk("receptor: el guard de instancia unica del spawn SE RETIRO",
    "Dont spawn again" not in nsg and
    re.search(r"if\(_state == 0\) // Spawn\s*\{[\s\S]*?instance_create_depth\(_xx, _yy, 0, obj_tails_projectile\);", nsg) is not None
    and not re.search(r"if\(_state == 0\)[\s\S]{0,80}instance_exists\(obj_tails_projectile\)", nsg))
chk("receptor: el spawn guarda el projId del paquete",
    "inst.projId = _pid;" in nsg)
chk("receptor: el destroy apunta a SU instancia por projId (fallback: todas)",
    re.search(r"if\(_dpid > 0\)[\s\S]*?if\(projId == _dpid\)\s*\n\s+_destroy\(\);", nsg) is not None)
chk("receptor: el deflect apunta a SU instancia por projId (fallback: la primera)",
    re.search(r"if\(_fpid > 0\)[\s\S]*?if\(projId == _fpid\)", nsg) is not None
    and "instance_find(obj_tails_projectile, 0)" in nsg)
chk("receptor: el tick por UDP (net_udpprocess) mueve SOLO la instancia con ese projId",
    re.search(r"if\(_tpid > 0\)[\s\S]*?if\(isBreaking \|\| projId != _tpid\)", nup) is not None)
chk("los enums nuevos van AL FINAL en los DOS lados y en el MISMO orden",
    ph.rstrip().endswith("CLIENT_TPROJECTILE_DEFLECT_ID,\n        CLIENT_TPROJECTILE_HIT_ID\n} PacketType;")
    or re.search(r"CLIENT_TPROJECTILE_DEFLECT_ID,\s*\n\s*CLIENT_TPROJECTILE_HIT_ID\s*\n\} PacketType;", ph) is not None)
chk("net_packets.gml espeja el enum del server (mismo orden)",
    re.search(r"CLIENT_TPROJECTILE_DEFLECT_ID,\s*\n\s*CLIENT_TPROJECTILE_HIT_ID\s*\n\}", npk) is not None)
chk("Game.c: el handler del DEFLECT_ID busca por id+tag (patron fwbolt)",
    "case CLIENT_TPROJECTILE_DEFLECT_ID:" in gc
    and re.search(r"te->id == tpid && strcmp\(te->tag, \"tproj\"\) == 0", gc) is not None)
chk("Game.c: el handler del HIT_ID valida id+tag ANTES de despawnear",
    "case CLIENT_TPROJECTILE_HIT_ID:" in gc
    and re.search(r"he->id == hpid && strcmp\(he->tag, \"tproj\"\) == 0", gc) is not None
    and gc.find("he->id == hpid") < gc.find("game_despawn(v->server, NULL, he->id)"))
chk("Game.c: los handlers VIEJOS sin cuerpo quedan (clientes v101-)",
    gc.count("case CLIENT_TPROJECTILE_DEFLECT:") == 1 and gc.count("case CLIENT_TPROJECTILE_HIT:") == 1)
chk("laser Step: el pedido de deflect usa el id con fallback al viejo",
    re.search(r"cpacket_tcp\(PacketType\.CLIENT_TPROJECTILE_DEFLECT\);\s*\n\s*if\(projId >= 0\)\s*\n\s*\{\s*\n\s*_pk = cpacket_tcp\(PacketType\.CLIENT_TPROJECTILE_DEFLECT_ID\);", lstep) is not None)
chk("laser _destroy: el HIT usa el id con fallback al viejo",
    re.search(r"cpacket_tcp\(PacketType\.CLIENT_TPROJECTILE_HIT\);\s*\n\s*if\(projId >= 0\)", lcreate) is not None)
chk("scr_parry detect: captura el projId del laser tocado y lo manda",
    "_tpId = projId;" in parry and "_tpId = other.projId;" in parry
    and "PacketType.CLIENT_TPROJECTILE_DEFLECT_ID" in parry)
chk("compatibilidad: buffer_read_s (devuelve -1 sin id) sigue siendo el lector",
    "var _pid = buffer_read_s(rbuff, buffer_u16);" in nsg)

# ---------------------------------------------------------------------------
print("=== 4. v101/v100/v99 INTACTOS ===")
m = re.search(r"function scr_parry_stun_signal[\s\S]*?\n\}", parry)
sig = m.group(0) if m else ""
chk("v101: el gate v3.0 sigue RETIRADO del stun_signal",
    "if(!(global.player.isAttacking" not in sig)
chk("v101: el dedup shockedTimer sigue",
    "if(global.player.shockedTimer > 0)" in sig
    and sig.find("if(global.player.shockedTimer > 0)") < sig.find("scr_parry_apply_stun("))
chk("v100: el pool del stun_signal sigue antes del dedup",
    sig.find("scr_kris_exe_pool_hit(0);") < sig.find("if(global.player.shockedTimer > 0)")
    and "scr_kris_exe_pool_ready()" in sig)
m1 = re.search(r"function scr_parry_negate_hit[\s\S]*?\n\}", parry)
nh = m1.group(0) if m1 else ""
chk("v100: las senales de stun siguen FUERA del throttle de FX",
    nh.find("net_sound_emit_at(snd_exe_stun, master_id);") < nh.find("static _fxLast")
    and nh.count("net_sound_emit_at(snd_exe_stun, master_id);") == 2)
m2 = re.search(r"var _hardOk = \(global\.playerControls[\s\S]*?parryLandBuffer = 0;\n\s*\}", parry)
chk("v100: el buffer general del tap sigue",
    m2 is not None and re.search(r"if\(_hardOk && keyboard_check_pressed\(scr_parry_key\(\)\)\)", parry) is not None)
m3 = re.search(r"function scr_parry_try_stun_attacker[\s\S]*?\n\}", parry)
tsa = m3.group(0) if m3 else ""
chk("v100: el dedup de try_stun baja al pool si el que cubre es Kris",
    re.search(r"if\(global\.player\.shockedTimer > 0\)\s*\{\s*\n\s*if\(_parrySonic\.character == CHARACTER_KRIS[\s\S]*?scr_kris_exe_pool_hit\(0\);", tsa) is not None)
chk("v100: throttle de 250 ms del pool_hit sigue",
    re.search(r"static _lastHit = -9999;[\s\S]*?if\(current_time - _lastHit < 250\)", ksp) is not None)
chk("v100: helper pool_ready (ringOff o espejo >= 20) sigue",
    re.search(r"function scr_kris_exe_pool_ready\(\)[\s\S]*?if\(global\.ringOff\)", ksp) is not None)
chk("v100: los OR ringOff (apply_stun + espada) siguen",
    "(_klvP >= KRIS_LV_MAX || global.ringOff))" in parry
    and "(global.ringOff || (variable_instance_exists(id, \"krisLvNet\") ? krisLvNet : 1) >= KRIS_LV_MAX)" in pupst)
chk("v99: los deflects (metal/fw/blaze) siguen en scr_parry",
    all(s in parry for s in ["PacketType.CLIENT_METALAMY_BULLET_DEFLECT", "PacketType.CLIENT_FWBOLT_DEFLECT", "PacketType.CLIENT_BLAZE_FIREBALL_DEFLECT"]))
chk("v99: la negacion cubre exeSource antes del guard de hurttime",
    "if(exeSource && (damage > 0 || sndid == snd_buble) && scr_parry_negate_hit())" in hurt)
chk("v99: la tabla de daños por asesino sigue en el puppet",
    all(re.search(r"case " + mm + r":\s*\n\s*damage = " + vv + ";", pupst) for mm, vv in
        [("EXE_EXETIOR", "50"), ("EXE_ORIGINAL", "45"), ("EXE_EXELLER", "40"), ("EXE_CHAOS", "35"), ("EXE_METALAMY", "30"), ("EXE_JINNA", "45")]))
chk("el escudo de Kris sigue DIRECCIONAL (KRIS_BLOCK_VISION -8)",
    "return _dx * _face >= KRIS_BLOCK_VISION;" in ksp)
chk("el parry sigue SOLO en tierra",
    "&& isGrounded && !isAttacking && !isSpinCharging && bounceTimer <= 0)" in parry)

# ---------------------------------------------------------------------------
print("=== 5. LLAVES BALANCEADAS (GML tocados) ===")
for f in ["scripts/scr_parry/scr_parry.gml", "scripts/scr_player_hurt/scr_player_hurt.gml",
          "scripts/net_state_game/net_state_game.gml", "scripts/net_udpprocess/net_udpprocess.gml",
          "objects/obj_tails_projectile/Create_0.gml", "objects/obj_tails_projectile/Step_0.gml",
          "scripts/net_packets/net_packets.gml"]:
    txt = rd(f)
    txt2 = re.sub(r'"(?:[^"\\]|\\.)*"', '""', txt)
    txt2 = re.sub(r"//[^\n]*", "", txt2)
    txt2 = re.sub(r"/\*.*?\*/", "", txt2, flags=re.S)
    chk(f"{f}: llaves y parens balanceadas",
        txt2.count("{") == txt2.count("}") and txt2.count("(") == txt2.count(")"))

print()
print(f"RESULTADO: {OK} OK, {FAIL} FAIL")
sys.exit(1 if FAIL else 0)
