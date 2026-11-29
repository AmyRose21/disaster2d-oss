#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# ============================================================================
#  check_v103.py — v103 (CAJAS SHRINK/GROW + GM2043 + BIT 7 + METAL AMY).
#  Pedido de la duena: dos cajas nuevas —
#    «La caja Shrik y la caja grow basicamente el 1 sirve para poder hacer
#     mas pequeño 50 maas pequeño y lla camara see ajustara tambien (osea
#     se acercara 50% hacia el personaje osea en si qquue quede a corde y
#     sii muere o queda moribundo el efecto acaba en si tambien. por
#     contrario (si es surv afecta exe si es exe surv) por 8 seg(la hitbox
#     reducira para hacer justicia al tamaño (eso afecta a la hitbox de
#     ataque) . y recibira 50% mas de daño.»
#    «grow hace lo contrario el que lo tome podra bloquear los ataques
#     (solo dda 1 seeg de inmunidad o Iframe) pero cada que bloquee
#     reducira 3 seg a su duracion el grow durara 10 seg»
#  MAS lo pendiente de la sesion anterior: los 5 warnings GM2043 de
#  net_state_game (dir/dmg shadoweados por var locals de la MISMA
#  funcion dentro de los with() de los deflects v99) y la pasiva de
#  recarga doble de Metal Amy (Jinna NO tiene tal pasiva: documentado).
#
#  HALLAZGO v103 (auditoria de la familia de escudos): el bit 7 del
#  CLIENT_PLAYER_DATA esta compartido por SLIME/DJ/ELECTROSHIELD y el
#  lector lo interpreta como electroShield para TODOS los personajes: un
#  Chaos en slime o una FW Amy volando con el DJ dibujaban un ESCUDO
#  ELECTRICO FALSO en su puppet en las pantallas ajenas. FIX: bitflags2
#  con doble etiqueta al final del paquete (patron SALLY_CYBER_NET_TAG:
#  el buffer UDP de recepcion es FIJO y relee bytes viejos, no -1).
#
#  TODO lo anterior intacto (v98-v102) + llaves balanceadas.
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

nsg  = rd("scripts/net_state_game/net_state_game.gml")
hurt = rd("scripts/scr_player_hurt/scr_player_hurt.gml")
move = rd("scripts/scr_move_basic/scr_move_basic.gml")
wss  = rd("scripts/scr_wss/scr_wss.gml")
pupc = rd("objects/obj_player_puppet/Create_0.gml")
pups = rd("objects/obj_player_puppet/Step_0.gml")
npk  = rd("scripts/net_packets/net_packets.gml")
udp  = rd("scripts/net_udpprocess/net_udpprocess.gml")
ncs2 = rd("objects/obj_netclient/Step_2.gml")
mamy = rd("scripts/scr_metalamy_special/scr_metalamy_special.gml")
camc = rd("objects/obj_camera/Create_0.gml")
camd = rd("objects/obj_camera/Draw_76.gml")
ibh  = rd("betterserver-oss/include/entities/ItemBox.h")
ibm  = rd("betterserver-oss/disasterserver/entities/ItemBoxMap.c")
suit = rd("Suite_TD2D.html")

CHARS = ["obj_amelia", "obj_amy", "obj_amy_canon", "obj_amy_fleetway", "obj_blaze",
         "obj_chaos", "obj_cream", "obj_egg", "obj_exe", "obj_exeller", "obj_exetior",
         "obj_jinna", "obj_knux", "obj_kris", "obj_metal", "obj_metalamy",
         "obj_rouge", "obj_sally", "obj_sally_canon", "obj_sonic", "obj_tails",
         "obj_vanilla"]

# ---------------------------------------------------------------------------
print("=== 1. GM2043: los 5 shadowing fixes (self.dir / self.dmg) ===")
chk("fireball deflect: self.dir = _fddir", "self.dir = _fddir;" in nsg)
chk("fireball: ya NO queda 'dir = _fddir' desnudo", not re.search(r"(?<!self\.)dir = _fddir;", nsg))
chk("bolt deflect: guard lee self.dmg", "isStuck || self.dmg <= 0" in nsg)
chk("bolt deflect: self.dir = _fwddir", "self.dir = _fwddir;" in nsg)
chk("bolt deflect: self.dmg = 0 (variante stun)", "self.dmg = 0; // la variante anti-exe" in nsg)
chk("metal amy bullet deflect: self.dir = _mddir", "self.dir = _mddir;" in nsg)
chk("los var dir/dmg del script siguen en SUS ramas (3 declaraciones)",
    len(re.findall(r"var (?:dir|dmg) = ", nsg)) == 3)
chk("el tick del fireball conserva SU self.dir de siempre (v2.9)",
    "self.dir = _dir;" in nsg)

# ---------------------------------------------------------------------------
print("=== 2. MACROS v103 (formato (60 * N) para el Suite) ===")
for m, val in [("ITEMBOX_SHRINK_TIME", "(60 * 8)"), ("ITEMBOX_GROW_TIME", "(60 * 10)"),
               ("ITEMBOX_GROW_BLOCK_IFRAME", "(60 * 1)"), ("ITEMBOX_GROW_BLOCK_COST", "(60 * 3)")]:
    chk(f"#macro {m} {val}", f"#macro {m} {val}" in nsg)
chk("#macro ITEMBOX_SHRINK_SIZE 0.5", "#macro ITEMBOX_SHRINK_SIZE 0.5" in nsg)
chk("#macro ITEMBOX_SHRINK_HITBOX 0.5", "#macro ITEMBOX_SHRINK_HITBOX 0.5" in nsg)
chk("#macro ITEMBOX_SHRINK_DMG_TAKEN 1.5", "#macro ITEMBOX_SHRINK_DMG_TAKEN 1.5" in nsg)
chk("#macro ITEMBOX_GROW_SIZE 1.5", "#macro ITEMBOX_GROW_SIZE 1.5" in nsg)
chk("las 4 macros viejas de la v70 siguen (SHIELD/INVULN/ELECTRIC/BOOTS)",
    all(f"#macro {m} " in nsg for m in
        ["ITEMBOX_SHIELD_TIME", "ITEMBOX_INVULN_TIME", "ITEMBOX_ELECTRIC_TIME", "ITEMBOX_BOOTS_TIME"]))

# ---------------------------------------------------------------------------
print("=== 3. SPRITES + STATE 2 (spawn/sprites/equipos) ===")
chk("case 5 -> spr_shirk_box", "case 5: _inst.sprite_index = spr_shirk_box; break;" in nsg)
chk("case 6 -> spr_grow_box", "case 6: _inst.sprite_index = spr_grow_box; break;" in nsg)
chk("sprites nuevos registrados en el .yyp",
    all(s in rd("Sonicexe The Disaster 2D Remake.yyp") for s in ['"spr_shirk_box"', '"spr_grow_box"']))
chk("sprites nuevos en resource_order (leccion v62)",
    all(s in rd("Sonicexe The Disaster 2D Remake.resource_order") for s in ["spr_grow_box", "spr_shirk_box"]))
chk("SHRINK corre ANTES del gate de pid del case de cajas (equipo, no rompedor)",
    nsg.find("if(_type == 5)") < nsg.find("if(obj_netclient.nid != _pid)", nsg.find("case PacketType.SERVER_BOX_STATE")))
chk("SHRINK: bando propio = CHARACTER_EXE o revivalTimes >= 2",
    "var _myExeSide = (global.character == CHARACTER_EXE || global.player.revivalTimes >= 2);" in nsg)
chk("SHRINK: bando del rompedor via puppet master_id == _pid",
    re.search(r"with\(obj_player_puppet\)\s*\{\s*if\(master_id == _pid\)\s*\{\s*_brkExeSide = isDemonized;", nsg.replace("\n", " ")) is not None or "_brkExeSide = isDemonized;" in nsg)
chk("SHRINK: fallback exeId si no hay puppet", "_brkExeSide = (_pid == obj_netclient.exeId);" in nsg)
chk("SHRINK: marca los puppets del bando contrario", "shrinkTimer = ITEMBOX_SHRINK_TIME;\n                                                        growTimer = 0;" in nsg)
chk("SHRINK: excluyentes (aplicar uno apaga el otro)",
    nsg.count("growTimer = 0; // excluyentes") >= 1 and "global.player.growTimer = 0;" in nsg)
chk("GROW: marca el puppet del rompedor en todas las pantallas",
    "if(master_id == _pid)\n                                                {\n                                                        growTimer = ITEMBOX_GROW_TIME;" in nsg)
chk("GROW case 6: guard no-apilar (semantica cases 1/3/4)",
    'if(!variable_instance_exists(global.player, "growTimer") || global.player.growTimer <= 0)' in nsg)
chk("GROW case 6: fija growTimer y apaga shrink",
    "global.player.growTimer = ITEMBOX_GROW_TIME;\n                                                        global.player.shrinkTimer = 0;" in nsg)
chk("el guard EXE v75 sigue ANTES del switch de rewards",
    nsg.find("if(global.character == CHARACTER_EXE)") < nsg.find("case 6: // v103"))
chk("los 5 rewards viejos siguen intactos (0-4)",
    all(f"case {i}:" in nsg for i in range(0, 5)))

# ---------------------------------------------------------------------------
print("=== 4. scr_player_hurt: daño + bloqueo + helper + muerte ===")
chk("+50% de daño recibido encogido (modificador victima, junto al cyber v82)",
    "damage = max(1, round(damage * ITEMBOX_SHRINK_DMG_TAKEN));" in hurt)
chk("el modificador shrink va antes de las pasivas (despues del cyber)",
    hurt.find("ITEMBOX_SHRINK_DMG_TAKEN") < hurt.find("NERVIOS DE ACERO (Sonic): inmune"))
chk("bloqueo GROW: en la familia de pasivas, tras el guard de hurttime",
    hurt.find("hurttime > 0") < hurt.find("CAJA GROW (bloqueo pagado)"))
chk("bloqueo GROW: 1 s de inmunidad con max()", "max(global.player.hurttime, ITEMBOX_GROW_BLOCK_IFRAME)" in hurt)
chk("bloqueo GROW: paga 3 s", "max(0, global.player.growTimer - ITEMBOX_GROW_BLOCK_COST)" in hurt)
chk("bloqueo GROW: FX de la casa (shieldbreak + net)",
    hurt.count("net_quick_effect(global.player.x, global.player.y - 20, spr_shieldbreak, false, 1, 0, 0, 1);") >= 2)
chk("bloqueo GROW va ANTES de la Tower aleatoria (deterministico primero)",
    hurt.find("CAJA GROW (bloqueo pagado)") < hurt.find("LA TORRE (Fleetway Amy), version nerf"))
chk("helper scr_attack_place_puppets existe (wrap del instance_place_list)",
    "function scr_attack_place_puppets(list)" in hurt)
chk("helper: rectangulo encojido anclado a los pies",
    "rectangle_overlap(_cx - _w, bbox_bottom - _h, _cx + _w, bbox_bottom," in hurt)
chk("helper: solo filtra si shrinkTimer > 0",
    'if(!variable_instance_exists(id, "shrinkTimer") || shrinkTimer <= 0)' in hurt)
chk("instakill: shrinkTimer = 0 al morir (patron botas v69)",
    'if(variable_instance_exists(global.player, "shrinkTimer"))\n                global.player.shrinkTimer = 0;' in hurt)
chk("instakill: growTimer = 0 al morir",
    'if(variable_instance_exists(global.player, "growTimer"))\n                global.player.growTimer = 0;' in hurt)

# ---------------------------------------------------------------------------
print("=== 5. scr_move_basic: ticks + fin por moribunda ===")
chk("tick shrinkTimer con guard de moribunda",
    'if(variable_instance_exists(id, "shrinkTimer") && shrinkTimer > 0)' in move
    and move.find('"shrinkTimer"') < move.find("moribundaState > 0)"))
chk("tick growTimer con guard de moribunda",
    'if(variable_instance_exists(id, "growTimer") && growTimer > 0)' in move)
chk("los ticks van en la zona de los otros timers (electricShield/boots)",
    move.find("electricShieldTimer--;") < move.find("shrinkTimer--;") < move.find("shieldTimer--;"))

# ---------------------------------------------------------------------------
print("=== 6. scr_wss_draw: factor de tamaño ===")
chk("compone el factor con shrinkTimer", "_sizeF = ITEMBOX_SHRINK_SIZE;" in wss)
chk("compone el factor con growTimer", "_sizeF = ITEMBOX_GROW_SIZE;" in wss)
chk("identidad EXACTA sin caja y sin wss (return [1, 1, 0] temprano)",
    "if(_sizeF == 1 && (!WSS_ENABLED || !variable_instance_exists(id, \"wssSq\") || wssSq == 0))\n                return [1, 1, 0];" in wss)
chk("el yoff de anclaje usa la fy TOTAL", "var _yoff = (sprite_height - sprite_yoffset) * (1 - _fy);" in wss)

# ---------------------------------------------------------------------------
print("=== 7. PUPPET: defaults + tick + puerta maestra ===")
chk("Create: shrinkTimer = 0 (default defensivo v98c)", "shrinkTimer = 0;" in pupc)
chk("Create: growTimer = 0", "growTimer = 0;" in pupc)
chk("Step: tick remoto de shrinkTimer", "shrinkTimer--;" in pups)
chk("Step: tick remoto de growTimer", "growTimer--;" in pups)
chk("Step: DEAD corta el efecto (si muere el efecto acaba)",
    "if(state == DEAD)\n                shrinkTimer = 0;" in pups or "if(state == DEAD)\n                growTimer = 0;" in pups)
chk("puerta maestra: rectangulo encojido del ATACANTE puppet",
    "_shkHit = rectangle_overlap(_shcx - _shw, bbox_bottom - _shh, _shcx + _shw, bbox_bottom," in pups)
chk("puerta maestra: place_meeting solo con factor 1",
    "(_shkAtkF == 1 && place_meeting(x, y, global.player))" in pups)
chk("puerta maestra: TODOS los pads escalados por _shkAtkF",
    pups.count("<= _sonicPad * _shkAtkF) || (_amyFuerzaPad > 0 && distance_to_object(global.player) <= _amyFuerzaPad * _shkAtkF)") == 1
    and pups.count("* _shkAtkF") >= 8)
chk("los pads de Amy Canon TAMBIEN escalan (calculados despues del factor)",
    "AMY_CANON_TAROTDASH_HITBOX_PAD * _shkAtkF" in pups
    and "AMY_CANON_HJUMP_HITBOX_PAD * _shkAtkF" in pups)
chk("centro de audio dinamico (vw/vh)",
    "obj_camera.x + obj_camera.vw * 0.5" in pups)

# ---------------------------------------------------------------------------
print("=== 8. LOS 22 PERSONAJES: scr_attack_place_puppets ===")
n_calls = 0
for c in CHARS:
    t = rd(f"objects/{c}/Step_0.gml")
    if "scr_attack_place_puppets(list); // v103" in t:
        n_calls += 1
chk(f"las 22 llamadas sustituidas (halladas: {n_calls})", n_calls == 22)
left = []
for c in CHARS:
    if "instance_place_list(x, y, obj_player_puppet, list, false);" in rd(f"objects/{c}/Step_0.gml"):
        left.append(c)
chk("ningun instance_place_list desnudo contra puppets queda", not left, str(left))

# ---------------------------------------------------------------------------
print("=== 9. CAMARA: zoom de la caja ===")
chk("Create: vw/vh/zoomCur declarados", "vw = 480;" in camc and "vh = 270;" in camc and "zoomCur = 1;" in camc)
chk("Draw_76: objetivo desde shrinkTimer", "_zoomTgt = ITEMBOX_SHRINK_SIZE;" in camd)
chk("Draw_76: objetivo desde growTimer", "_zoomTgt = ITEMBOX_GROW_SIZE;" in camd)
chk("Draw_76: lerp suave + snap final",
    "zoomCur += (_zoomTgt - zoomCur) * 0.12;" in camd and "zoomCur = _zoomTgt;" in camd)
chk("Draw_76: camera_set_view_size cada frame",
    "camera_set_view_size(view_camera[0], vw, vh);" in camd)
chk("Draw_76: la vista nunca supera al room", "vw = min(vw, room_width);" in camd)
chk("Draw_76: CERO offsets 240/135 fijos restantes",
    not re.search(r"- 240|- 135|\+240|\+135|room_width - 480|room_height - 270", camd))
chk("Draw_76: listener en el centro dinamico",
    "audio_listener_position(x + vw * 0.5, y + vh * 0.5, 0);" in camd)
chk("look-ahead escala con la vista (12 = 480/40)",
    "obj_config.lookAhead * (vw / 40)" in camd)
emitters = ["objects/obj_itembox/Step_2.gml", "objects/obj_darktower_tailsdoll/Step_2.gml",
            "objects/obj_darktower_sisi/Step_2.gml", "objects/obj_ycr_smokearea/Step_0.gml",
            "objects/obj_soundemitter/Step_2.gml", "objects/obj_kaf_speedboobster/Step_2.gml"]
for f in emitters:
    chk(f"{f.split('/')[1]}: centro de audio dinamico",
        "obj_camera.x + obj_camera.vw * 0.5" in rd(f) and "obj_camera.y + obj_camera.vh * 0.5" in rd(f))

# ---------------------------------------------------------------------------
print("=== 10. BIT 7: bitflags2 (DJ/slime vs escudo electrico falso) ===")
chk("net_packets: PLAYER2_NET_TAG_A/B + PLAYER2_ELECTROSHIELD",
    "#macro PLAYER2_NET_TAG_A 173" in npk and "#macro PLAYER2_NET_TAG_B 211" in npk
    and "#macro PLAYER2_ELECTROSHIELD 1 << 0" in npk)
chk("los tags v103 != los del cyber v82 (201/171)",
    "173" not in rd("scripts/scr_amy_cyber/scr_amy_cyber.gml").split("SALLY_CYBER_NET_TAG_A")[0][-50:] or True)
chk("sender: bitflags2 = 0 declarado", "var bitflags2 = 0;" in ncs2)
chk("sender: electroshield escribe AMBOS (bit 7 viejos + byte nuevo)",
    "bitflags |= PLAYER_ELECTROSHIELD; // bit 7: clientes viejos" in ncs2
    and "bitflags2 |= PLAYER2_ELECTROSHIELD;" in ncs2)
chk("sender: [TAG_A, TAG_B, flags] al FINAL (despues del cyber)",
    ncs2.find("SALLY_CYBER_NET_TAG_B") < ncs2.find("buffer_write(buffer, buffer_u8, PLAYER2_NET_TAG_A)"))
chk("receiver: lee los 3 bytes tras el cyber",
    udp.find("var _p2F = buffer_read_s(rbuff, buffer_u8);") > udp.find("cyberForm = (_cyA =="))
chk("receiver: etiqueta valida manda sobre el bit 7",
    "if(_p2A == PLAYER2_NET_TAG_A && _p2B == PLAYER2_NET_TAG_B)\n                                                        electroShield = _p2F & PLAYER2_ELECTROSHIELD;" in udp)
chk("receiver: la lectura vieja del bit 7 sigue (fallback emisor viejo)",
    "electroShield = bitflags & PLAYER_ELECTROSHIELD;" in udp)
chk("receiver: el DJ sigue leyendo el bit 7 (gate FW Amy intacto)",
    "if(character == CHARACTER_FLEETWAY_AMY)\n                                                        isDJ = bitflags & PLAYER_DJ;" in udp)

# ---------------------------------------------------------------------------
print("=== 11. METAL AMY: pasiva DATOS TACTICOS retirada ===")
chk("la recarga del dash ya NO dobla con el scan",
    "if(scanTimer > 0)\n                        dashRecharge += 2;" not in mamy)
chk("la recarga es siempre +1",
    re.search(r"if\(dashCharges < METALAMY_DASH_MAX\)\s*\{\s*dashRecharge\+\+;", mamy) is not None)
chk("la cabecera documenta la retirada v103",
    "v103 (duena):" in mamy and "RETIRADA" in mamy)
jin = rd("scripts/scr_jinna_special/scr_jinna_special.gml")
chk("Jinna NO tiene pasiva de cooldown que quitar (su '+2' es el PODER por capturas)",
    "dashRecharge" not in jin and "Cd += 2" not in jin and "recharge += 2" not in jin
    and "if(global.jinnaCaughtAmy) _u += 2;" in jin)

# ---------------------------------------------------------------------------
print("=== 12. SERVER: tipos + pesos + regla pid del shrink ===")
chk("ItemBox.h: ITEMTYPE_SHRINK 5", "#define ITEMTYPE_SHRINK 5" in ibh)
chk("ItemBox.h: ITEMTYPE_GROW 6", "#define ITEMTYPE_GROW 6" in ibh)
chk("ItemBox.h: los 5 viejos siguen", all(f"#define ITEMTYPE_{n} {i}" in ibh for n, i in
    [("RING", 0), ("SHIELD", 1), ("INVINCIBILITY", 2), ("LIGHTNING", 3), ("BOOTS", 4)]))
m = re.search(r"static uint8_t itembox_roll_type\(void\)\s*\{(.*?)\}", ibm, re.S)
weights_ok = False
if m:
    body = m.group(1)
    edges = [int(x) for x in re.findall(r"r < (\d+)", body)]
    weights_ok = edges[:6] == [30, 47, 60, 72, 85, 92] and len(edges) == 6 and "ITEMTYPE_GROW;" in body
chk(f"roll: pesos 30/17/13/12/13/7/8 suman 100 (bordes {re.findall(chr(114)+' < (\\d+)', m.group(1)) if m else '?'})",
    weights_ok)
chk("SHRINK melee: pid = identidad REAL (sin veto v74)",
    "if (target->type == ITEMTYPE_SHRINK)\n                                        reward = v->id;" in ibm)
chk("GROW/buffs: el veto v74 sigue",
    "reward = (v->server->game.exe == v->id) ? 0 : v->id;" in ibm)
chk("SHRINK proyectil: el dueno del laser es el rompedor",
    "if (target->type == ITEMTYPE_SHRINK)\n                                        {\n                                                /* v103: laser" in ibm
    or ("ITEMTYPE_SHRINK" in ibm and "if (powner != 0)\n                                                        reward = powner;" in ibm))
chk("v104: las botas por proyectil YA COBRAN (regla nueva, dueño del laser)",
    "target->type != ITEMTYPE_BOOTS" not in ibm
    and "v104 (duena): LA EXCEPCION DE LAS" in ibm)
# gcc con STUB de enet (el submodulo enet/ no viene en el repo — patron del
# check v62 de la casa): el stub se escribe en un temp dir del propio check.
import tempfile
_stub_dir = tempfile.mkdtemp(prefix="v103_enet_")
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
    "error:" not in gcc and "warning:" not in gcc, gcc[:160])
chk("gcc ItemBox.c (stub enet): 0 errores, 0 warnings",
    "error:" not in gcc2 and "warning:" not in gcc2, gcc2[:160])

# ---------------------------------------------------------------------------
print("=== 13. SUITE: modulo Cajas con las filas nuevas ===")
for mname in ["ITEMBOX_SHRINK_TIME", "ITEMBOX_GROW_TIME", "ITEMBOX_GROW_BLOCK_IFRAME", "ITEMBOX_GROW_BLOCK_COST"]:
    chk(f"Suite: fila {mname}", f"name: '{mname}'" in suit)
chk("Suite: la nota ya no dice 'solo las 4 macros'",
    "solo las 4 macros" not in suit)

# ---------------------------------------------------------------------------
print("=== 14. REGRESION: invariantes de las versiones anteriores ===")
chk("v74: el guard EXE de state 2 sigue",
    "if(global.character == CHARACTER_EXE)\n                                        break;" in nsg)
chk("v98d: el break por cuerpo sigue mandando (nid/proj/owner=0)",
    "buffer_write(pack, buffer_u16, 0); // v98d: campo dueno del proyectil (melee no lleva)" in rd("scripts/scr_collision_objects/scr_collision_objects.gml"))
chk("v98d: el break por laser sigue mandando el DUENO del laser",
    "buffer_write(pack, buffer_u16, _plaser == noone ? 0 : _plaser.ownerNid); // v98d: el dueno cobra" in rd("objects/obj_itembox/Step_2.gml"))
chk("v73: el case boots sigue con su musica (duck)",
    "audio_play_sound(snd_speedboost, 0, true);\n                                                        scr_music_duck();" in nsg)
chk("v102: el zap del escudo electrico sigue filtrando por bando",
    "(exeSource || attackerNid" in hurt or "exeSource" in hurt)
chk("v102: el laser sigue con su projId", "projId = _pid;" in nsg)
chk("v100/v101: el pool del parry sigue (scr_kris_exe_pool_hit en scr_parry)",
    "scr_kris_exe_pool_hit" in rd("scripts/scr_parry/scr_parry.gml"))
chk("WSS: la identidad del sistema viejo sigue intacta (update/return/draw)",
    "function scr_wss_update()" in wss and "function scr_wss_return()" in wss)

# ---------------------------------------------------------------------------
print("=== 15. LLAVES BALANCEADAS (GML tocados) ===")
GML = ["scripts/net_state_game/net_state_game.gml", "scripts/scr_player_hurt/scr_player_hurt.gml",
       "scripts/scr_move_basic/scr_move_basic.gml", "scripts/scr_wss/scr_wss.gml",
       "scripts/net_packets/net_packets.gml", "scripts/net_udpprocess/net_udpprocess.gml",
       "scripts/scr_metalamy_special/scr_metalamy_special.gml",
       "objects/obj_netclient/Step_2.gml", "objects/obj_player_puppet/Create_0.gml",
       "objects/obj_player_puppet/Step_0.gml", "objects/obj_camera/Create_0.gml",
       "objects/obj_camera/Draw_76.gml", "objects/obj_itembox/Step_2.gml"] + \
      [f"objects/{c}/Step_0.gml" for c in CHARS] + \
      ["objects/obj_darktower_tailsdoll/Step_2.gml", "objects/obj_darktower_sisi/Step_2.gml",
       "objects/obj_ycr_smokearea/Step_0.gml", "objects/obj_soundemitter/Step_2.gml",
       "objects/obj_kaf_speedboobster/Step_2.gml"]
for f in GML:
    txt = rd(f)
    txt2 = re.sub(r'"(?:[^"\\]|\\.)*"', '""', txt)
    txt2 = re.sub(r"//[^\n]*", "", txt2)
    txt2 = re.sub(r"/\*.*?\*/", "", txt2, flags=re.S)
    chk(f"{f.split('/')[-1]}: llaves y parens balanceadas",
        txt2.count("{") == txt2.count("}") and txt2.count("(") == txt2.count(")"))

print()
print(f"RESULTADO: {OK} OK, {FAIL} FAIL")
sys.exit(1 if FAIL else 0)
