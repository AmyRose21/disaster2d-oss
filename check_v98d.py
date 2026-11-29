#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# ============================================================================
#  check_v98d.py — v98d (STUN AL CAUSANTE + CAJAS QUE COBRAN AL DUENO DEL
#  LASER). Dos pedidos de la duena:
#   D1  ZAP EXACTO: "buscar al que causo el ataque y aplicarle el stun
#       tambien" — cuando al escudo electrico lo rompe un PROYECTIL, el
#       stun va al DUENO del laser (nid EXACTO: viaja en el paquete de
#       spawn desde siempre; net_state_game solo lo usaba para isOwner y
#       lo tiraba). Antes el zap solo contaba un puppet "atacando" cerca
#       del portador: un tirador caminando a 2000 px era invisible y el
#       escudo "no stuneaba a nadie". La deteccion por contacto/
#       cercania queda de FALLBACK (melee, hazards: attackerNid = -1).
#   D2  CREDITO DE CAJA: "si un proyectil lo destruye no cuenta para el
#       que lo destruyo... no se lo da a nadie" — CLIENT_BOX_ACTIVATE
#       gana un tercer campo (owner u16: nid del dueno del laser; 0 en
#       melee) y el server le COBRA el reward al DUENO. EXCEPCIONES
#       (regla de la duena): BOTAS = NADIE ("tener la speed activa sin
#       querer seria una pendejada" — solo la cobra quien la rompe a
#       proposito) y los monitores Kaf QUEDAN IGUAL (KindAndFair.c y el
#       Step_2 del kaf_speedboobster INTOCADOS, sin campo owner).
#  + gcc -fsyntax-only de los .c tocados (stub de enet), llaves
#    balanceadas de los GML tocados, v98b/v98c siguen intactos.
# ============================================================================
import subprocess, sys, os, re, tempfile, shutil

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
print("=== 1. ARCHIVOS TOCADOS (v98d: 12 propios + los 5 del v98c pendiente) ===")
st = run("git status --porcelain")
lines = [l.strip() for l in st.splitlines() if l.strip()]
mod_files = sorted([l[2:].strip().strip('"') for l in lines if l[:2] in (" M", "M ")])
untracked = sorted([l[2:].strip().strip('"') for l in lines if l[:2] == "??"])
V98D_MOD = sorted([
    # 11 del v98d (check_v98c.py NO: es untracked, nunca commiteado upstream)
    "betterserver-oss/disasterserver/entities/ItemBox.c",
    "betterserver-oss/disasterserver/entities/ItemBoxMap.c",
    "betterserver-oss/include/Packet.h",
    "betterserver-oss/include/entities/ItemBox.h",
    "objects/obj_itembox/Step_2.gml",
    "objects/obj_tails_projectile/Create_0.gml",
    "objects/obj_tails_projectile/Step_0.gml",
    "scripts/net_packets/net_packets.gml",
    "scripts/net_state_game/net_state_game.gml",
    "scripts/scr_collision_objects/scr_collision_objects.gml",
    "scripts/scr_player_hurt/scr_player_hurt.gml",
    # los 5 del v98c (aun sin commitear upstream cuando se empezo v98d)
    "objects/obj_player_puppet/Create_0.gml",
    "check_v98b.py",
    "worklog.md",
    "CACHE.md",
    "LEARNING.md",
])
V98D_UNTRACKED = sorted([
    "check_v98c.py", "LEEME_V98C_FIX_ESCUDO_ELECTRICO.txt",
    "check_v98d.py", "LEEME_V98D_ATRIBUCION_DEL_LASER.txt",
])
V99_MOD = sorted([
    "betterserver-oss/compilar_server.bat",
    "betterserver-oss/disasterserver/entities/BlazeFireball.c",
    "betterserver-oss/disasterserver/entities/ItemBox.c",
    "betterserver-oss/disasterserver/entities/ItemBoxMap.c",
    "betterserver-oss/disasterserver/entities/MetalAmyBullet.c",
    "betterserver-oss/disasterserver/states/Game.c",
    "betterserver-oss/include/Packet.h",
    "betterserver-oss/include/entities/ItemBox.h",
    "check_v98b.py",
    "objects/obj_blaze_fireball/Create_0.gml",
    "objects/obj_blaze_fireball/Step_0.gml",
    "objects/obj_fw_bolt/Create_0.gml",
    "objects/obj_fw_bolt/Step_0.gml",
    "objects/obj_itembox/Step_2.gml",
    "objects/obj_metal_amy_bullet/Create_0.gml",
    "objects/obj_metal_amy_bullet/Step_0.gml",
    "objects/obj_player_puppet/Create_0.gml",
    "objects/obj_player_puppet/Step_0.gml",
    "objects/obj_playerui/Draw_64.gml",
    "objects/obj_tails_projectile/Create_0.gml",
    "objects/obj_tails_projectile/Step_0.gml",
    "scripts/net_packets/net_packets.gml",
    "scripts/net_state_game/net_state_game.gml",
    "scripts/scr_collision_objects/scr_collision_objects.gml",
    "scripts/scr_parry/scr_parry.gml",
    "scripts/scr_player_hurt/scr_player_hurt.gml",
    "worklog.md", "CACHE.md", "LEARNING.md",
])
V99_UNTRACKED = sorted([
    "LEEME_V98C_FIX_ESCUDO_ELECTRICO.txt", "LEEME_V98D_ATRIBUCION_DEL_LASER.txt",
    "check_v98c.py", "check_v98d.py",
    "check_v99.py", "LEEME_V99_PARRY_Y_BALANCE.txt",
])
# v100: upstream commiteo v98c ("asuewe") + v98d ("ewe") — el vuelo se
# reduce a lo que DIFIERE del HEAD nuevo (v99 pendiente + v100).
V100B_MOD = sorted([
    "betterserver-oss/compilar_server.bat",
    "betterserver-oss/disasterserver/entities/BlazeFireball.c",
    "betterserver-oss/disasterserver/entities/MetalAmyBullet.c",
    "betterserver-oss/disasterserver/states/Game.c",
    "betterserver-oss/include/Packet.h",
    "check_v98b.py", "check_v98c.py", "check_v98d.py",
    "objects/obj_blaze_fireball/Create_0.gml",
    "objects/obj_blaze_fireball/Step_0.gml",
    "objects/obj_fw_bolt/Create_0.gml",
    "objects/obj_fw_bolt/Step_0.gml",
    "objects/obj_metal_amy_bullet/Create_0.gml",
    "objects/obj_metal_amy_bullet/Step_0.gml",
    "objects/obj_player_puppet/Step_0.gml",
    "objects/obj_playerui/Draw_64.gml",
    "scripts/net_packets/net_packets.gml",
    "scripts/net_state_game/net_state_game.gml",
    "scripts/scr_kris_special/scr_kris_special.gml",
    "scripts/scr_parry/scr_parry.gml",
    "scripts/scr_player_hurt/scr_player_hurt.gml",
    "worklog.md", "CACHE.md", "LEARNING.md",
])
V100B_UNTRACKED = sorted([
    "check_v99.py", "LEEME_V99_PARRY_Y_BALANCE.txt",
    "check_v100.py", "LEEME_V100_EL_BLOQUEO_CUENTA.txt",
])
# v101: mismos mods + los 2 del v101 (gate v3.0 retirado por la duena)
V101_UNTRACKED = sorted(V100B_UNTRACKED + [
    "check_v101.py", "LEEME_V101_CASTIGO_AUN_CON_LAG.txt",
])
# v102 (auditoria de escudos): el zap gated a la fuente + laser con id
V102_MOD = sorted([
    "betterserver-oss/disasterserver/entities/TailsProjectile.c",
    "betterserver-oss/disasterserver/states/Game.c",
    "betterserver-oss/include/Packet.h",
    "check_v98b.py", "check_v98c.py", "check_v98d.py",
    "check_v100.py", "check_v101.py", "check_v99.py",
    "objects/obj_tails_projectile/Create_0.gml",
    "objects/obj_tails_projectile/Step_0.gml",
    "scripts/net_packets/net_packets.gml",
    "scripts/net_state_game/net_state_game.gml",
    "scripts/net_udpprocess/net_udpprocess.gml",
    "scripts/scr_parry/scr_parry.gml",
    "scripts/scr_player_hurt/scr_player_hurt.gml",
    "worklog.md", "CACHE.md", "LEARNING.md",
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


# estado del arbol: limpio (commiteado) / vuelo propio / vuelo del v99
if mod_files == []:
    _estado = "arbol limpio: v98d ya commiteado upstream"
    _mods_ok = untracked == []
elif mod_files == V98D_MOD:
    _estado = "vuelo del v98d"
    _mods_ok = untracked == V98D_UNTRACKED
elif mod_files == V99_MOD:
    _estado = "vuelo del v99 (parry devuelve todo + balance)"
    _mods_ok = untracked == V99_UNTRACKED
elif mod_files == V100B_MOD:
    _estado = "vuelo del v100 (el bloqueo siempre cuenta) sobre el HEAD nuevo"
    _mods_ok = untracked in (V100B_UNTRACKED, V101_UNTRACKED)
elif mod_files == V102_MOD:
    _estado = "vuelo del v102 (auditoria de escudos) sobre el HEAD nuevo"
    _mods_ok = untracked == V102_UNTRACKED
elif mod_files == V103_MOD:
    _estado = "vuelo del v103 (cajas shrink/grow + GM2043 + bit 7 + metal amy)"
    _mods_ok = untracked == V103_UNTRACKED
elif mod_files == V104_MOD:
    _estado = "vuelo del v104 (fix zoom v103 + icono exe + botas por proyectil)"
    _mods_ok = untracked == V104_UNTRACKED
elif mod_files == V105_MOD:
    _estado = "vuelo del v105 (retrato placeholder de Kris en el lobby)"
    _mods_ok = untracked == V105_UNTRACKED
else:
    _estado = "NO RECONOCIDO"
    _mods_ok = False
chk(f"estado del arbol: {_estado} — ni un archivo de mas",
    _mods_ok and all(f in V104_MOD or f in V105_MOD or not f.endswith((".yy", ".yyp")) for f in mod_files),
    f"real mods: {mod_files} untracked: {untracked}")
chk("cero .yy/.yyp tocados (v104: obj_camera.yy; v105: registro del sprite nuevo en el .yyp)",
    not any(f.endswith((".yy", ".yyp")) and f not in ("objects/obj_camera/obj_camera.yy", "Sonicexe The Disaster 2D Remake.yyp") for f in mod_files))
chk("KAF INTACTO (regla de la duena): ni el monitor ni KindAndFair.c en la lista",
    "kaf" not in st.lower().replace("obj_kaf_speedboobster/step_2.gml", "") and "KindAndFair" not in st)  # v103: el speedbooster SOLO cambia su centro de AUDIO (zoom de camara)

lcr = rd("objects/obj_tails_projectile/Create_0.gml")
lstep = rd("objects/obj_tails_projectile/Step_0.gml")
nsg = rd("scripts/net_state_game/net_state_game.gml")
hurt = rd("scripts/scr_player_hurt/scr_player_hurt.gml")
box2 = rd("objects/obj_itembox/Step_2.gml")
coll = rd("scripts/scr_collision_objects/scr_collision_objects.gml")
nps = rd("scripts/net_packets/net_packets.gml")
pupcr = rd("objects/obj_player_puppet/Create_0.gml")
draw64 = rd("objects/obj_level/Draw_64.gml")
pkt_h = rd("betterserver-oss/include/Packet.h")
ibx_h = rd("betterserver-oss/include/entities/ItemBox.h")
ibx_c = rd("betterserver-oss/disasterserver/entities/ItemBox.c")
ibm_c = rd("betterserver-oss/disasterserver/entities/ItemBoxMap.c")
kaf_s2 = rd("objects/obj_kaf_speedboobster/Step_2.gml")
kaf_c = rd("betterserver-oss/disasterserver/maps/KindAndFair.c")

# ---------------------------------------------------------------------------
print("=== 2. EL LASER CONOCE A SU DUENO ===")
chk("Create del laser: ownerNid = -1 con su comentario v98d",
    re.search(r"^ownerNid = -1;$", lcr, re.M) is not None and "v98d" in lcr)
chk("spawn (net_state_game): inst.ownerNid = _owner — el nid que YA viajaba",
    "inst.ownerNid = _owner;" in nsg)
chk("isOwner se sigue calculando igual (no se rompio el spawn)",
    "inst.isOwner = _owner == obj_netclient.nid;" in nsg)

# ---------------------------------------------------------------------------
print("=== 3. D1 — EL ZAP STUNEA AL CAUSANTE EXACTO ===")
chk("firma: scr_player_hurt gana el 8.o param attackerNid=-1",
    "exeSource=false, attackerNid=-1)" in hurt)
chk("el comentario del param documenta para que sirve",
    "attackerNid — nid del CAUSANTE exacto" in hurt)
chk("el zap: rama de atribucion exacta ANTES de la heuristica (v102: gate exeSource en el fallback)",
    re.search(r"if\(attackerNid >= 0\)\s*\n\s*_zapNid = attackerNid;\s*\n\s*else if\((?:exeSource && )?instance_exists\(obj_player_puppet\)\)", hurt) is not None)
chk("el laser pasa su ownerNid en la llamada (attackerNid)",
    re.search(r"scr_player_hurt\(dmg, -sign\(x - global\.player\.x\) \* 4, 2, snd_hurt, spr_blood1, false, true, ownerNid\);", lstep) is not None)
chk("la heuristica v92 queda INTACTA como fallback (loop de puppets)",
    "_pp.isAttacking || _pp.isJumping || _pp.isSpinning" in hurt
    and "instance_find(obj_player_puppet, _pi)" in hurt)
chk("y sigue leyendo solo vars con default (v98c): _pp.isJumping existe en el Create del puppet",
    re.search(r"^isJumping = false;$", pupcr, re.M) is not None
    and re.search(r"^isSpinning = false;$", pupcr, re.M) is not None)
chk("la senal del stun sigue igual (net_sound_emit_at al nid del zapper)",
    re.search(r"net_sound_emit_at\(snd_metal_stun, _zapNid\)", hurt) is not None)

# ---------------------------------------------------------------------------
print("=== 4. D2 — LA CAJA COBRA AL DUENO DEL PROYECTIL ===")
chk("box Step_2: instance_place para el laser EXACTO (2+ Tails = 3 lasers vivos)",
    "var _plaser = instance_place(x, y, obj_tails_projectile);" in box2)
chk("box Step_2: envia el nid del dueno (u16, tercero)",
    "buffer_write(pack, buffer_u16, _plaser == noone ? 0 : _plaser.ownerNid);" in box2)
chk("melee (scr_collision_objects): escribe el campo u16 en 0",
    re.search(r"buffer_write\(pack, buffer_u16, 0\); // v98d: campo dueno", coll) is not None)
chk("los DOS senders usan el MISMO formato de 3 campos (nid u8, proj bool, owner u16)",
    box2.count("buffer_write(pack, buffer_u8, nid);") == 1
    and kaf_s2.count("buffer_write(pack, buffer_u16") == 0)
chk("net_packets.gml documenta el campo owner",
    "CLIENT_BOX_ACTIVATE (nid," in nps and "owner u16" in nps)
chk("Packet.h documenta el campo owner (paridad de la casa)",
    "(nid, proj, owner u16)" in pkt_h)
chk("Packet.h y net_packets.gml siguen en paridad (BOX_ACTIVATE -> BOX_STATE)",
    pkt_h.index("CLIENT_BOX_ACTIVATE,") < pkt_h.index("SERVER_BOX_STATE,")
    and nps.index("CLIENT_BOX_ACTIVATE,") < nps.index("SERVER_BOX_STATE,"))
chk("server: lee el campo (PacketRead powner u16)",
    "PacketRead(powner, packet, packet_read16, uint16_t);" in ibm_c)
chk("server: itembox_activate firma sin is_proj (pid ya resuelto)",
    "bool itembox_activate(Server* server, ItemBox* box, uint16_t pid);" in ibx_h
    and "bool itembox_activate(Server* server, ItemBox* box, uint16_t pid)\n{" in ibx_c)
chk("server: difunde el pid resuelto (ya NO is_proj ? 0 : pid)",
    "itembox_broadcast(server, 2, box, pid);" in ibx_c)

# ---------------------------------------------------------------------------
print("=== 5. LAS EXCEPCIONES DE LA DUENA ===")
chk("v104: BOTAS por proyectil YA COBRAN (duena: 'no se las da al jugador' era el BUG, la excepcion se retiro)",
    re.search(r"else if \(powner != 0\s*\n\s*&& powner != v->server->game\.exe\)\s*\n\s*reward = powner;", ibm_c) is not None
    and "target->type != ITEMTYPE_BOOTS" not in ibm_c)
chk("el veto v74 sigue: el Exe jamas cobra (reward exe = 0 en melee)",
    "(v->server->game.exe == v->id) ? 0 : v->id" in ibm_c)
chk("Kaf monitor INTACTO: CLIENT_KAFMONITOR_ACTIVATE sin campo owner",
    kaf_s2.count("buffer_write") == 2
    and "CLIENT_KAFMONITOR_ACTIVATE" in kaf_s2)
chk("KindAndFair.c INTACTO: kafbox_activate(v->id, proj) igual que siempre",
    "kafbox_activate(v->server, box[nid], v->id, proj)" in kaf_c)
chk("cliente v75 sigue: el Exe no cobra aunque el server mande su pid",
    "if(global.character == CHARACTER_EXE)" in nsg)

# ---------------------------------------------------------------------------
print("=== 6. SINTAXIS C DEL SERVER (gcc -fsyntax-only, stub de enet) ===")
stub_dir = tempfile.mkdtemp(prefix="enet_stub_")
os.makedirs(os.path.join(stub_dir, "enet"), exist_ok=True)
with open(os.path.join(stub_dir, "enet", "enet.h"), "w") as f:
    f.write("""#ifndef ENET_STUB_H
#define ENET_STUB_H
#include <stdint.h>
#include <stdlib.h>
#include <string.h>
#define ENET_HOST_ANY 0
#define ENET_PACKET_FLAG_RELIABLE 1
typedef struct { uint32_t host; uint16_t port; } ENetAddress;
typedef struct { uint8_t *data; size_t dataLength; } ENetPacket;
typedef struct ENetPeer { int dummy; uint32_t roundTripTime; uint32_t sessionID; void *data;
        uint16_t incomingPeerID; ENetAddress address; } ENetPeer;
typedef struct ENetHost { int dummy; size_t mtu; int socket; } ENetHost;
typedef struct { int type; ENetPeer *peer; ENetPacket *packet; } ENetEvent;
typedef enum { ENET_EVENT_TYPE_NONE = 0, ENET_EVENT_TYPE_CONNECT, ENET_EVENT_TYPE_DISCONNECT, ENET_EVENT_TYPE_RECEIVE } ENetEventType;
typedef int ENetSocket;
typedef enum { ENET_SOCKOPT_RCVBUF = 0, ENET_SOCKOPT_SNDBUF } ENetSocketOption;
int enet_initialize(void); void enet_deinitialize(void);
ENetHost* enet_host_create(const ENetAddress*, ...);
int enet_host_service(ENetHost*, ENetEvent*, uint32_t);
void enet_packet_destroy(ENetPacket*);
int enet_peer_send(ENetPeer*, uint8_t, ENetPacket*);
void enet_peer_disconnect(ENetPeer*, uint32_t);
void enet_peer_disconnect_now(ENetPeer*, uint32_t);
void enet_peer_reset(ENetPeer*);
ENetPacket* enet_packet_create(const void*, size_t, uint32_t);
void enet_host_flush(ENetHost*); void enet_host_broadcast(ENetHost*, uint8_t, ENetPacket*);
int enet_address_get_host_ip(ENetAddress* a, char* b, size_t c);
void enet_socket_set_option(ENetSocket, ENetSocketOption, int);
void enet_host_destroy(ENetHost*);
#endif
""")
import subprocess as sp
for f in ["entities/ItemBoxMap.c", "entities/ItemBox.c", "states/Game.c", "maps/KindAndFair.c"]:
    r = sp.run(f"gcc -fsyntax-only -w -I{stub_dir} -I./include -I./disasterserver disasterserver/{f}",
               shell=True, capture_output=True, text=True, cwd="betterserver-oss")
    chk(f"{f} compila limpio (gcc -fsyntax-only)", r.returncode == 0, r.stderr[:300])
shutil.rmtree(stub_dir, ignore_errors=True)

# ---------------------------------------------------------------------------
print("=== 7. LLAVES BALANCEADAS (archivos GML tocados) ===")
for f in ["scripts/net_state_game/net_state_game.gml", "scripts/net_packets/net_packets.gml",
          "objects/obj_itembox/Step_2.gml", "objects/obj_tails_projectile/Create_0.gml",
          "objects/obj_tails_projectile/Step_0.gml",
          "scripts/scr_collision_objects/scr_collision_objects.gml",
          "scripts/scr_player_hurt/scr_player_hurt.gml"]:
    txt = rd(f)
    txt2 = re.sub(r'"(?:[^"\\]|\\.)*"', '""', txt)
    txt2 = re.sub(r"//[^\n]*", "", txt2)
    txt2 = re.sub(r"/\*.*?\*/", "", txt2, flags=re.S)
    chk(f"{f}: llaves y parens balanceadas",
        txt2.count("{") == txt2.count("}") and txt2.count("(") == txt2.count(")"))

# ---------------------------------------------------------------------------
print("=== 8. v98b + v98c SIGUEN INTACTOS ===")
chk("v98b: el infinito sigue en (238, 15) rotado 90",
    "draw_sprite_ext(spr_counter, 8, 238, 15, 1, 1, 90, c_white, 1);" in draw64)
chk("v98b: RING_OFF sigue marcando global.ringOff = true",
    "SERVER_GAME_RING_OFF" in nsg and "global.ringOff = true;" in nsg)
chk("v98c: defaults defensivos del puppet intactos",
    re.search(r"^isJumping = false;$", pupcr, re.M) is not None
    and re.search(r"^isSpinning = false;$", pupcr, re.M) is not None)
chk("check_v98b y check_v98c parcheados: reconocen el vuelo del v98d",
    "V98D_MOD" in rd("check_v98b.py") and "V98D_MOD" in rd("check_v98c.py"))

print()
print(f"RESULTADO: {OK} OK, {FAIL} FAIL")
sys.exit(1 if FAIL else 0)
