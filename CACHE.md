# ============================================================================
# CACHE.md — Índice de contexto del proyecto (TD2DR "Amy Canon")
# ============================================================================
# "Modo cache" del asistente: mapa de QUE ES cada cosa del proyecto, para no
# re-explorar el repo desde cero en cada sesion. Se lee AL INICIO de cada
# sesion, junto con worklog.md (la bitacora de QUE HICIMOS y CUANDO).
#
# PROTOCOLO (para el asistente, en toda sesion futura):
#   1. Leer ESTE archivo completo + la cola de worklog.md ANTES de tocar nada.
#   2. Antes de editar codigo: buscar el modulo aqui (indice abajo) e ir
#      directo al archivo indicado. No re-explorar con grep a ciegas.
#   3. Tras aplicar un cambio: actualizar la seccion afectada de aqui, anadir
#      linea en el CHANGELOG (seccion 11) y seguir escribiendo worklog.md.
#   4. Si el usuario reporta un bug/feature nuevo: anotarlo en seccion 9
#      (PENDIENTES) en el mismo momento.
#   4b. REGLAS DE ORO del duena (2026-11-22): (1) fetch SIEMPRE al iniciar;
#       (2) zip SOLO modificados/creados vs origin/main; (3) re-analizar
#       solo archivos editados recientemente o editados por mi antes del
#       pull; (4) investigar a fondo + registrar en worklog/CACHE;
#       (5) LEARNING.md (ingles) siempre actualizado e incluido en el zip;
#       (6) verificar al 100% (incluye .yyp/.yy/.gml sin errores);
#       (7) pendiente del anti-cheat (nuevos ataques -> excepciones);
#       (8) nada se escapa al editor. Detalle completo: LEARNING.md.
#   5. Este archivo = mapa estatico (QUE ES cada cosa). worklog.md = historia
#      cronologica (QUE HICIMOS). No duplicar el worklog aqui.
#
# INDICE: 1 workspace | 2 juego | 3 cliente | 4 personajes | 5 flechas
#         6 server | 7 mods (7.1 = endings v2) | 8 convenciones | 9 pendientes
#         10 herramientas | 11 changelog
# ============================================================================

## 1. WORKSPACE /home/z/my-project
- disaster2d-oss/ ........ EL REPO DEL USUARIO (github.com/AmyRose21/
                          disaster2d-oss), clonado en la raiz del workspace.
                          La RAIZ del repo ES el proyecto GameMaker (.yyp
                          "Sonicexe The Disaster 2D Remake", 1.1.0 FINAL
                          110v): objects/, scripts/, sounds/, sprites/,
                          rooms/, extensions/... 302 objetos, 67 scripts,
                          947 sprites, 30 rooms. DENTRO vive
                          betterserver-oss/ (el server C, ver seccion 6).
                          En la raiz viven tambien worklog.md (bitacora),
                          CACHE.md (este archivo) y LEEME_ENDINGS_V2.txt.
- worklog.md ............. bitacora de TODAS las operaciones (por Task ID).
- CACHE.md ............... este archivo (mapa estatico del proyecto).
- scripts/ ............... (workspace) herramientas Python propias: NO
                          EXISTEN en este sandbox (rollback); si una tarea
                          futura necesita un aplicador/validador, hay que
                          recrearlo (el diseno exacto de cada uno esta
                          descrito en su entrada del worklog).
- download/ .............. entregables (zips) para el usuario.
- upload/ ................ archivos que sube el usuario (capturas, etc).
- skills/, tool-results/ . infraestructura del sandbox. NO tocar.
- (El material de recon original —MODDING_PLAN.md, td2dr/ con 100v y
  servers TTB— ya no existe en este sandbox; lo importante vive resumido
  en worklog Tasks 5-7.)

## 2. EL JUEGO
- Fangame "Sonic.exe: The Disaster 2D Remake" (TD2DR), dev: hander, motor
  GameMaker. Asimetrico 1 vs N: un EXE (asesino) caza a los survivors en un
  mapa con timer; los survivors sobreviven y escapan por el anillo
  (obj_bigring). Version 1.1.0 en hiatus; solo se juega en servidores
  privados (LAN / VPN: Radmin, ZeroTier).
- Flujo de partida: room_logo -> room_menu -> charselect -> room_lobby ->
  votacion de mapa -> room_<mapa> -> room_results -> (repite).
- Red SERVER-AUTHORITATIVE en C (ENet UDP + TCP). Puerto 8606, protocolo
  1101, ping maximo 250 ms (el error "Version Outdated" = ping alto).
- Estados de red (scripts net_state_*): pending, charselect, lobby, game,
  results, vote.

## 3. CLIENTE GAMEMAKER (raiz del repo: objects/, scripts/, sounds/...)
### 3.1 Nucleo del jugador
- global.player ......... el objeto del personaje LOCAL de este cliente.
- obj_player_puppet ..... como ven LOS DEMAS a tu personaje (replica por red).
   En el cliente del EXE los survivors son puppets y viceversa. Su Step_0
   aplica stuns/golpes + hacks especiales (martillo de Amy, pads de hitbox).
- obj_camera ............ camara. Todo Draw GUI dibuja restando
   (obj_camera.x, obj_camera.y); usar ceil() para nitidez.
   ZOOM v103/v104: vw/vh = tamano ACTUAL de la vista (lo leen los 7
   emitters de audio con falloff 700 como centro dinamico); zoomCur
   = lerp suave del factor. Mientras dura un shrink/grow, Draw_76
   (Pre-Draw) escribe el TRIO vista+puerto+superficie del MISMO
   tamano y Draw_77 (Post-Draw) presenta la superficie a mano (auto-
   draw off); en REPOSO cero writes (el susto de la darktower es el
   dueno de la vista). NUNCA dejar vista != puerto vivos: re-basa la
   presentacion del runner de Windows y la pantalla se descuadra
   (leccion v104, ver LEARNING).
- Otros: obj_playerui (HUD), obj_damage, obj_corpse_* (cuerpos por personaje),
  obj_revival_puppet (revivir), obj_hiding_parent (esconderse),
  obj_player_sensor{L,R,T,B,TL,TR,BL,BR} (colisiones del cuerpo),
  obj_player_warning, obj_spawnpoint, obj_exespawn.
### 3.2 Red (scripts/)
- net_client (conexion), net_packets (formato de paquetes), net_indentity,
  net_state_{pending,charselect,lobby,game,results,vote}, net_sounds,
  net_projectile, net_wrapper, net_tcpprocess, net_udpprocess.
- Objetos: obj_netclient, obj_connecting, obj_message, obj_warning.
### 3.3 Menu / lobby
- obj_menu + obj_menu_* (characters, skins, taunt, money, votekick,
  waiting, join, pet, secret...), obj_lobby_* (fire, blood, prolet, white,
  waiting, votekick, icon), obj_unlockables, obj_achivements.
- LOBBY PORTRAITS (obj_lobby/Create_0.gml `chars[]`, 22 slots = 16
  survivors + 6 killers, drawn animated at (132,230) by obj_lobby/
  Draw_0.gml:146; frame wrap modulo sprite frames — 1-frame portraits
  are 100% legal): all sprites live in folder `Gifs` (folders/Sprites/
  Main Menu/Gifs.yy — VIRTUAL: folder .yy files do NOT exist on disk in
  this repo, the .yyp `Folders` array is the only authority), texture
  group `Menus`, origin = custom (x≈center, y=height = bottom-anchored).
  v105: `spr_menu_kris` (NEW, 1 frame 214x205, same size as knux, magenta
  PLACEHOLDER png that the owner replaces from the IDE) now occupies
  chars[15]; before that Kris borrowed spr_menu_knux since v5. Info
  plates are a SEPARATE system (spr_char_info_* drawn at (1,227)).
- ADDING A NEW SPRITE BY HAND (the v105 recipe, template = any 1-frame
  portrait e.g. spr_menu_sallycanon): folder sprites/<name>/ with the
  .yy + frame png `<frameGuid>.png` + `layers/<frameGuid>/<layerGuid>.png`
  (SAME png bytes twice — GM stores it duplicated), 3 fresh UUIDs (frame
  name, layer name, keyframe id), then ONE line in the .yyp `resources`
  array at the ALPHABETICAL slot, compact style
  `{"id":{"name":"<n>","path":"sprites/<n>/<n>.yy",},},`. Do NOT add:
  resource_order (only lists manually-reordered IDE resources), texture
  group files (texturegroups/* do not exist on disk either — .yyp
  TextureGroups array is the authority), folder .yy (parent path is a
  virtual id), .bak files (GM generates them on save; repo tracks them
  for OLD sprites only).
### 3.4 Mapas (rooms) y sus gimmicks (objetos por prefijo)
- room_greenhill (ghz_*), room_angelisland (aiz_*: zipline/bush/palm),
  room_ravinemist (ravinemist_* + obj_ravintmist_shard),
  room_deserttown (deserttown_*), room_haundream (hd_*: door/hide/crystal),
  room_hideandseek2 (hn2_*), room_kindandfair (kaf_*),
  room_limpcity (limpcity_*: ojos), room_majongforest (majong_*),
  room_marijuna (marijuna_*), room_nastyparadise (nap_*: nieve),
  room_notperfect (np_*), room_volcanovalley (vv_*), room_weedzone (weed_*),
  room_dotdotdot, room_fartzone (fart_*), room_torturecave, room_act9,
  room_you_are_failure, room_youcantrun, room_pricelessfreedom,
  room_darktower (darktower_* + tailsdoll), room_shadertest.
- obj_bigring (anillo de escape) + obj_bigring_teleport, obj_blackring.
- Rings/curacion: obj_ring, obj_ring_spawner, obj_ringspawn, obj_redring,
  scr_survivor_heal/revive. V76: red ring y anillo normal son LA MISMA
  entidad server-side (Ring.c: flag `red` al 10% al azar) — comparten
  tabla de spawns (obj_ring_spawner por rid) POR DISENO. Variedad de
  spawns = memoria ult-4 en Ring.c (ver 3.4.2 v76).
- Minijuego: obj_minigame + obj_minisnoc_*.

### 3.4.1 ITEM BOX (MONITOR) SYSTEM — "Kafmonitors" (investigated 2026-11-22)
- WHAT IT IS: Sonic-style item monitors ("TV boxes"). In TD2DR they exist
  ONLY in room_kindandfair ("Kind And Fair" / KAF) — no other map uses
  them. Server-authoritative like every other map gimmick.
- THE ONE OBJECT: objects/obj_kaf_speedboobster (folder: Level Specific/
  Kind And Fair; sprite: 30x30, 2 frames: [0]=whole box, [1]=broken).
  Events: Create_0 (nid=0, isBroken=false, audio emitter w/ falloff
  250-500), Destroy_0 (frees emitter), Step_2 (=Step normal event; keeps
  emitter gain tied to camera distance AND breaks on Tails' projectile:
  CLIENT_KAFMONITOR_ACTIVATE nid+proj=true). NO Draw event: the sprite is
  drawn by GameMaker default. image_index doubles as the broken-state
  visual (no sprite change needed).
- BREAKING IT (client side, scripts/scr_collision_objects/
  scr_collision_objects.gml ~L356, inside scr_collision_objects_after()):
  player rect (x±6, y-20..y+20) vs box. Conditions to break:
  !isBroken && image_index==0 && (_isAttacking OR isBoosting).
  _isAttacking covers: EXE, Amy(+canon), Knux, Eggman, Sally(+canon),
  Sonic basic attack; Amy jump/landing (AMY_HJUMP or FALL), anyone
  spinning (isSpinning), Sally slide. EXE with invisTimer>0 CANNOT break
  boxes (anti-grief/stealth design). isBoosting players BREAK boxes on
  touch (boost chains through boxes). The LOCAL client sends
  CLIENT_KAFMONITOR_ACTIVATE (TCP): u8 nid, bool proj=false.
- SERVER (betterserver-oss/disasterserver/entities/KAFSpeedBox.{c,h} +
  maps/KindAndFair.c): kaf_init spawns 11 KafBox entities (nid 0..10),
  kaf_tcpmsg handles the CLIENT packet with AssertOrDisconnect(in_game)
  (anti-cheat: only in-game players, TCP-ordered), nid read WITHOUT
  bounds check on the wire but clamped in effect: client maps nid ->
  instance via instance_find(nid % instance_number). kafbox_activate
  broadcasts SERVER_KAFMONITOR_STATE(2, nid, pid|0) and sets timer =
  (25+rand()%5)*TICKSPERSEC. kafbox_tick: on timer end broadcasts
  state=1 (box REGENERATES/repairs: clients reset image_index=0,
  isBroken=false). kafbox_init (state 0) is the initial-sync frame.
- BOOST (the reward): handled in net_state_game.gml SERVER_KAFMONITOR_STATE
  case (~L2260): state 2 => every client marks the box broken +
  scr_audio_play_3d(snd_break) + net_quick_effect(x+15,y+15,
  spr_explosion) [NOTE: spr_explosion is NOT in global.net_effs array —
  the effect packet writes index -1, so the explosion visual is
  effectively local-only; other clients still see the broken frame].
  ONLY the client whose obj_netclient.nid == _pid (and only if
  !isBoosting already) gets: isBoosting=true, isSpinning=false,
  isJumping=false. If broken by projectile, pid=0 => nobody gets boost.
- BOOST MECHANICS (scripts/scr_move_basic/scr_move_basic.gml ~L267):
  while isBoosting && isGrounded: gspd = 12*image_xscale (fastest run
  in the game), gspd -= 0.125*sin(angle) (slope correction), xspd=
  gspd*cos(angle), yspd = gspd*-sin(angle), then RETURN (skips normal
  control: it's a forced run). effectTime=16 starts the speed-lines
  afterimage (obj Draw_0: every 3 frames spawns scr_effect_fade_quick
  clone). Boost is CANCELLED by: hitting a wall (scr_collision_basic
  xspd=0 on sens collide), springs (scr_collision_objects L171/328
  isBoosting=false), player hurt (scr_player_hurt 5x), move_basic
  clamps, per-character interactions (Knux/Rogue unstick glide,
  Sally shield drop, Eggman shield recharge, Amy canon dash cancel,
  Chaos stuckTimer reset). Amelia docs note (scr_amelia_special header):
  isBoosting is EXCLUSIVE to the boots since v2.4 — her jump no longer
  triggers it (bug: uncontrollable forced run).
- THE TIP: scr_globals.gml L132 (in-game tips array, Kind And Fair tip):
  "avoid breaking speed monitors, as they will launch you right in the
  spikes without letting you stop running until you meet a wall or get
  hurt" — the boost is a HAZARD, not a power-up, in this map's design.
- ROOM PLACEMENT: 11 instances in room_kindandfair "Instances" layer:
  (613,1122) (1810,1378) (2085,530) (2268,530) (2441,530) (2977,930)
  (3371,1234) (3477,610) (3632,610) (3792,610) (3952,610). The
  cluster (3477..3952, y=610) is a runway of 4 boxes.
- NEW ART (owner's commit 9dff8484 "up", 2026-11-21 — she is EXPANDING
  the system): 6 new sprites in folders/Sprites/Objects/Itembox/
  (registered in .yyp + resource_order, all integrity-verified: parse OK,
  frame PNGs + layer PNGs on disk, playbackSpeed 30/5, 30x30 except
  boxused 64x64 1 frame): spr_ring_box (4f), spr_shield_box (4f),
  spr_invincibility_box (2f @5fps), spr_lightning_shield_box (4f),
  spr_speedboots_box (4f, playbackSpeed 0.0 — deliberate: static icon,
  the OLD spr_kindnfair_speedboobs [2f, folder Zones/KindAndFair] still
  exists for the live object), spr_boxused (1f 64x64 — likely the
  post-break "empty box" visual). No new objects/code wired to these
  sprites yet: art-only commit. To USE them: either swap sprite_index on
  obj_kaf_speedboobster per-box-type, or clone the object per type and
  add a boxtype var to the nid/pid protocol (extend the u8 payload —
  protocol 1101 has room; mirror server entities in maps/KindAndFair.c
  kaf_init/kaf_tcpmsg; keep 11-instance nid modulo mapping).
- EXTENDING IT (the recipe): (1) new sprite folder files + .yyp +
  resource_order registration (all 3 must move together — lesson 8.17);
  (2) object variant with its own reward logic in the same
  CLIENT/SERVER_KAFMONITOR_STATE packets (add type byte after nid) OR
  new PacketType entries in net_packets.gml + include/Packet.h (they must
  stay IN SYNC, same numeric order); (3) reward application point for
  local-player effects is the net_state_game case block; (4) boxused
  sprite suggests reusing frame 1 "broken" convention with a dedicated
  empty-box sprite instead of image_index=1.

### 3.4.2 ITEM BOX v2 — random spawn + 5 types (IMPLEMENTED 2026-11-22 as v62; design above executed)
- OWNER REQUEST (v1 spec): used boxes show spr_boxused; the 5 reward types:
  ring_box = +5 rings; shield_box = Sally's shield; invincibility_box =
  invulnerability sparks; lightning_shield_box = Eggman's electric shield
  (same sprite) but stuns attacker and lasts 1 s LONGER than Eggman's;
  speedboots_box = Sonic-classic power sneakers (NOT the Kaf forced run —
  same ghosts/effect visuals OK, but controllable top-speed boost).
- RANDOM SPAWN ANSWER (her question: "how do boxes appear randomly without
  spawning inside walls or pits?"): reuse the house's own proven pattern —
  MANUAL SPAWN POINTS (obj_ring_spawner style), server picks randomly.
  NO runtime collision detection. In KAF there are 32 hand-placed
  obj_ring_spawner positions (280,1000)...(4056,1256) that are valid by
  construction. RECOMMENDED OPTION B: new obj_box_spawner object with
  ~20 hand-placed positions (owner drags them in the GM editor where she
  wants boxes; her level-design workflow is manual placement everywhere:
  32 ring spawners, 5 ringspawn, 4 spawnpoint, 4 exespawn in KAF alone).
  Server holds bool taken[N] (like game.rings[256]) and rolls every
  BOX_SPAWN_COFF=20 s while active boxes < 4 (MAX_BOXES), no boxes in
  first 15 s of round, respawn cooldown 25 s per spawner (Kaf value).
  Weights: ring 35% / shield 20% / invincibility 15% / lightning 15% /
  boots 15% (macros, editable).
- REWARD NUMBERS (exact values reused from code, all verified):
  +5 rings, capped 119 (anti-cheat disconnects at 120+ — net_state_game
  SERVER_RING_COLLECTED); Sally shield = shieldTimer 5*60 (scr_sally_special
  L223) + 60f invuln on break (scr_player_hurt L657, works for any char
  after extending the SALLY condition to any shieldTimer>0 — 1-line);
  invincibility = hurttime 3*60 (scr_player_hurt L802; 1*60 last minute;
  guard: never re-activate while hurttime>0); lightning shield =
  NEW electricShieldTimer 60*2.5 (Eggman's is 60*1.5 = +1 s longer, per
  owner request; draws spr_electroshield like obj_egg/Draw_0 L22 and
  puppet Draw_0 L235; attacker that hits the bearer gets shockedTimer=60
  in THEIR client, same side as damage; does not stack with Sally shield);
  boots = NEW bootsTimer 60*8: controllable speed (effective maxHSpeed+3,
  acc*1.5, effectTime ghosts) — explicitly NOT isBoosting (Kaf trap stays
  untouched; scr_amelia_special header lesson: isBoosting is boots-only
  by design since Amelia v2.4).
- PROTOCOL (extend, don't invent): CLIENT_BOX_ACTIVATE (was
  CLIENT_KAFMONITOR_ACTIVATE): u8 sid + bool proj, same semantics.
  NEW SERVER_BOX_SPAWN (state=3): u8 sid, u8 type, u16 sx, u16 sy —
  coordinates travel IN THE PACKET (server is the single truth of
  position; more robust than instance_find(nid%n)). SERVER_BOX_STATE
  (was SERVER_KAFMONITOR_STATE): u8 state (2=broken+reward, 1=repair),
  u8 sid, u8 type (travels every state so late joiners rebuild), u16 pid.
  All TCP + AssertOrDisconnect(in_game): identical anti-cheat surface
  (golden rule 7); cheaters can at most re-break a broken box = no-op.
  CRITICAL: net_packets.gml (210 entries) and include/Packet.h (212)
  MUST stay in the same numeric order — new PacketTypes go at the end of
  BOTH in the same commit (protocol 1101 breaks silently otherwise).
- CLIENT OBJECT: new obj_itembox (clone of obj_kaf_speedboobster pattern:
  Create sid/type/isBroken/audio emitter falloff 250-500, Step emitter
  gain + tails-projectile break with proj=true, NO Draw event, sprite per
  type: spr_ring_box / spr_shield_box / spr_invincibility_box /
  spr_lightning_shield_box / spr_speedboots_box, broken → spr_boxused).
  Body-break stays centralized in scr_collision_objects_after (~L356):
  same rect (x±6, y-20..y+20), same _isAttacking conditions (all
  characters covered), EXE invisible cannot break (anti-grief kept),
  isBoosting players break on touch. Reward applied ONLY in
  net_state_game case (local pid match, same guard pattern as boost).
- SERVER ENTITY: clone Ring.c pattern into entities/ItemBox.c + extend
  kaf_init/kaf_tcpmsg in maps/KindAndFair.c (fields: sid, type, timer,
  activated; spawn roll = rand()%free_spawners with goto-gen retry,
  EXACTLY Ring.c ring_init's loop). Lazy vars convention (coyoteTimer
  pattern) for electricShieldTimer/bootsTimer — do NOT touch ~20 Create
  events of characters.
- ROOM: obj_box_spawner instances hand-placed (Option B). AVOID the Kaf
  boost runway (y=610, x 3477-3952) so the trap is not reward-stacked.
  KAF room is 4352x1536; solids are obj_solid_block/2 (spr_block 128x128,
  collisionKind 0 = full-bbox), 70 spikes, 61 blocks, 32 ring spawners.
- IMPLEMENTATION ORDER (4 phases, each independently testable):
  F1 object+protocol (one hand-placed box: break→+5 rings→respawn);
  F2 spawners+server roll; F3 the 5 reward types (touches the 2 most
  sensitive files: scr_player_hurt + scr_move_basic — golden rule 6
  full power + check_vXX.py validator per house convention); F4 balance
  macros + LEEME + CACHE update + live full-game test.
- OPEN DECISIONS LEFT TO OWNER: box count (proposed 4 live), spawn
  interval (proposed 20 s), exact ~20 spawner positions (her level
  design), boots jump-boost (proposed NO), lightning shield persist
  after box break (proposed YES, 2.5 s is short anyway).

- IMPLEMENTATION v62 (same day, 2026-11-22): ALL 4 phases landed in one pass.
  Deliverables: obj_itembox (Create/Step_2/Destroy + .yy, folder Spawners,
  registered in .yyp between obj_hn2_slope2/obj_jack_in_the_box); entities
  ItemBox.h/.c (broadcast carries state/nid/type/pid/sx,sy — server is the
  only truth of position; timer<0 alive, countdown 25+rand(5) then entity
  dies; activate idempotent); KindAndFair.c kaf_tick (18 hand-placed
  spawners in kaf_itembox_spawns[] derived from ring-spawner ground
  heights, off the Kaf boost runway; roll every 20 s after first 15 s,
  max 4 alive; weights 35/20/15/15/15 via itembox_roll_type; goto-gen
  over free spawners exactly Ring.c pattern; Maps.c entry now uses
  kaf_tick — declared in KindAndFair.h; CMakeLists has ItemBox.c).
- Protocol: CLIENT_BOX_ACTIVATE + SERVER_BOX_STATE appended AT THE END of
  BOTH enums (verified 184=184 positional sync). SERVER_BOX_STATE states:
  3=spawn / 2=broken+reward to pid / 1=ready. Client case in net_state_game
  (before SERVER_NAPBALL_STATE): spawn creates/reuses obj_itembox at
  (sx,sy) with sprite by type; broken switches to spr_boxused + 3D break
  + explosion; ONLY pid client applies reward: ring +5 capped 119 /
  shield shieldTimer = ITEMBOX_SHIELD_TIME macro (v71: TRULY works for
  ANY char — guarded set in net_state_game, generic tick in
  scr_move_basic EXCEPT Sally/SallyCanon/Rouge whose specials own the
  full cycle, generic consume in scr_player_hurt, bubble overlay in all
  22 Draw_0, PLAYER_SALLYSHIELD bit sent for every character and written
  unconditionally on the puppet; before v71 it CRASHED on every char
  except Sally/SallyCanon/Rouge), invincibility hurttime 3*60 (guard:
  only if hurttime<=0), lightning electricShieldTimer 60*2.5 (lazy var),
  boots bootsTimer 60*8 (lazy var) + snd_spring.
- Body-break: scr_collision_objects block cloned from Kaf L356 (same rect
  x±6/y±20, same _isAttacking character list, isBoosting breaks on touch,
  EXE invisible cannot) but sends CLIENT_BOX_ACTIVATE with the ITEMBOX nid.
  Tails-projectile break copied in obj_itembox/Step_2.gml (proj=true,
  nobody collects).
- Electric shield visuals: all 22 character Draw_0.gml got the 2-line
  overlay (pattern obj_egg/Draw_0 L22, lazy-var guard). Puppet side:
  NEW bit PLAYER_ELECTROSHIELD shares bit 7 with PLAYER_SLIME (safe:
  slime is Chaos-EXE-only, electroshield is survivor-only — same
  non-collision argument as PLAYER_DJ; byte passes through Game.c
  untouched). obj_netclient/Step_2 sets it while electricShieldTimer>0;
  net_udpprocess reads it into puppet.electroShield; puppet Draw_0 draws
  the same spr_electroshield overlay after the character switch.
- Electric shield STUN on attacker: the house channel for victim->attacker
  stun is net_sound_emit_at(snd_metal_stun, attacker_nid) (shouldPlay=true
  targeted CLIENT_SOUND_EMIT — EXACTLY scr_parry_stun_signal's pattern
  with snd_exe_stun). Receiver added in net_state_game CLIENT_SOUND_EMIT:
  if sid==snd_metal_stun and I'm EXE/demon attacking (isAttacking or
  isJumping or isSpinning) and not already stunned: shockedTimer=60,
  knockback -3/-2, shockparticle quick effect + snd_exe_stun. Victim side
  (scr_player_hurt): electricShieldTimer>0 consumes the shield, 60f
  i-frames, shockparticle broadcast, finds nearest attacking puppet
  within 64px for the nid, sends the targeted signal.
- Boots: scr_move_basic ticks electricShieldTimer/bootsTimer BEFORE the
  isBoosting block (independent: NOT the Kaf forced run); boots set
  effectTime=16 so the EXISTING ghost-trail (PLAYER_EFFECT bit + all 22
  Draw "effectTime % 3" fades + puppet fade ghosts) just works, zero new
  draw code. Speed: flat-run caps left/right now use _capH/_acc computed
  per frame (maxHSpeed+3, acc*1.5 while bootsTimer>0); slopes/friction
  untouched. CONTROL TOTAL kept: no forced gspd, brakes when the player
  wants (explicitly NOT isBoosting — Amelia v2.4 lesson stands).
- Owner-bug fixed on arrival: commit 0f989734 had spr_invincibility_box
  in .yyp but MISSING from resource_order (8.16 failure mode: sprite
  invisible in editor). Inserted entry (order 6, before spr_kris_attack1
  _air1 alphabetically among present names).
- check_v62.py: 34-assert validator (enum sync 184=184 + tail order,
  object files + yyp registration, case states + all 5 reward values +
  pid-only guard + sprites/boxused, collision rect + anti-grief,
  server files + weights + goto-gen + in_game + idempotente, bit macro +
  emitter + receiver + puppet overlay + hurt block, boots caps/acc/
  ghosts, 6 sprites in yyp+resource_order). ALL OK. Also ran: brace
  balance on 12 modified GML files (all balanced) and gcc -fsyntax-only
  on ItemBox.c/KindAndFair.c/Maps.c (clean; Log.h RAssert-if expansion
  artifacts are pre-existing — identical on untouched Ring.c... note
  Ring.c baseline shows 0 because it doesn't use PacketCreate at
  top-level statement position; the 7 Log.h errors on ItemBox.c match
  the KAFSpeedBox.c pattern with stdlib included).
- FIX POST-ENTREGA (2026-11-22 mismo dia, reporte de la dueña con el
  build MSVC real): ItemBox.c linea 25 C2059/C2449 — habia envuelto
  PacketCreate/PacketWrite en un RAssert(...) exterior. Esas macros YA
  expanden a RAssert(...) (Packet.h L429-433, Log.h L52), asi que
  RAssert(if(...)) no compila. Corregido al patron exacto de la casa
  (KAFSpeedBox.c L8/Ring.c L31: PacketCreate/PacketWrite desnudos);
  verificado gcc -fsyntax-only -I include (con stub enet) = 0 errores en
  ItemBox.c/KindAndFair.c/Maps.c. La nota previa sobre "7 errores de
  Log.h en ItemBox.c" era ESTE bug mal diagnosticado (no un artefacto
  preexistente): KAFSpeedBox.c no lo mostraba porque nunca anido. ZIP
  v62_itembox reempaquetado con el fix + LEEME nota FIX POST-ENTREGA.
- FIX POST-ENTREGA 2 (LNK2019 reportado por la duena con el build MSVC):
  itembox_uninit estaba declarado en ItemBox.h y referenciado por el
  macro MakeItemBox pero NUNCA definido en ItemBox.c -> linker sin
  resolver desde KindAndFair.obj (kaf_tick expande el macro). Definido
  (silencioso, NULL-convenio invertido: Ring.c define uninit, KafBox
  pasa NULL — itembox necesita definido porque el macro lo nombra).
  Bonus del diagnostico: al expirar la rota ahora se difunde
  SERVER_BOX_STATE state=4 despawn y el cliente DESTRUYE la instancia
  boxused (net_state_game bloque _state==4 antes del _state==1);
  antes quedaba colgada indefinidamente si ese nid no re-salia
  sorteado. Packet.h comment actualizado con el state 4. Verificacion
  END-TO-END nueva: no solo sintaxis — gcc -c de ItemBox.o/
  KindAndFair.o/KAFSpeedBox.o reales + LINK con stubs de infra
  (packet_new, server_broadcast, game_spawn/find, map_*) = 0
  undefined references (scripts/link_check_v62.c + link_stubs_v62.c
  guardados). check_v62.py 50/50 OK tras el cambio de cliente.
- v63 (mismo dia, pedido de la duena tras probar la v62: "algunas cajas
  estaban en el aire... se me ocurrio una idea"): 4 reglas suyas ->
  implementadas todas:
  (1) GRAVEDAD: obj_itembox nace CAYENDO (grounded=false, vspd con la
  gravedad de entidades de la casa 0.2 — patron obj_darktower_sisipart)
  y el Step_2 la clava en obj_floor_parent con polvo scr_effect_quick.
  (2) NUNCA-REPETIR: itembox_last_spawner veta el spawner del roll
  anterior (goto-gen con free_count>1).
  (3) RESIDUO GIGANTE (bug real): spr_boxused 64x64 con contenido
  abajo (y 32-63, midido con PIL: bbox opaco 64x32) vs cajas 30x30 ->
  Create pone image_xscale/yscale 0.47 y el state 3 las resetea (el
  residuo ocupa ~30px como la caja).
  (4) ZONAS = ring spawners FILTRADOS (derive_spawns_v63.py sobre
  room_kindandfair.yy real): de 32 quedaron 9 — descartados los altos
  (y<900: fila 496/537), sin-suelo-en-400px (abismo real: 280,1000 /
  640,1064 / 680-728,924 / 1832-2024,1328 / 2916,952 / 3068,1168 /
  3556,1240), con-resorte-cerca (680,924 vs obj_bspring_right 640,952,
  radio 48) y redundantes (<96px). Tabla final +24px offset de la fila
  de anillos: (1104,940)(2792,956)(2992,1168)(3240,1240)(4080,1256)
  (1132,1276)(2560,1376)(2656,1376)(1296,1388).
  (5) TP SI TRAMPOLIN/ABISMO: nuevo paquete CLIENT_BOX_RELOCATE(nid) al
  FINAL de los DOS enums (186=186 sync, enum_sync_v63.py con strip de
  comentarios /* */ — el check v62 contaba items dentro de comentarios
  y por eso daba 324 vs 333: falsos positivos); handler KindAndFair.c
  marca box->relocated (nuevo campo bool en ItemBox.h, MakeItemBox
  pasa 0 extra); kaf_tick fuerza timer=0 en las relocated (mueren via
  uninit=state 4) y el MISMO tick sortea el reemplazo. Cliente:
  report_relocate() method en Create (cpacket+send, reported 1x,
  visible=false), Step reporta si place_meeting(obj_spring_parent) o
  fuera de room. Rotura (cuerpo y proyectil) solo grounded && !reported.
  Verificado: gcc+LINK REAL 0 undefined, GML balanceado, check_v63.py
  TODO OK (v2+v3, 64 checks), enum 186=186.
- v64 (mismo dia, tras capturas de la duena en juego real: "salen debajo
  de tierra... la caja se ve diminuta" — VLM midio la viva a ~16px vs
  ~24px que debe, flotando/mal ubicada; la rota OK): DOS bugs medibles:
  (A) el 0.47 del residuo se ponia en Create -> TODAS las cajas vivas
  diminutas; (B) derive asumiendo tiles de suelo 64x64 cuando spr_block
  es 128x128 (yy_sprite_parse) -> suelo corrido 64px -> cajas bajo
  tierra. FIX: Create/state3 escala 1.0 en la viva; SOLO state2 (rota)
  pone image_xscale/yscale 0.47 + y -= 15 (contenido del boxused vive
  en y 32-63: residuo visible ~30x15 en la mitad superior del hueco,
  matematica validada por script); tabla re-derivada con derive_spawns_
  v64.py (tiles 128, y = top_suelo - 30 = APOYADA, x+24 re-verificado
  en el x final): 13 zonas (vuelve 304,994 que la v63 descarto por
  falso abismo del tile corrido; la 704,924 recupera suelo a 128px);
  Step del aterrizaje: tras el while retrocede+30 (se apoya con la
  BASE), polvo en y+30. Verificado: gcc+LINK 0 undefined, check_v64.py
  TODO OK (66 checks: escala 1.0 viva en codigo real sin comentarios,
  residuo 0.47+y-15, tabla 13 con 304,994/728,922/1296,1378).
- v65 (tras captura 660x480 de la duena: CERO cajas visibles; los 2
  monitores grises con estatica son TV del shelter obj_angleallower
  spr_red 32x32, decorativos — VLM 2 rondas: sin icono, marco gris,
  ~70px escalados): dos bugs reales: (A) Step_2 v64 tenia "y += 30"
  tras el while(place_meeting) y-=1 -> caja ENTERRADA 30px bajo la
  superficie = invisible ("salen debajo de la tierra"); (B) derive v64
  aplicaba +24 en x SIEMPRE -> 6/13 zonas con x final fuera del ancho
  del solido -> caja cayendo al vacio en bucle de RELOCATE (por eso
  tampoco se veian). FIX: Step_2 sin el +=30 (while apoya exacto,
  polvo en y+30); derive_spawns_v65.py con ground_below (top a 0..64px
  bajo el anillo, tiles 128 reales) y x condicional (+24 solo con
  suelo en x final, si no columna del anillo): 15 zonas, verificacion
  final 0 sin suelo (recupera 1188/1412 injustamente descartadas).
  Verificado: gcc+LINK 0 undefined, check_v65.py TODO OK (68 checks:
  tabla 15 con 1188/1412/3068 sin 3092, sin "y += 30" en codigo real,
  polvo y+30). El zoom visual de la captura: TV 32px se ve ~70px ->
  escala ~2.2; nuestras cajas 30px se veran ~66px en pantalla.
- v66 (captura 144x144 de la duena, VLM x4 + pixeles): (A) residuo
  rota FLOTABA ~15px sobre el suelo — el "y -= 15" del estado 2 en
  net_state_game.gml estaba INVERTIDO: contenido spr_boxused (filas
  32-63) a escala 0.47 cae en local y 15-30 del area de 30px = YA
  apoya; fix = quitar el -=15 (solo 0.47 + grounded). (B) 2 cajas en
  un slot: used[] del roll solo marcaba vivas (timer<0) — rota en
  countdown (residuo 25-30s) liberaba su spawner; fix = used[] marca
  TODA entidad existente + sin re-freesado del relocated ("zona OTRA"
  estricta). check_v66.py TODO OK (73 checks); gcc+LINK 0 undefined.
- v67 (sim C real de 2 rondas): RE-ENTRADA a Kind sin cajas para
  siempre — UB en kaf_tick: "ItemBox boxes[N]" por VALOR castearlo a
  (Entity**) (game_find escribe PUNTEROS) y leer boxes[i].timer/.nid
  in-place = basura; en MSVC alive puede leer >=4 -> roll bloqueado
  para siempre (y used[] leia nid falsos -> slots fantasma). Fix:
  ItemBox* boxes[] + -> (patron de la casa, igual que kaf_tcpmsg).
  Extra cliente: state 1 re-difusion crea la instancia faltante como
  ROTA (boxused 0.47) si no existe. Sim: antes nid=0/timer=0/pos=(0,0)
  en todas (UB directo); con fix 4-6 cajas por ronda rompiendo cada
  30 s. check_v67.py TODO OK (79 checks).
- v68 (duena: "hay que aplicarselo a todos los mapas" + reglas de oro
  1-8): SISTEMA CENTRAL ItemBoxMap.c/.h (roll + ACTIVATE/RELOCATE) para
  TODOS los mapas con tabla auto-generada ItemBoxSpawnTables.c
  (derive_spawns_all_v68.py: semillas obj_ring_spawner, suelo real =
  familia obj_floor_parent resuelta por CADENA DE PARENTS dinamica con
  dims del sprite escalado; Torture Cave/Haunting Dream = mega-sprites
  de colision per-pixel leidos del PNG (verde 0,255,27 / amarillo
  251,242,54); vetos resorte/hazard 48px, nada de fila alta 40%,
  dedupe 96x64, y=top_suelo-30). 25/25 mapas (min 3, total 262).
  Hooks en states/Game.c (el REAL de CMake; el disasterserver/Game.c
  de la raiz es copia vieja QUE NO COMPILA — no tocar): checkstart ->
  itemboxmap_init (reset por ronda EXPLICITO, sin heuristicas de
  elapsed), state_tick -> itemboxmap_tick, handletcp ->
  itemboxmap_tcpmsg (packet_seek(0) tras el tcp_msg del mapa).
  KindAndFair.c vuelve a stock (KafBox monitors; tabla v65 = mapa 7
  en el dispatch). Sim multimap 10/10 rondas OK (5 mapas x 2,
  rompiendo cada 30 s) + link 0 undefined + check_v68.py TODO OK
  (30 checks). NUEVOS ARCHIVOS DE CONOCIMIENTO: LEARNING.md (ingles,
  regla 5) + CACHE.md en ingles pendiente de migrar seccion por
  seccion (se mantiene comoindice bilingue).
- Known deltas vs design doc (doc said "extend KAFMONITOR pair"; final
  choice was a cleaner NEW pair + activation kept as new CLIENT_BOX_
  ACTIVATE — same semantics, no versioning ambiguity between states with
  and without type byte): SERVER_BOX_STATE is new (not KAFMONITOR
  renamed); state 1 'ready' kept for re-broadcast only.
- v69 (BOT AUDIO, entregada como zip v69 — el repo de GitHub aún NO la
  tiene): snd_speedboost.ogg (owner upload 6977f00a, 32.8 s) suena en
  LOOP durante las botas y la música del nivel se silencia con el
  método del anti-camping (obj_player_warning: duck
  audio_sound_gain(global.music, 0, 2000) / restore
  audio_sound_gain(global.music, obj_config.musicVolume * 0.1, 500)),
  vía helpers scr_music_duck/scr_music_unduck en scripts/scr_music/
  scr_music.gml (guard global.music == -1). Fin del efecto en 4
  caminos (todos restauran): expiración natural (scr_move_basic, frame
  exacto), muerte (scr_player_instakill resetea bootsTimer + stop +
  unduck), LMS (SERVER_GAME_LMS antes de la canción del show), fin de
  ronda (SERVER_RESULTS antes de room_goto). snd_speedboost en
  global.sfxList (slider SOUND VOLUME en vivo). Archivos: scr_music,
  net_state_game, scr_move_basic, scr_player_hurt, scr_menu_more.
  NET: cero paquetes nuevos (regla 7 limpia).
- v70 SUITE CAJAS (owner: "añade al suite la opcion para configurar el
  tiempo de las cajas (speed y invulnerabilidad)"): the four reward
  durations are now MACROS at the top of scripts/net_state_game/
  net_state_game.gml (GM convention: ALL ~745 repo macros live at file
  level, never inside a function): ITEMBOX_SHIELD_TIME (60*5),
  ITEMBOX_INVULN_TIME (60*3), ITEMBOX_ELECTRIC_TIME (60*2.5),
  ITEMBOX_BOOTS_TIME (60*8). The four case literals in switch(_type)
  now assign the macros. SUITE_TD2D.html gains a NEW module "📦 Cajas"
  (Sistema category, data-mod="boxes"): reads net_state_game.gml,
  renders 4 .cdrow rows (slider+number in SECONDS, house CSS), edits
  via AnimCore.setMacro (preserves (60 * N) format), syncs to
  S.pendingFiles/S.edits, writes via T.writeEdits (backup
  _backups_animeditor + undo), re-enters via S.onAfterWrite chain,
  discards via T.discardModulePending (Bx.ready=false re-reads disk).
  NOTE hurttime: the box grants the SAME i-frame timer the standard
  hit uses, but this macro only feeds the BOX value (the hit's own 60
  in scr_player_hurt is untouched).

- v73 (2026-11-23, feedback de la duena) — 2 reglas nuevas sobre este
  sistema:
  (A) EXE DENIAL: "los Exes no podran obtener buff pero si pueden
      destruir las cajas negandole el buff al que esta pasando por
      ahi". Server-side (la capa que manda, regla 7):
      ItemBoxMap.c CLIENT_BOX_ACTIVATE calcula
      uint16_t reward = (v->server->game.exe == v->id) ? 0 : v->id;
      (game.exe = peer id del Exe de la ronda, expresion exacta de
      Lib.c disaster_server_peer) y itembox_activate difunde el
      break con pid 0 = NADIE cobra (el convenio que ya existia para
      breaks por proyectil de Tails: peer ids empiezan en 1, Server.c
      v->id = incomingPeerID + 1, peer_msg rechaza id 0 => pid 0
      nunca coincide con un cliente real). El Exe rompe atacando
      (scr_collision_objects SIN cambios: EXE en la lista de ataque,
      invisible sigue sin poder — anti-grief) y todos ven la caja
      romperse; nadie aplica el buff. v74: los monitores Kaf de
      KindAndFair.c QUEDAN FUERA del veto (orden de la duena) —
      KindAndFair.c byte-a-byte intacto; quien rompe un monitor Kaf
      cobra el boost, Exe incluido, como siempre. Cliente (defensa en
      profundidad contra binarios mezclados viejo/nuevo):
      net_state_game.gml tiene 1 guarda nueva if(global.character ==
      CHARACTER_EXE) break; justo tras el check obj_netclient.nid !=
      _pid, SOLO en el case SERVER_BOX_STATE state 2 (rewards de
      caja); la seccion SERVER_KAFMONITOR_STATE queda SIN guarda
      (KAF original). CHARACTER_EXE lo
      comparten las 6 variantes de killer (Original/Chaos/Exetior/
      Exeller/MetalAmy/Jinna: global.exeCharacter lleva la variante).
      Cero paquetes nuevos / protocolo intacto.
  (B) FIX INMUNIDAD: "si el jugador obtenia otra inmunidad (cajas
      invulnerable) no se reiniciaba la duracion max". El case 2 del
      reward tenia guard if(global.player.hurttime <= 0) (patron
      !ya-activo del boost Kaf) => con CUALQUIER inmunidad vigente
      (otra caja o los i-frames del golpe de 180f) la caja nueva se
      gastaba en vacio. Ahora la asignacion es incondicional:
      global.player.hurttime = ITEMBOX_INVULN_TIME (= 60*6.25 = 375f)
      — cada caja invulnerable SIEMPRE reinicia al maximo. Los cases
      1/3/4 (escudo/electrico/botas) CONSERVAN su guard !ya-activo
      (semantica intencional de la casa: no apilan ni refrescan).
  (C) v103 (SHRINK/GROW — 2026-11-29, ver changelog y
      LEEME_V103_SHRINK_Y_GROW.txt): tipos 5 (shrink, spr_shirk_box)
      y 6 (grow, spr_grow_box). SHRINK = ANTI-equipo (equipo contrario
      del rompedor, "viceversa" de la duena: el server manda el pid
      REAL aunque rompa el Exe — ojo, EXCEPCION a la regla v74-A que
      sigue intacta para buffs/grow); pesos nuevos 30/17/13/12/13/7/8
      (itembox_roll_type, ItemBoxMap.c). Macros nuevas en
      net_state_game: ITEMBOX_SHRINK_TIME/SIZE/HITBOX/DMG_TAKEN y
      ITEMBOX_GROW_TIME/SIZE/BLOCK_IFRAME/BLOCK_COST (el Suite las
      edita, modulo Cajas ahora 8 filas). Escala via scr_wss_draw
      (factor compuesto), camara via obj_camera.vw/vh (los 7 emitters
      de audio siguen el centro), hitbox de ataque via la puerta
      maestra del puppet (rectangulo a pies + pads escalados por
      _shkAtkF) + scr_attack_place_puppets (helper en
      scr_player_hurt.gml; el instance_place_list identico de los 22
      personajes ahora lo llama), dano via modificador de victima,
      bloqueo grow via familia de pasivas, timers tickeados en
      scr_move_basic (fin por moribunda) + instakill (fin por muerte)
      + puppet Step (tick visual + DEAD). EXCLUYENTES entre si.

### 3.5 Killers NPC / eventos de mapa (NO son el jugador EXE)
- obj_exeller (+ obj_exeller_clone = CLONES del exe: atacan y NO son
  obj_player_puppet => mi flecha roja los ignora por diseno), obj_exetior
  (+ stompballs), obj_chaos, obj_granny, obj_rmzsonic, obj_abyss,
  obj_darktower_tailsdoll, obj_eggstatue/obj_eggtrack (rastreador del exe).
### 3.6 Extensiones (extensions/)
- MultiClient (v1.1.6) ... post_run_step.bat/.sh: al compilar desde
                          GameMaker lanza N instancias del juego (opciones
                          de extension: Number_Of_Clients, proxy). Asi se
                          prueban 2 ventanas en la misma PC (junto con
                          allow_duplicate_ip:true del server, seccion 6).
- disnet ................. DLL/SO de red del juego (disnet.dll +
                          libdisnet.so + fuente Android).
- disasterserver/, data/ . (auxiliares del proyecto).

### 3.7 SQUASH & STRETCH — WSS v72 (port del mod Lua de SRB2, 2026-11-23; RETUNED v73, ENTREGADO EN v74)
- scripts/scr_wss/scr_wss.gml = TODO el sistema (4 funciones + 16 macros
  WSS_*): scr_wss_update (jugador local, la engancha el FINAL de
  scr_collision_basic — los 22 personajes la llaman desde su Step_0
  despues de resolver el suelo), scr_wss_puppet_update (puppets,
  enganchada en obj_player_puppet/Step_0 antes del bloque f2 de Sally
  Canon), scr_wss_return (vuelta al reposo, compartida) y scr_wss_draw
  (devuelve [fx, fy, yoff]; identidad [1,1,0] si wssSq==0/apagado/sin
  datos => el draw queda bit-a-bit igual).
- QUE HACE: el cuerpo se estira al despegar (salto/pendiente) y se
  aplasta al aterrizar (impacto = ultimo yspd en el aire), con vuelta
  sharp/smooth/jelly. Estilos por macro (como el Lua): STRETCH Classic
  (flanco de despegue + justJumped para el coyote) / Airflow (continuo
  por |yspd|); SQUASH Landing (impacto) / State (cambio de sprite en
  suelo, salta bola/carga/aterrizaje) / Speed (postura por |gspd|,
  saturando en WSS_SPEED_FULL=12, asignacion absoluta como el Lua);
  RETURN Sharp/Smooth (decay 0.10)/Jelly (muelle
  K=0.035 D=0.88, overshoot -0.138 (~31% de la amplitud, misma
  proporcion que v72), 3 cruces, 60 frames — calibrado por
  simulacion).
- v73/v74 RETUNE (feedback: "la caida se nota un poco pero el salto y
  lo demas no se nota mucho"; la v73 nunca se aplico — v74 la entrega): WSS_STRETCH_MAX 0.35->0.45,
  WSS_TAKEOFF_GAIN 0.045->0.085, WSS_AIRFLOW_GAIN 0.030->0.055,
  WSS_SQUASH_MAX 0.30->0.42, WSS_IMPACT_GAIN 0.030->0.050,
  WSS_STATE_SQUASH 0.18->0.24, WSS_SMOOTH_DECAY 0.12->0.10.
  Numeros nuevos (salto jumpForce 7): estiron 0.450 (SATURA el tope;
  antes 0.315), visible frame 1: 0.405 (antes 0.277), aplaste salto
  normal -0.35 (antes -0.21), caida fuerte -0.42 (satura), Smooth
  37f (antes 28f), Sharp 15f, Jelly 60f/3 cruces/-0.138. Solo macros:
  cero logica nueva, las formulas/anclaje red intactas.
- ANCLAJE AL SUELO (mismo metodo que _f2yoff): yoff = (sprite_height -
  sprite_yoffset) * (1 - escalaY_total) => el pie queda plantado.
- DONDE SE APLICA: los 22 Draw_0 de personajes (linea base
  draw_sprite_ext del cuerpo + helper scr_wss_draw; la rotacion/alpha
  propios de cada uno quedan intactos), obj_sally_canon Draw (compone
  con su fase2Sq: multiplicativo, yoff sobre la escala TOTAL) y
  obj_player_puppet Draw (compone con f2Sq igual). NO aplica a: estelas
  ghost (copian image_xscale crudo), powerboost aura, escudos/burbujas
  (draw aparte), Draw_64/72/76 (GUI/animacion, no dibujan cuerpo).
- PUPPETS: SOLO eventos discretos (despegue/aterrizaje) derivados del
  yspd + state JUMP/FALL que YA viajan en CLIENT_PLAYER_DATA — cero
  bytes nuevos de red. LIMITACION CONOCIDA: el salto en bola viaja
  como state SPIN => en pantallas ajenas ese salto no estira (en la
  del dueno si). Correr pendiente (WALK + yspd!=0) NO dispara squash
  falso (verificado por simulacion en check_v72).
- image_xscale/image_yscale JAMAS se tocan (image_xscale es la
  DIRECCION: gspd = 12 * image_xscale en el spindash; y la mascara de
  colision escala con ellos) — la escala WSS solo entra multiplicada
  en los argumentos del draw_sprite_ext.
- Guards (leccion v71): scr_wss_update exige isGrounded+yspd
  declarados; scr_wss_puppet_update exige yspd (pre-primer-paquete);
  scr_wss_draw exige wssSq. Lecturas de justJumped/isSpinning/
  isSpinCharging/gspd siempre tras variable_instance_exists (&& puede
  cortocircuitar en el codigo original y no existen en todos).
- Macros tuneables desde el Suite (motor #macro de AnimCore, patron
  ITEMBOX_*_TIME v70). WSS_ENABLED 0 = sistema apagado, draws
  identicos. Validador: check_v75.py (SUSTITUYE a check_v73.py: lexer
  balance 28 GML, parches v72 intactos + valores v74 exactos, fix
  inmunidad y exe-denial SOLO-cajas-nuevas verificados, KindAndFair.c
  PRISTINO exigido, musica de botas de la duena protegida como
  invariante, gcc -fsyntax-only de los .c del server con stub enet
  auto-generado, .yyp 2542 recursos sin dupes, superficie git nucleo
  v74, cero protocolo/netclient, simulacion numerica completa con los
  macros nuevos).

### 3.4.3 v76 — HAZARD RELOCATE + SPAWN VARIETY (2026-11-23, commit base 61a5e248)
- PEDIDO: (a) cajas que caen en lava/precipicio se reubican solas en otro
  spawn ring; (b) spawns SIEMPRE variados (rings y cajas), nunca el mismo
  sitio una y otra vez.
- CLIENTE obj_itembox/Step_2.gml: bloque v76 NUEVO (tras la fisica v63,
  corre en CUALQUIER estado cayendo o apoyada, guard !reported):
  place_meeting contra obj_abyss (precipicio: teleporta players, las
  cajas lo atraviesan), obj_vv_lavacolumn (lava VV: su y la sincroniza
  el server — puede ERUPCIONAR sobre una caja apoyada) y obj_spike
  (estaticos); rect MANUAL para obj_marijuna_lavaplatform (x+48..x+113 /
  y+48..y+672 — EXACTO al rect que lastima al player, su mascara no
  representa la zona letal). Reporta por el canal v63 existente
  CLIENT_BOX_RELOCATE (one-shot `reported` cliente + `relocated` server).
  EXCLUIDOS A PROPOSITO (spawn valido: la caja es alcanzable):
  obj_ghz_water (nadable), obj_ycr_smokearea (roba 1 ring/s), barridos
  periodicos (movingspike, limpcity_echain1, darktower_ball/sisi,
  marijuna_judgerpor).
- SERVER Ring.c: memoria FIFO ult-4 slots (ring_recent[4] en Game struct
  — SE AUTO-RESET por ronda via el literal compuesto, patron bring_loc;
  nada de reset manual). Veto: si hay slots libres NO-recientes, los
  recientes quedan vetados (goto gen). Simulacion: caidas en ventana
  ult-4 6.4% -> 0%. ANTES solo se vetaban los OCUPADOS (un anillo
  recogido en X podia renacer en X). Roll rojo/paquetes INTACTOS.
- SERVER ItemBoxMap.c: itembox_last_spawner (ult-1) -> FIFO ult-3
  (itembox_recent[]). Simulacion: caidas en ventana ult-3 14% -> 0%.
  El veto v74 exe-denial y el flujo relocate quedan INTACTOS. Una caja
  reubicada NUNCA renace en su misma zona (used[] se computa antes de
  la muerte del tick; 100% en simulacion).
- SERVER Server.h: +ring_recent[4]/ring_recent_len en Game (struct
  interno, CERO protocolo: Packet.h y net_packets.gml sin cambios).
- Ring.c ahora incluye <stdlib.h> explicito (rand() iba implicito;
  ItemBoxMap.c ya lo hacia asi — gcc moderno lo exige).
- Validador: check_v76.py (SUSTITUYE a check_v75.py): lexer GML, nucleo
  v63 intacto, bloque v76 completo, rect Marijuna cross-checkeado contra
  el Step del player, gcc -fsyntax-only Ring.c+ItemBoxMap.c con stub
  enet, superficie v74 preservada, .yyp 2542, CJK-clean. Simulador:
  sim_v76.py (metrica de ventana + deadlock + relocate != misma zona).

### 3.4.4 v77 — NOT PERFECT: CAJAS QUE SIGUEN A LA ZONA (2026-11-23, commit base 847cf443)
- PEDIDO: "fix para Not Perfect — la zona cambia cada cuanto? en las
  distintas fases las cajas solo se quedan en un solo lugar".
- DIAGNOSTICO (evidencia de codigo): Not Perfect (map id 6) rota su area
  jugable entre 4 CUADRANTES del room 5520x2736 (state 0=TL,1=TR,2=BL,
  3=BR; teleport ±2904 x / ±1368 y en net_state_game.gml al recibir
  SERVER_NPCONTROLLER_STATE del NPController "npctrl"). La zona cambia
  cada ~20 s (15 s NPC_NONE + 5 s NPC_PREPARE) y cada ~5 s (2 s + 3 s)
  en el ultimo minuto (~16 cambios por ronda de 155 s). La tabla v68
  (itembox_spawns_6) tenia sus 29 puntos SOLO en la mitad inferior
  (19 BL + 10 BR, y 1650..2346): en las zonas 0/1 (mitad superior) NO
  EXISTIA ninguna caja alcanzable y las vivas de 2/3 quedaban lejos,
  ocupando la pool de ITEMBOX_MAX=4 => "las cajas se quedan en un solo
  lugar".
- METODO v68 RECUPERADO (reversado de la tabla existente, verificado
  29/29 EXACTO): cada punto v68 = obj_ring_spawner + 24 px en x, con el
  suelo en ventana de 40 px bajo el ring (los rings flotan ~24 px sobre
  su plataforma), caja apoyada y=top_suelo-30, dedupe 96x64, sin
  resorte a 48 px. La mitad superior tiene 30 ring spawners propios
  (posiciones validadas por la autora del mapa).
- SERVER ItemBoxSpawnTables.c: itembox_spawns_6 29 -> 56 zonas (APPEND
  puro: nid 0..28 IDENTICOS — ningun indice existente cambia). 27
  nuevos: 13 TL (zona 0) + 14 TR (zona 1), generados con el metodo
  v68 y validados: suelo real (obj_solid_block 128x128*scale /
  obj_platform_jumptrough 64x32*scale, parser robusto de instancias
  multi-linea del .yy), posicion FINAL de reposo del cliente (el while
  de Step_2 empuja la caja al top mas alto) fuera de TODOS los rects
  prohibidos del anti-cheat (Zone.c room_notperfect, BLOCK_SIZE=128:
  los rects son los cuerpos solidos; + margen de player de pie), sin
  resorte a 48 px. Nota: el editor reindento tabs->espacios todo el
  archivo (mismo patron v76 en Ring.c/ItemBoxMap.c; solo estetica).
- SERVER ItemBoxMap.c:
  (a) np_current_zone(): game_find tag "npctrl" -> stage%4 (-1 si no
  hay controller o mapa != 6: fallback al comportamiento v76, NUNCA
  bloquea el spawn). np_zone_of(px,py) = (x>=2904) + 2*(y>=1368).
  (b) itembox_spawn_one(): roll refactorizado a candidatos pre-filtrados
  por zona actual (en NP solo spawnea DENTRO de la zona); FIFO ult-3
  v76 INTACTO sobre los candidatos; goto gen termina siempre (los
  candidatos libres existen por construccion).
  (c) itemboxmap_tick(): el procesado de relocate/zona corre CADA TICK
  (antes solo en el tick del roll de 20 s): npctrl_tick corre ANTES en
  el mismo tick (game_state_tick: entity tick -> map tick -> itemboxmap)
  => la reubicacion sale en el MISMO tick que el teleport de players.
  Las VIVAS fuera de la zona actual -> relocated=true + timer=0 (mismo
  canal v63: despawn state 4 + respawn en OTRO punto, su spawner queda
  ocupado ese tick => nunca renace en su punto).
  (d) Repoblacion inmediata: want = max(1 si roll, min(removed,
  MAX-alive_after)) — las cajas SIGUEN a la zona (poblacion preservada
  en cada cambio, verificado 8000 cambios simulados) y las reubicadas
  por lava v63/v76 TAMBIEN renacen ya (antes hasta 20 s de espera).
  (e) ITEMBOX_FIND_MAX = ITEMBOX_MAX*6 = 24 (era *3=12: con 4 vivas + 8
  residuos boxused concurrentes el find se saturaba y podia bloquear
  la repoblacion; aplicado en tick + spawn_one + ACTIVATE + RELOCATE).
- CLIENTE: CERO cambios (todo server-driven por SERVER_BOX_STATE; el
  teleport de players ya existia; los puntos TL/TR no tienen hazards —
  el room solo tiene bspring_up como peligro de caja, excluido a 48 px).
- ANTI-CHEAT (regla 7): CERO protocolo nuevo (Packet.h/net_packets.gml
  intactos). El nuevo relocate es SERVER-INITIATED (sin input cliente).
  Los 27 puntos validados contra player_check_zone (ningun player de
  pie junto a una caja cae en rect prohibido; el mapa 6 ya tenia la
  excepcion suave +30 errores por tick por sus areas grandes).
- Validador: check_v77.py (SUSTITUYE a check_v76.py): tabla 56 + append
  puro + 27 puntos fisicamente validados contra el room + FASE 1 29/29
  + 28 checks de logica + gcc -fsyntax-only -Wall -Wextra + superficies
  intactas + .yyp 2542 + CJK-clean. Simulador: sim_v77.py (500 rondas
  x ~16 cambios: 0 cajas fuera de zona, 0 renacimientos en el mismo
  punto, poblacion preservada; mapa normal 0% ventana-3; fallback 20/20).
- GENERADORES (workspace): scripts/gen_np_top_v77.py (FASE 1 reverso +
  FASE 2 TL/TR), scripts/analyze_np_v77.py + analyze_np2_v77.py
  (geometria del room: 4 cuadrantes NO copias, blocks/rects/springs).

### 3.4.5 v78 — CINCO PEDIDOS DE LA DUEÑA (2026-11-23, base 9a9f909a con v77 aplicada + sus macros retuneados por ella: SHIELD 7.5 s / INVULN 7 s / ELECTRIC 7 s / BOOTS 17 s en net_state_game.gml)
1) SONIC y KRIS SOLO DE OPERADORES ("no se puede usar de manera normal"):
   el mismo doble-seguro que Sally Canon. SERVER: states/CharSelect.c
   CLIENT_REQUEST_CHARACTER gana 2 bloques (id == CH_SONIC / CH_KRIS con
   !v->op -> SERVER_LOBBY_CHARACTER_RESPONSE result=0, ANTES de tocar
   lobby.avail[]; el slot queda libre) con Info() de auditoria. CLIENTE:
   scr_char_locked (scr_survivors.gml) gana 2 ifs (CHARACTER_SONIC /
   CHARACTER_KRIS && !global.isOperator): el no-op ni los ve al ciclar
   (obj_lobby/obj_lobby_icon ya llaman scr_char_locked). El comentario
   viejo "Sonic libre para todos" se retiro de ambos lados. Amy Canon /
   Vanilla / Rouge siguen siendo solo-token; Sally Canon solo-op.
   CERO protocolo nuevo (SERVER_OPERATOR_STATE ya existia).
2) ENFRIAMIENTO 30 s POR CAJA DESTRUIDA (ItemBoxMap.c + ItemBox.h):
   - BUG RAIZ del "destruyo 1 y enseguida aparece otro de la nada":
     ITEMBOX_FIRST_DELAY (15) y ITEMBOX_SPAWN_COFF (20) se usaban en
     CRUDO contra server->game.elapsed — que cuenta TICKS a 60/s (delta=1
     por tick de 1000/60 ms, ver states/Server.c loop + game_state_tick).
     Resultado real desde v62: primer roll a 0.25 s y roll cada 0.33 s —
     el mapa se reponia casi al instante. v78: *TICKSPERSEC en los 3
     usos (init, recovery, roll_now) = 15 s reales + cadencia 20 s reales.
   - COLA v78: itembox_respawn_left[8]/n (static, reset por ronda en
     itemboxmap_init Y en la recovery <0). CLIENT_BOX_ACTIVATE agenda
     push(30 s) SOLO si la caja estaba VIVA (was_alive = !activated ANTES
     de itembox_activate: la rota re-rompida es no-op idempotente, no
     agenda nada — anti-cheat intacto). El Exe que rompe (v74 denial)
     genera el MISMO enfriamiento.
   - TICK: la cola decrementa SOLO mientras alive_after < ITEMBOX_MAX
     ("el contador no empezara a ir hacia atras si el max de cajas esta
     cubierta" — regla LITERAL de la duena); cada entrada que llega a 0
     spawnea su caja y sale (pop-compacto con reexamen del indice); si
     el sorteo no encontro punto libre, la entrada queda en 0 y
     REINTENTA (itembox_last_spawn_ok: spawn_one devuelve true SIEMPRE —
     semantica RAssert — el flag dice si spawneo de verdad).
   - El roll de relleno corre SOLO con itembox_respawn_n == 0: JAMAS
     repone una destruida antes de sus 30 s. En la practica el roll solo
     llena el arranque (15 s + 1/20 s hasta MAX 4 = 75 s).
   - REUBICACIONES (lava v63/v76, zona v77) SIGUEN INMEDIATAS (no son
     destruccion): el want/back v77 intacto. NUEVO: una caja que ya estaba
     ROTA (activated) cuando le toco reubicarse NO cuenta como removed
     (su reposicion ya tiene su cooldown agendado — sin doble repoblar).
   - Macros ItemBox.h: ITEMBOX_RESPAWN_COOLDOWN 30 (s); FIRST_DELAY y
     SPAWN_COFF ahora documentados en segundos (multiplican TICKSPERSEC
     en ItemBoxMap.c).
3) FIX RINGS DE LA CAJA (net_state_game.gml, SERVER_BOX_STATE state 2,
   case 0): antes solo hacia rings = min(+5, 119) + snd_ring — los
   anillos de la caja NUNCA pasaban por la cura de 10 anillos (solo los
   del mapa la aplican, 3 copias: SERVER_RING_COLLECTED y 2 handlers de
   SERVER_RING_STATE). Ahora case 0 aplica la cura IDENTICA: rings>=10 &&
   hp < maxhp && rings>0 (mirror local del canHeal del server = plr.rings
   > 0) -> rings -= 10, hp +20 con techo, snd_heal + net_sound_emit,
   CLIENT_STATS_REPORT tipo 0 (hp_restored++) y contador del logro de 3
   curas. Sin cura -> snd_ring como siempre.
4) INMUNIDADES AL ROMPERSE LOS ESCUDOS (scr_player_hurt + 2 macros nuevos
   en net_state_game.gml, junto a los que la duena retuneo):
   - ITEMBOX_ELECTRIC_BREAK_INVULN (60*2.5): al EXPLOTAR el escudo
     electrico absorbiendo un golpe, hurttime pasa de 60f (1 s) a 2.5 s
     de inmunidad de dano. El stun al atacante (net_sound_emit_at
     snd_metal_stun) INTACTO.
   - ITEMBOX_SHIELD_BREAK_INVULN (60*4): la invulnerabilidad tras
     romperse el escudo de burbuja (el de Sally, caja tipo 1) pasa de
     60f a 4 s (1 s base + 3 s pedidos). Sally Canon conserva su macro
     propia (SALLY_CANON_SHIELD_BREAK_INVULN).
   - AMBOS con max(hurttime, X): nunca ACORTAN una inmunidad vigente
     (p.ej. quedaban 7 s de caja invulnerable y explota el electrico ->
     se conservan los 7 s).
5) BOTON V MOVIL 4o PRINCIPAL (spr_mobile_button frames 6/7): pixel-art
   generado con la paleta EXACTA de los frames A/B/C (tonos
   k=16,16,16 / L=161,157,166 / m=105,105,105 / d=61,61,61 y version
   roja del pressed; erase del glifo viejo + V nueva en la zona de letra
   x16-31/y17-30; fuera de esa zona identico al frame 0/1). YY: 2
   GMSpriteFrame + 2 keyframes Key 6.0/7.0 + sequence length 8 (validado
   JSON). Flujo completo:
   - obj_config.vMainTouch {xx:378, yy:121} (rombo: V arriba de A,
     B arriba-derecha, A/C abajo; 100 px del dpad, 104 de la columna de
     emotes) + defaults + load() con try/catch (guardados pre-v78 caen al
     rombo) + save(). Variables bV2X/bV2Y/bV2Scale/bV2Opacity.
   - obj_controls/Draw_64 (bloque bUse): frame 6 normal / 7 presionado,
     SOLO en partida (if(jUse) — en lobby la V no hace nada, igual que
     antes). obj_controls/Create: buttonSetProp/buttonSetPos case 10.
   - scr_controls_update_touch: el bloque V pasa a DOS circulos con UN
     solo VTouchId (pequeno r22 + principal r40): prende dentro de
     cualquiera, suelta fuera de ambos (un dedo que deslice entre ellos
     no re-dispara — patron casa W/emotes). El principal solo responde
     con jUse. VPressed (global.KeyV, v4.0 parry de Amy Canon) REUTILIZADO.
   - scr_controls_init_touch: defaults bV2 (378,121).
   - Editor de Options > Controls: obj_menu_mobilebutton Draw_0 case 10
     (handle grande), sliderChanged de obj_menu acepta bid 10 en la rama
     de botones grandes, instancia room_menu inst_7B84C2DA (bid 10,
     imageIndex 6, x 378 y 121) en la capa OptionsControlsMobile +
     instanceCreationOrder + FALLBACK POR CODIGO en obj_menu/Create_0
     (patron AboutAmyCanon: si el IDE compilo un room_menu viejo, el
     handle se crea por codigo — cero duplicados si la room cargo bien).
   VERIFICACION: check_v78.py (86 checks: contenido exacto de los 5,
   anti-cheat superficial congelado, gcc -fsyntax-only los 3 .c, .yyp
   2542 intacto, room lenient-JSON, CJK-clean) + sim_v78.py (20 checks:
   S1 15 s/20 s reales, S2-S4 30 s por caja exactos, S5 pausa con el max
   cubierto + reanudar, S6 reubicadas mismo tick, S7 idempotencia, S8
   reset por ronda, S9 FIFO ventana-3 0%, S10 Exe igual) + lint de
   llaves/parens de los 10 GML tocados (0 desbalance).
   ZIP: download/v78_operator_only_box_cooldown.zip. RECOMPILAR EL SERVER
   (CharSelect.c + ItemBoxMap.c + ItemBox.h cambiaron).

## 4. PERSONAJES
### Survivors (macros en scripts/scr_survivors/scr_survivors.gml, base TAILS=1)
- CHARACTER_TAILS(1) ..... obj_tails (vuela; tails_projectile).
- CHARACTER_KNUX(2) ...... obj_knux (glide/planeo).
- CHARACTER_EGGMAN(3) .... obj_egg (eggtrack; scr_egg_special).
- CHARACTER_AMY(4) ....... obj_amy (Amy normal; salto de martillo AMY_HJUMP
                            en obj_amy/Step_2; scr_amy_special).
- CHARACTER_CREAM(5) ..... obj_cream.
- CHARACTER_SALLY(6) ..... obj_sally.
- CHARACTER_AMY_CANON(7) . obj_amy_canon = NUESTRO mod (personaje reservado).
- RESERVA DE PERSONAJES (todo el estado al 2026-11-23 v78): solo-token de
  Amy (amy_authed) = Amy Canon, Vanilla, Rouge; solo-OPERADOR (v->op /
  global.isOperator) = Sally Canon, SONIC y KRIS (v78: "Sonic y kris
  pasaran solamente para uso de operador"); publicos = Tails, Knux,
  Eggman, Amy, Cream, Sally, Metal, Amelia, Blaze, Fleetway Amy. La capa
  que manda es el SERVER (states/CharSelect.c responde result=0 como si
  estuviera ocupado, ANTES de tocar avail[]); scr_char_locked es la cara
  del cliente (el no-op ni los VE). Ver 3.4.5 punto 1.
- Logica de habilidad especial de cada uno: scr_*_special.gml. Dano/curacion:
  scr_player_hurt, scr_survivor_heal, scr_survivor_revive.
### EXE (asesino jugador)
- CHARACTER_EXE = 0 (macro en scripts/scr_exe/scr_exe.gml). Objeto: obj_exe
  (+ scr_exe_checkwin/special/stunsound). Sus "minions" son obj_exeller_clone
  (NO puppets) y los demonizados (revivalTimes >= 2 conservan su personaje
  original). REGLA DE ORO: un puppet es EL EXE REAL si y solo si
  puppet.character == CHARACTER_EXE.
### AMY CANON (nuestro personaje, 100% mod)
- obj_amy_canon/: Create_0 (macros AMY_CANON_*: TAROTDASH_HITBOX_PAD=5,
  HJUMP_HITBOX_PAD=5, etc.), Step_0/Step_2 (estados BALANCING),
  Draw_76 (animacion del salto de martillo), Alarm_4, Other_7.
- Scripts: scr_amy_canon_special.gml (habilidades), scr_amy_canon_bubble.gml
  (burbuja: invulnerable, revivalTimes=0, nunca se demoniza).
- Controles: Z = salto normal | ABAJO+Z = salto de martillo (en suelo,
  parada/caminando/corriendo, conserva impulso; swing frames 0-2 con pad
  ~20% mas grande) | X en aire = impulso tarot (stun 2s al exe al impactar,
  hitbox con pad 5) | C = acometida. Ni martillo con Z sola ni durante la
  acometida (isDashing).
- Estados: AMY_CANON_HJUMP == AMY_HJUMP == BALANCING+2 (el hack del puppet
  en obj_player_puppet/Step_0.gml cubre a ambas Amys a la vez).
- obj_amycanon_indicators = sus 2 sensores personales (ver seccion 5),
  solo existen en el cliente de la propia Amy Canon (depth -200).
- Reserva en server: amy_canon_token "SweetPassion" en Config.json; quien
  no la escribe no la ve en charselect (server la valida).

### SLOTS DE PERSONAJE (avCharacters) — seguro v2.2.3 (2026-10-31)
- scripts/scr_characters/scr_characters.gml = UNICO dueno del array
  avCharacters (slots libres/ocupados por pj; indice = macro CHARACTER_*).
  Nacio del crash "Variable Index [13] out of range [11]" en
  obj_lobby/Draw_0:121: el literal estaba copiado en 7 sitios y v2.2
  (Blaze=13) solo actualizo 3.
- Macros derivados solos: CHARACTER_SURV_MAX (ultimo survivor, apunta al
  ULTIMO macro de scr_survivors), CHARACTER_COUNT (+exe), EXE_CHAR_COUNT
  (ultimo macro de scr_exe), LOBBY_CHARS_MIN (entradas de chars[]).
- API: scr_avchars_reset() array fresco (exe=false resto=true) |
  scr_avchar_get(ch) lectura blindada (fuera de rango = OCUPADO + log) |
  scr_avchar_set(ch,val) escritura blindada (crea slots al vuelo si un
  server mas moderno manda un pj desconocido; huecos nuevos = ocupados
  = innombrables) | scr_characters_sanity() lo llama obj_lobby/Create_0
  UNA vez por arranque: loguea [charsanity] lo que falte en
  chars[]/palettes/player_anims/player_get, nunca crashea |
  scr_char_name(ch) nombres para logs.
- Los 7 ex-literales ahora son "avCharacters = scr_avchars_reset()":
  obj_netclient/Create_0, net_wrapper, net_tcpprocess, net_state_game
  x3, obj_level/Alarm_2. Accesos blindados ademas: obj_lobby/Draw_0
  (+clamp de sprInd contra chars[]), obj_lobby_icon/Draw_0,
  net_tcpprocess (player left), net_state_charselect x2.
- PARA AGREGAR UN PJ NUEVO: macro AL FINAL en scr_survivors (o scr_exe
  si es killer) + player_anims + case en player_get + assets del lobby
  (chars[], tira spr_lobby_icon, placa spr_char_info, exeicon, paleta
  default) + enum CH_*/EX_* AL FINAL en betterserver include/Server.h
  + nombre en states/CharSelect.c (survs[]/exes[]). El array de slots y
  el sanity se ajustan solos; si falta un asset, [charsanity] avisa al
  arrancar en vez de crashear en partida.

## 5. SISTEMA DE FLECHAS / INDICADORES (todos son Draw_64 = Draw GUI)
### Sprites y sus colores (verificado con analisis de pixels)
- spr_indicator ... ROJA  32x16 (origin 3; bbox visible x[20..31]: la punta
                    queda ~20px a la DERECHA del punto de dibujo).
- spr_sindicator .. AZUL  (mismo diseno que la roja, gemela).
- spr_sindicator2 . VERDE (gemela; la de la salida).
- spr_sindicator3 . AMARILLO.
- spr_indicator2 .. VERDE 8x8 (la pequenita del demonizado).
- spr_indicator3 .. (variante, ver obj_exe_sprindicator).
### Tabla de indicadores del juego (vanilla)
- obj_exe_indicator .... ROJA, nace con obj_exe/obj_chaos (Create). La ve el
  EXE: apunta a su presa (survivor marcado por su rastreo/eggtrack).
- obj_surv_indicator ... AZUL, la ven los SURVIVORS: apunta al EXE (el
  "target" lo asigna la red: net_state_game.gml:2226, alarm[0]=3s). La
  respuesta a la duda del usuario: roja=exe->survivors, azul=survivors->exe
  (el juego lo hace asi a proposito; cada bando ve SU color de busqueda).
- obj_surv_lampindicator  AMARILLO, hacia la lampara (se autodestruye si
  demonizado o muerto).
- obj_surv_ringindicator  VERDE (spr_sindicator2) hacia el anillo de escape.
  En vanilla SOLO existe en ravinemist y exige 6 shards.
- obj_demon_indicator VERDE pequenita (spr_indicator2), elevada sobre el
  player (pos 20-36 segun personaje): para demonizados, apunta al exe.
- obj_exe_sprindicator / obj_exeller_indicator(_up/_down) /
  obj_exetior_indicator: flechas rojas de eventos NPC de mapa.
### NUESTROS sensores: obj_amycanon_indicators (solo cliente de Amy Canon)
- VERDE (spr_sindicator2, angulo ringAngle): hacia obj_bigring (la salida),
  activa desde que el anillo existe en el mapa. PEGADA a Amy.
- ROJA (spr_indicator, angulo exeAngle): hacia el EXE REAL (el Step solo
  acepta puppets con character == CHARACTER_EXE; NUNCA minions/clones). En
  la v2 va PEGADA a Amy; solo si salida y exe caen en la misma direccion
  (angle_difference < 20) se desplaza 14px perpendicular para no tapar la
  verde. El Step gestiona visible=(ringVisible||exeVisible); Draw_64 abre
  con if(!visible) return; hay Draw_0 vacio; .yy con 4 eventos.
- Se apaga sola si revivalTimes>=2 (red de seguridad; la burbuja lo evita).

## 6. SERVER C (disaster2d-oss/betterserver-oss, alias "hammer")
- C + CMake (compilar_server.bat, build_android.sh, shell.nix). Logica
  server-authoritative: Server.c, Lobby.c, Player.c, Packet.c, CharSelect.c,
  Maps.c, Palette.c, Config.c, Log.c, DyList.c, Libs.c, Results.c (endings,
  ver 7.1) + states/ + entities/ (~40).
- SUBMODULO ENet: .gitmodules apunta a github.com/lsalzman/enet pero NO
  esta incluido en el repo GitHub => un clone fresco NO compila hasta
  traerlo (git submodule update --init, o clonarlo a mano en
  betterserver-oss/enet/). PENDIENTE decidir si se commitea (ver 9).
- compilar_server.bat (menu de 7 opciones): 1 compilar cambios / 2 limpiar
  y recompilar TODO (BUILD_UI=ON con SDL2 en C:\SDL\SDL2-2.32.10 y
  SDL2_image-2.8.12) / 3 copiar DLLs de SDL / 4 ejecutar GUI / 5 ejecutar
  --nogui / 6 abrir carpeta del exe. Respalda y restaura Config/
  Operators/Bans/Timeouts.json en config_backup/. CMake de VS BuildTools 18.
- Config.json (actual en el repo): puerto 8606, protocolo 1101,
  amy_canon_token "SweetPassion", allow_duplicate_ip true (2 instancias
  misma IP = multijuego local), anticheat true (SOLO valida ticket/paleta
  /zonas: checksum 0 => mod_tool=true, NO desconecta => compatible con
  cliente modificado). Operators.json = IPs op (127.0.0.1 = op local).
- CONFIGURAR_AMY.bat + configurar_amy.ps1 = configurador automatico de la
  frase secreta para el usuario.
- VALIDADO 26/10 (analisis-oss-1): fuente compila 100% limpia (Linux, enet
  clonado) y smoke test OK ("BetterServer v1101", puerto 8606, Lobby).
  OJO: betterserver-oss/build_test/ y run_test/ son artefactos de esa
  validacion en el sandbox — NO commitear.
- REGLA: cambios de stats/habilidades/validacion tocan cliente Y server
  (recompilar); cambios solo visuales (draw/indicadores) no tocan server.
- v73/v74 (2026-11-23): PRIMER cambio server-side desde v68 —
  entities/ItemBoxMap.c gana el veto de Exe en el handler
  CLIENT_BOX_ACTIVATE (reward pid 0 si game.exe == v->id; ver 3.4.2
  v73-A). v74: maps/KindAndFair.c QUEDA INTACTO por orden de la
  duena (monitores Kaf con comportamiento original). gcc
  -fsyntax-only con stub enet (punteros opacos: ENetPeer/ENetHost/
  ENetPacket + ENetPeer.roundTripTime) verifica ambos .c sin traer
  el submodule. La expresion game.exe == v->id es la MISMA que Lib.c
  usa en produccion (disaster_server_peer) => riesgo MSVC ~0.
  OJO: el usuario debe RECOMPILAR el server (compilar_server.bat
  opcion 2) para el veto server-side; sin recompilar, las guardas
  del cliente siguen negando el buff en el cliente del Exe.

### 6.1 RELAY / PUERTOS (analisis relay-v1, 26/10)
- PREGUNTA: el server v1101 ¿soporta relay o lo bloquea? RESPUESTA: NI LO
  SOPORTA NI LO BLOQUEA — la funcion NO EXISTE en esta version del codigo
  (0 menciones a "relay" en betterserver-oss/). No hay filtro de origen:
  Lib.c allocate_server() escucha en ENET_HOST_ANY => acepta conexiones de
  cualquier IP/puerto de origen (un proxy/relay externo delante funciona).
- El relay de penguinehis es de SU stack: betterserver-v1.6 (file.dr2.site,
  2026-10-01, fuente CERRADA) trae Relay.c (config: relay_enabled,
  relay_directory_host, relay_directory_port, relay_username,
  relay_password) que se conecta SALIENTE al directorio central
  relaysc.dr2.site:9000 (cuentas/regiones/suspensiones), publica cada
  lobby en un puerto publico del relay (relay_public_port(server->id),
  "players can join at %s ports %u-%u"), sin abrir puertos (NAT
  traversal), IPs de jugadores reemplazadas por sinteticas estables.
  v1.6 trae ademas WebGate (WebSocket navegador), 10 gamemodes y reports.
  v1.6 SI habla 1101 (cmp $0x44d; ver relay-recon-v1): el cliente 110v
  CONECTARIA (paquetes desconocidos se ignoran), pero NO conoce a Amy
  Canon (7) ni Sonic (8) => personajes del mod rechazados ahi.
- ESQUEMA DE PUERTOS DEL V1101 (verificado): Lib.c linea 47
  addr.port = base_port + n => lobby id 0 = g_config.port (8606), id 1 =
  8607, etc. Config actual: server_count 1 => SOLO el 8606 abierto. El
  CHANGELOBBY (.lobby N, redirect por lleno) manda el puerto absoluto
  (g_config.port + id) y el cliente reconecta ahi.
- CLIENTE 110v — APLICADO portfix-gml-v1 (26/10): net_join() en
  scripts/net_wrapper/net_wrapper.gml ahora PARSEA "IP:PUERTO" (puerto
  del net_join de TD2DR-Updated, verbatim adaptado a TABs): guarda ip
  LIMPIA + base_port (nueva var en obj_netclient/Create_0.gml = 8606),
  port = selected_lobby == -1 ? base_port : selected_lobby. Validado
  con scripts/portfix_gml_validate.py (8 casos OK: IP:PUERTO,
  hostname:PUERTO, IP sola, tail vacio/letras/0/>=65536 sin parseo =
  mismo comportamiento que upstream). El textbox del join (obj_menu_
  textbox/Draw_0.gml) solo filtra \r\t\n => el ":" ya se podia escribir.
  Con esto el CHANGELOBBY multi-lobby tambien queda correcto (ip limpia
  + puerto absoluto del server). FALTA recompilar el juego en GMS.
- PARCHE PortFIX de penguinehis (file.dr2.site .../Patchs-Original-game/
  Sonic-PortFIX.zip, 38 KB): disnet_portfix.dll x64 PROXY (mismas 6
  exportaciones + disnet_portfix_marker, marker DISNET_PORTFIX_V1);
  patch.bat/ps1 renombra disnet.dll -> disnet_orig.dll y se pone en su
  lugar; disnet_connect lee "IP:PUERTO" del Join screen y pasa el puerto
  a la original. APLICA DIRECTO a nuestro juego: extensions/disnet/
  disnet.dll es x64 con las MISMAS 6 funciones (patch.ps1 valida
  disnet_connect presente). No toca exe ni data.win. Reversible (-Unpatch).
- MATIZ multi-lobby: RESUELTO por portfix-gml-v1 (ip queda limpia + base
  port guardado => CHANGELOBBY/reconnect van al server correcto). Sin
  ese fix, el proxy DLL reconectaria al puerto del string.
- RE v1.6 (dimensionado, 26/10): exe NO stripped (4837 simbolos);
  superficie relay ~20 funciones: relay_open/start/worker (hilo),
  tunnel_connect/tunnel_pump (g_tunnel), relay_resolve, relay_seal,
  relay_keystream_xor + relay_derive_keys (CIFRADO propio del tunel),
  relay_send_player_data, relay_invalidate_player_data,
  relay_public_port, relay_lookup_ip, relay_tiers +
  relay_mark_priority_near (QoS), g_relay_echoes (ping via relay),
  server_relay_fill/tick. => conectar nuestro server al relay de
  penguinehis = RE completa con cifrado + cuenta en su directorio +
  riesgo de suspension ("suspended by the host of the relay"). NO
  recomendado; relay propio (codigo nuestro + VPS) es la via limpia.
- OPCIONES (detalladas en worklog relay-v1): A) puerto custom directo
  (cambiar "port" en Config.json + clientes con fix IP:PUERTO ya
  aplicado); B) relay casero VPS reenviando UDP 8606 -> IP:8606
  (jugadores SIN parche si el VPS usa 8606; esconde IP del host;
  frp/rathole/socat/playit.gg); C) relay PROPIO completo (yo escribo
  relay-node para VPS + integracion synthetic-IP en betterserver-oss
  para que bans/ops funcionen por jugador — equivalente a lo que hizo
  penguinehis pero a medida, sin depender de relaysc.dr2.site).

### 6.2 RELAY PORTADO E INTEGRADO (relay-port-v1, 26/10)
- ¡EL RELAY DE relaysc.dr2.site YA ESTA EN NUESTRO SERVER! Port completo
  del sistema de penguinehis (betterserver-v1.6) a betterserver-oss,
  recreado 100% por RE estatica (RELAY_SPEC.md v2, mapeo completo).
- ARCHIVOS: include/Relay.h + disasterserver/Relay.c (nuevos, ~1000
  lineas: SHA-256+HMAC propios validados contra RFC 4231/FIPS 180-4,
  tunnel_connect 3 fases, tunnel_pump, frames sellados, sesiones);
  Config.h/.c (seccion "relay" anidada: enabled/directory_host/
  directory_port/username/password, defaults relaysc.dr2.site:9000,
  roundtrip config_save OK); Lib.c (relay_init al final de
  disaster_init); states/Server.c (AMBOS CHANGELOBBY usan
  relay_public_port: base_port+id si online, g_config.port+id si no);
  CMakeLists (+Relay.c, sin libs nuevas); compilar_server.bat (estado
  relay en el menu, anti-exe-bloqueado antes de compilar, opcion 7
  = configurar relay); configurar_relay.ps1 (asistente de cuenta,
  respalda, pone allow_duplicate_ip=true solo).
- PROTOCOLO (detalle en RELAY_SPEC.md v2): directorio
  relaysc.dr2.site (challenge-response HMAC con password, ticket 88B,
  relay_ip en reply[112..116] puerto en [116..118], relay_key XOR
  session_key), handshake relay (HELLO/CHALLENGE/TICKET/ACCEPT con
  base_port+port_count), 4 llaves HMAC (labels h2r-enc/h2r-mac/
  r2h-enc/r2h-mac), frames sellados [BE 01 tipo lobby sid_le ||
  seq_be || payload-XOR-keystream || MAC16], anti-replay ventana 64
  bits, tipos 06=abrir sesion (IP real en payload)/07=reset/08=datos
  (auto-crea si falta)/09=ping-eco-15s. Muerte a los 45s sin eco ->
  reconexion automatica; reintento connect cada 10s.
- REGLAS DEL PORT: (1) la cuenta NO se registra ni se pide por
  pantalla: vive en Config.json como el original; (2) sin password
  el relay queda apagado con 1 solo Warn (sin spam de reintentos,
  sin llamadas de red) — probado; (3) allow_duplicate_ip debe ser
  true (releados llegan de 127.0.0.1) — ya lo esta y el .ps1 lo
  garantiza; (4) mensajes en el MISMO canal de log que Amy Canon
  (Info/Warn -> consola y GUI): "Relay: online - players can join at
  %s ports %u-%u" al conectar, "Relay: session %u -> local port %u
  as %s" por jugador nuevo, errores de cuenta en ingles (identicos
  al v1.6). El chat del JUEGO no muestra nada del relay.
- VALIDADO (sandbox, sin tocar la cuenta): compila limpio (gcc),
  cripto 9/9 vectores OK, 3 smoke tests (sin seccion relay / enabled
  sin password / config real del usuario). PENDIENTE: prueba en vivo
  del usuario (poner password y ver "Relay: online").
- v1.2 FIX "WRONG RELAY PASSWORD" (26/10, reporte del usuario con
  GUI ya recuperada): el server fallaba con "wrong relay password"
  aunque la clave fuera correcta. Causa raiz: el CHALLENGE del
  directorio trae el salt en reply[8..24] (paquete real capturado:
  be 01 11 00 00 00 00 00 <salt16>; disasm v1.6: movdqu xmm2,[buf+8])
  y Relay.c lo leia en reply+4 -> proof mal calculado. Fix: 1 linea
  (salt = reply+8). Validacion A/B end-to-end: directorio falso en
  Python con el formato REAL capturado + Relay.c real compilado:
  codigo viejo reproduce EXACTAMENTE el error del usuario; codigo
  nuevo completa handshake directorio+relay y queda ONLINE en 0.2s.
  Probe anonimo (SIN credenciales) confirmo ademas: DNS OK
  (177.74.185.42), puerto 9001 OK (9000/443/80 no responden), el
  directorio esta VIVO y contesta CHALLENGE en <6s. El error 2
  (wrong password) y no "does not recognise" prueba que la cuenta
  del usuario EXISTE y su region esta bien. Layout del ACCEPT
  re-verificado en disasm (ticket@8, region@96, relay_ip@112 via
  inet_ntoa, relay_port@116, relay_key XOR session@118..150): sin
  cambios. Tiempos re-verificados en disasm: poll dir 4s (0xfa0),
  reintento 10s (Sleep 10000), ping 15s, muerte tunel 45s (0x2d) -
  identicos a mi port. RELAY_SPEC.md -> v3. Scripts de validacion:
  scripts/relay_dir_probe.py, scripts/fake_directory.py,
  scripts/relay_e2e_test.c (+relay_e2e_test binario).
- DIAGNOSTICO CONEXIONES FANTASMA (26/10, pantallazos 07:32/07:34):
  "session 10 -> local port 52301 as 102.134.82.174" = SCANNER de
  internet (ComX Networks, Sudafrica) golpeando el puerto publico al
  abrirse. El relay de pengu abre sesion por CUALQUIER UDP entrante
  (igual el v1.6 original) -> sesion sin jugador = normal e inofensiva
  (no ocupa slot, se limpia a 300s con nuestro reaper; el original ni
  tenia reaper). El join de Amy Rose con IP 127.0.0.1 = conexion LOCAL
  del usuario, no relay. LEEME_RELAY.txt +seccion "conexiones fantasma"
  con tabla scanner-vs-jugador-real. Cero cambios de codigo.
- v1.3 FIXES DE JUGADORES RELAY (26/10 tarde, comparando tunnel_pump del
  v1.6 en 0x140017b4b/0x140018400 y allocate_server): (1) CRITICO: el
  relay CIFRA TODO payload que manda (keystream HMAC-SHA256 con llave
  r2h_enc y seq del frame, bloque N con contador LE); faltaba el XOR de
  descifrado antes de inyectar en 127.0.0.1:8606 -> el handshake del
  jugador llegaba cifrado y ENet lo ignoraba (conectaba al tunel pero
  nunca hacia "joined", se cortaba a los 45s). (2) MTU clamp 1368 +
  buffers socket 512KB en allocate_server (payload max del tunel 1368 <
  MTU default ENet 1392 -> datagramas grandes se caian silencioso).
  (3) relay_lookup_ip declarado en Relay.h e integrado en CONNECT de
  states/Server.c (los releados mostraban IP: 127.0.0.1 en el join;
  ahora sale la IP real que reporto el relay). Syntax check OK de los
  3 .c. Zip relay_port_v1.3.zip (13 archivos, 81488 B, MD5
  0b461bd9e3d315e48f7d5c3949354ed0) subido a tmpfiles (link directo
  verificado MD5 identico; gofile cayo: /upload devuelve 404 en todos
  los stores, cambio de API).
- v1.1 FIX GUI (26/10, reporte del usuario): al recompilar tras
  aplicar la v1.0 el exe salio en MODO CONSOLA (sin ventana SDL de
  ~770 KB). Causa raiz: los "unset(BUILD_UI CACHE)" al final del
  CMakeLists ORIGINAL borraban el flag del cache; al editar ese
  archivo (para +Relay.c) CMake se auto-reconfiguraba y option()
  recreaba BUILD_UI=OFF -> exe consola. Fix doble: (1) CMakeLists
  sin los unset (flag persiste); (2) compilar_server.bat opcion 1
  re-aplica -DBUILD_UI=ON antes de cada build y al terminar verifica
  el subsistema PE del exe (GUI=2/consola=3, via PowerShell) avisando
  si salio consola. Exe GUI original del usuario verificado: PE32+
  subsystem 2, SDL2+SDL2_image, "DisasterServer v1101 (Modified)".
  Relay.c no usa printf directo (17 llamadas Log/Info/Err) -> todos
  los avisos del relay SI salen en el chat de la ventana GUI.
- LIMITACIONES conocidas vs v1.6: ping_send_record/QoS tiers no
  portados (cosmetico); bans/ops de jugadores releados caen en
  127.0.0.1 (el UDID sigue funcionando); con server_count=1 y
  port_count=1 todo cuadra (1 puerto publico).

## 7. MODS APLICADOS (historial; el detalle exacto esta en worklog.md)
| Task ID            | Que hace                                                       | Entregable (download/) |
|--------------------|----------------------------------------------------------------|------------------------|
| 1                  | Extractor formato .fra de Fraymakers                           | charactertemplate_extraido.zip |
| 2                  | Sally Extract GUI (recomprimir .fra)                           | sally_extract.html |
| 4                  | Sprites de Amy 100v extraidos                                  | td2dr_amy_100v.zip |
| 5                  | Recon modding TD2DR + server TTB                               | MODDING_PLAN.md |
| 6                  | Diagnostico "version desactualizada" (ping>250ms)              | (solo analisis) |
| 7                  | Guia compilacion DisasterServer (VS/CMake)                     | td2dr_server_fuente.zip |
| sensors-v1         | Sensores Amy Canon v1 (verde salida + azul exe)                | (en zip bugfix) |
| reserved-v1        | Amy Canon RESERVADA: token server, nadie mas la ve             | (server) |
| reserved-v3        | CONFIGURAR_AMY.bat / .ps1 (frase automatica)                   | (server) |
| hammer-v1          | Salto de martillo ABAJO+Z + allow_duplicate_ip                 | amy_canon_martillo_y_multijuego.zip |
| bugfix-tarot-v1    | Macro TAROTDASH_HITBOX_PAD=5 + sensores visibles + pad martillo | amy_canon_bugfix_tarot_sensores(_v2).zip |
| flecha-pegada-v2   | Flecha roja pegada a Amy (antes flotaba +24px hacia el exe)    | amy_canon_flecha_pegada_v2.zip |
| endings-v2         | Musica de ending por escapados + espera sincronizada (ver 7.1)| (instalado directo en el repo) |
| analisis-oss-1     | Analisis completo del repo GitHub + validacion server (26/10) | (solo analisis) |
| relay-port-v1      | Relay relaysc.dr2.site INTEGRADO al server (ver 6.2)          | relay_port_v1.zip |
| relay-gui-v1.1     | Fix exe consola -> vuelve GUI SDL (unset BUILD_UI) (ver 6.2)  | relay_port_v1.1.zip |
| relay-fix-v1.2     | Fix salt CHALLENGE (offset 8): adiós "wrong password" (ver 6.2)| relay_port_v1.2.zip |
| relay-v1.3         | Fix r2h-enc + MTU 1368 + IP real en join (ver 6.2)             | relay_port_v1.3.zip |
| parry-v3.5/v4.x    | Parry Sonic(C)/Amy(V) + auto-stun + HUD (ver 7.2)              | (zips parry) |
| carry-v1           | Tails/Cream LLEVAN aliados volando + fix velocidad Amy (ver 7.3)| carry_v1.zip |
| vanilla-v2         | Vanilla v2: Chocola, paciencia, float run, pasivas (ver 7.4)  | vanilla_v2.zip |
| vanilla-v2.1       | Chocola visible en el exe (senal dive) + bloqueo 65%/CD 2.5 s (ver 7.4) | vanilla_v2_1.zip |
| vanilla-v2.1.1     | HOTFIX crash puppet.isGrounded en pantallas donde Vanilla es remota (ver 7.4) | vanilla_v2_1_1.zip |
| vanilla-v2.1.2     | HOTFIX crash cream.pacienciaState al saltar (ver 7.4)           | vanilla_v2_1_2.zip |
| vanilla-v2.1.3     | HOTFIX crash net_tcpprocess.type + cooldowns de habilidades POR JUGADOR en el server (ver 7.4) | vanilla_v2_1_3.zip |
| vanilla-v2.1.4     | FIX sonido de stun de Chocola en la pantalla del exe (ver 7.4)  | vanilla_v2_1_4.zip |
| vanilla-v2.2.2     | FIX de compilacion de v2.2: crash eventList invertido + 1.161 PNG de layers (ver 7.4.1) | vanilla_v2_2_2_compilefix.zip |

### 7.1 ENDINGS MUSIC v2 (instalado en el repo; detalle: LEEME_ENDINGS_V2.txt)
Musica de ending SEGUN CUANTOS ESCAPARON (estilo TD original) + el server
espera a que TERMINA la cancion antes de volver al lobby (antes: 15s fijos
y las pistas nuevas de 20-28s se cortaban).
- PISTAS (sounds/, 7 nuevas ya registradas en .yyp; duraciones ffprobe):
  Best_ending 24.17s | Best_ending_Alt 20.41s  (escaparon TODOS)
  Solo_ending 27.49s | Solo_ending_Alt 21.95s  (escapa exactamente 1)
  Duo_ending 22.73s                             (escapan exactamente 2)
  Standard_Ending 24.25s | _Alt 23.23s         (mas de 2, no todos)
  vanilla: mus_exewin 15.34 | mus_survwin 14.58 (red de seguridad) |
  mus_timeover 14.58
- ARCHIVOS cliente: objects/obj_results/Create_0.gml (escapedCnt=0,
  survTotal=0, manda CLIENT_RESULTS_REQUEST, audio_stop_all);
  scripts/net_state_results/net_state_results.gml (por cada fila: type 4
  => escapedCnt++, type >= 1 => survTotal++); objects/obj_results/
  Alarm_0.gml (elige pista: result 0 = mus_exewin, 1 = por escapados,
  2 = mus_timeover; alarm[0]=4 frames tras la ultima fila).
- ARCHIVOS server: disasterserver/states/Results.c
  (results_music_countdown + #define ENDINGLEN_* + ENDING_MARGIN 1.0;
  re-sync en el primer CLIENT_RESULTS_REQUEST con flag music_synced usando
  las MISMAS filas peers + game.left y la misma clasificacion PLRSTATE);
  include/Server.h (Results.music_synced; enum Ending ED_EXEWIN=0,
  ED_SURVWIN=1, ED_TIMEOVER=2; game.time_sec u16).
- LOGICA (IDENTICA en ambos lados): categorias en este orden: escaped >=
  survTotal => Best | escaped == 1 => Solo | escaped == 2 => Duo | resto =>
  Standard (2-de-2 = Best; para hacerlo Duo mover el bloque ==2 ARRIBA en
  AMBOS archivos). Variante base/Alt = (time_sec + escapados) % 2; el
  cliente usa timeSec = _time % 60 (60 par => misma paridad) => todos
  oyen LA MISMA pista y el server sabe exactamente cuanto esperar. La
  espera nunca baja de 15s (vanilla); countdown = (len + 1.0) * 60 solo si
  supera 15s.
- MANTENIMIENTO: reemplazar un mp3 => medir con ffprobe, actualizar su
  ENDINGLEN_* en Results.c y recompilar el server. No bajar
  ENDING_MARGIN de 0.5 (con ping alto se cortaria).

### 7.3 CARRY v1: Tails y Cream llevan aliados volando (ver LEEME_CARRY_V1.txt)
- FIX velocidad Amy Canon: scr_collision_basic v4 exceptua el clamp para
  CHARACTER_AMY_CANON con isDashing||isTarotDashing (tope max de sus macros
  14/14). Antes la acometida (C) y el tarot aereo (X) salian a 11 (=maxHSpeed)
  aunque sus macros prometian 14: mismo bug que el spindash de Sonic (fix v3
  que solo exceptuaba a Sonic+isSpinning).
- MECANICA: cualquier superviviente en el aire que TOCA a un Tails/Cream en
  estado TAILS_FLY/CREAM_FLY se agarra (dist<=32px) y cuelga CARRY_HANG_Y=26px
  debajo, viajando en el estado *_ZIPLINE de SU personaje (sprite de tirolina
  ya existente para los 9) mientras su cliente pega su x/y al puppet del
  portador cada End Step. Suelta con Z (hop -6.5 + keyboard_key_release,
  patron tirolina; cooldown 2s) o el portador con V (senal: net_sound_emit_at
  snd_snap al nid del colgado; rama nueva en CLIENT_SOUND_EMIT de
  net_state_game junto a las del parry). Auto-suelta en todos los casos
  logicos (portador aterriza/para/herido/muerto/desconecta/demoniza; colgado
  toca suelo/herido/muerto/demoniza). 1 pasajero por portador. Tails gasta
  vuelo 1.5x (drain entero alternando frames: no rompe el mod 18 del sonido).
- ARQUITECTURA: scripts/scr_carry/scr_carry.gml (toda la logica; macros
  CARRY_* ajustables al inicio) + objects/obj_carry_controller (Create + End
  Step; lo crea obj_spawnpoint DESPUES del player => su End Step corre
  ultimo: el snap es la ultima palabra del frame, como la tirolina;
  inicializa las 4 vars del carry en la instancia al cambiar de player; el
  EXE nunca lo crea). Guards por personaje con short-circuit (bubbleState/
  isTarotDashing/etc solo se leen siendo Amy Canon, nerviosState siendo
  Sonic, isGliding siendo Knux, isFlying/flyTimer siendo Tails/Cream).
- Guards anti-robo en obj_aiz_zipline/Step_2.gml: SONIC y SALLY_CANON no
  tenian check de estado ZIPLINE (a todos los demas ya los cubria el
  original): sin ellos la tirolina ROBABA a un llevado al pasar sobre su
  punto de inicio.
- CERO server, cero paquetes nuevos, cero assets: estados ZIPLINE y
  PLAYER_DATA existentes + 1 rama de sonido. Extraer + reabrir GameMaker.

### 7.4 VANILLA V2: Chocola + paciencia + float run + pasivas (ver LEEME_VANILLA_V2.txt)
- ARQUITECTURA CHOCOLA: obj_chocola existe en TODOS los clientes como
  simulacion local (patron pets: lerp 0.21 + bob, sprite Idle/move/
  attack/support_power del usuario). Transiciones por BROADCASTS de
  sonido: snd_mermer(108)=caza, snd_ready(111)=va con Cream,
  snd_npteleport(112)=recall, snd_achivement(113)=custodia cumplida,
  snd_creamring CON EMISOR Vanilla = support power (hook en el with
  del CLIENT_SOUND_EMIT, net_state_game). STUNS al exe: senales
  shouldPlay=true a su nid (snd_nono(109)=5 s paciencia,
  snd_vasebreak(110)=1.5 s cercano) -> scr_chocola_stun_signal en el
  cliente del exe (dedup shockedTimer, +CLIENT_PLAYER_HURT para el
  shake + scr_exe_stunsound). NINGUNO de los 6 sonidos se emitia por
  red antes (verificado): las ramas son exclusivas.
- PACIENCIA (1ra caida, scr_player_instakill intercepta SIN avisar al
  server, patron burbuja/nervios/fase2): 5 s quieta+inmune (guard en
  scr_player_hurt; salto bloqueado en scr_move_basic); a los 2 s sale
  Chocola desde el lado contrario de la pantalla (x±520) y el reloj
  se CONGELA hasta golpear al exe (failsafe 8 s / exe fuera); exit:
  agotada 1 s -> hp 100 + i-frames 2.5 s. CONSERVA sus anillos.
- MORIBUNDA (2da caida y TODAS las siguientes): 6 s tirada (pose
  agotada) + se levanta con 30 hp + 3 s i-frames. Vanilla NUNCA
  muere server-side: guards CH_VANILLA en game_demonize y
  CLIENT_PLAYER_DEATH_STATE (muerte directa canon por si un cliente
  viejo la mata: jamas demonizada).
- FLOAT RUN: correr sostenido a 11 (1.5 s) -> tope rampa +0.03/f
  hasta 14 (~3.2 s totales); pose estado 17 (spr_vanilla_float_run)
  + afterimages locales (Draw_0, obj_quickeffect_fade 0.07/5f) +
  REMOTAS via bitflag PLAYER_POWERBOOST en obj_netclient (el ghost
  del puppet en Step_0 es generico if(powerBoost), NO solo-Sonic).
  maxHSpeed = floatRunCap (var del player, seteada por
  scr_vanilla_v2_step); el clamp de scr_collision_basic usa
  maxHSpeed -> NO hacia falta excepcion como en el fix v3/v4.
- ESTADOS 17/18/19 en player_anims/eanims[VANILLA] (20 entradas);
  paciencia pisa la cadena de Step_2 tras shockedTimer.
- PASIVAS: anillos Vanilla VALEN 4 (server Game.c MakeCreamRing;
  viaja en el u8 worth de SERVER_RING_COLLECTED); Cream 2 si hay
  Vanilla in_game (loop de peers server-side). FORTALEZA:
  scr_player_hurt pierde 15% (Vanilla) / 30% (Cream con Vanilla via
  scr_vanilla_in_match) min 3 anillos, en vez de todos. Bloqueo
  Chocola 65% v2.1 (exeSource) con hurttime 150 + spr_shieldbreak;
  ataque 33% a <90 px (no si exe isHurt) stun 1.5 s; CD compartido
  2.5 s v2.1 (chocolaCd en el player). MINI-EMBESTIDA V2.1: se anuncia
  por red (snd_chocola_dive, indice 114, asset nuevo) desde el cliente
  que la rolla (Vanilla en el 33% cercano, Cream en la custodia) ->
  rama CHOCOLA_NET_HUNT_SMALL del CLIENT_SOUND_EMIT: cada cliente pone
  su Chocola en CHOCOLA_HUNT hacia el exe DESDE DONDE ESTA (sin
  reposicionar, authority=false). Antes solo la veia el cliente que la
  rollaba y el exe recibia el stun sin verla venir.
- TECLA V (scr_vanilla_v2_step): FOLLOW -> GO_CREAM (velocidad 7,
  NO la de caza 14; valida Cream hp>0 y revivalTimes<2); GO/GUARD ->
  RETURN rapido (12). Gate scr_carry_find_hanger == noone (no pisar
  el drop del carry). Custodia en Cream: cura 15% AL LLEGAR (+30 hp,
  rolla el cliente de Cream) + bloquea 1 dano (exe O entorno) o
  stun 33%; consumida -> snd_achivement broadcast -> todos vuelven.
- DES-DEMONIZACION: unico paquete NUEVO (CLIENT/SERVER_VANILLA_
  DEDEMONIZE = 144/145, al final del enum en AMBOS lados, mismo
  orden). Trigger automatico en scr_vanilla_v2_step: esbirro con
  revivalTimes>=2 && state DEAD (stuneado; los esbirros nunca estan
  caidos) a <64 px y rings>=15 -> CLIENT_VANILLA_DEDEMONIZE(nid).
  Server valida (CH_VANILLA, in_game, target != v, PLAYER_DEMONIZED,
  dist<=150 server-side) -> DEL PLAYER_DEMONIZED + SET PLAYER_REVIVED
  ("1 caida mas para re-demonizarse") + broadcast. Cliente objetivo:
  revivalTimes=1, hp 100, i-frames 2 s, paleta normal +
  net_send_palette, destruye obj_demon_indicator. SIN el DEL_FLAG el
  AssertOrDisconnect de CLIENT_PLAYER_DEATH_STATE desconectaba al
  esbirro en su siguiente caida (flag demonizado en server vs
  revivalTimes 1 del cliente).
- MADRE E HIJA: obj_family_indicator (flecha amarilla
  spr_sindicator3, depth -200, >400 px, clientes de Vanilla Y Cream,
  la crea obj_spawnpoint con gate character). Detectores exe/ring de
  Vanilla: obj_vanilla_indicators (clon exacto de amycanon, lo crea
  obj_vanilla en su Create). Cream NO los tiene.
- REQUIERE RECOMPILAR SERVER (worth 4/2 + dedemonize). Validador:
  scripts/vanilla_v2_validate.py (174 checks + sims de reloj).
  Aplicador: scripts/apply_vanilla_v2.py (50 ops, marcadores
  idempotentes; OJO: versiones < final tenian un bug y escribian en
  --dry — siempre git status antes/despues de un dry).

### 7.4.1 HOTFIXES v2.1.1 - v2.2.2 (todos aplicados en el repo del usuario)
- v2.1.1 (crash "obj_player_puppet.isGrounded not set" en obj_chocola
  Step_0 cuando Vanilla es remota): puppet Create_0 + `isGrounded =
  true;` y la regla de sprite FOLLOW usa xspd/yspd (SI viajan por red)
  en vez de isGrounded. Validador: vanilla_v2_1_1_validate.py.
- v2.1.2 (crash "obj_cream.pacienciaState not set" en scr_move_basic:652,
  Cream salta con Chocola encima): la rama CREAM||VANILLA leia vars
  solo-Vanilla; defaults defensivos en obj_cream/Create (pacienciaState,
  moribundaState, ringsSpawn...). Validador: vanilla_v2_1_2_validate.py.
- v2.1.3 (crash "obj_netclient.type not set" en net_tcpprocess:81 cuando
  Vanilla y Cream sueltan anillos casi a la vez): DOBLE bug — el server
  expulsaba al 2.o jugador (cooldowns de habilidades GLOBALES) y el
  handler del paquete de kick leia `type` sin definir (bug del juego
  base). Fix cliente: leer [u8 reason][string msg] + break que faltaba.
  Fix server: cooldowns POR JUGADOR (PeerData.plr_cooldowns, Server.h +
  states/Game.c). REQUIERE recompilar server. Validador:
  vanilla_v2_1_3_validate.py (incluye lint del stack de red completo).
- v2.1.4 (fix de sonido, "cuando Chocola stunea no se oye el sonido de
  stun al exe"): en scr_chocola_stun_signal el grito vivia DESPUES del
  return del dedup (exe ya stuneado => golpe de Chocola mudo) y cuando
  sonaba era SOLO el grito. Ahora suena golpe canonico (snd_exe_stun,
  mismo que parry/laser/contra-golpe) + grito (scr_exe_stunsound),
  ANTES del dedup y siempre; el golpe viaja por red (3D en los demas
  clientes). Solo cambia scr_chocola.gml, CERO server. Validador:
  vanilla_v2_1_4_validate.py (regresion 2.1.1+2.1.2+2.1.3 incluida).
- v2.2.1 (linking, el proyecto NO ABRIA tras v2.2): los .yy de los 4
  net_* traian parent folders/Scripts/Net.yy (carpeta nunca dada de
  alta en el .yyp) -> reparent a folders/Scripts/Networking/
  Specific.yy (junto a net_projectile/net_sounds). Cero .yyp/.gml/server.
- v2.2.2 (el proyecto ABRIA pero NO COMPILABA — dos bugs del
  importador TTB invisibles para el IDE):
  * CRASH IndexOutOfRange en GMObject.GetEventName_Simple: los .yy
    de obj_metal/obj_amelia/obj_blaze/obj_metalamy traian el
    eventList con DOS entradas de campos invertidos:
    "eventNum":0,"eventType":64 y "eventNum":0,"eventType":76
    (tipos de evento inexistentes; la tabla del compilador llega a
    ~14). Los reales: eventType 8, num 64 (Draw GUI) y 76; ref
    upstream obj_aiz_zipline (type=8 num=76). Fix: reescritura
    textual de esas 2 lineas en los 4 .yy.
  * ~200 "File missing for GMSprite": cada .yy declara su capa
    GMImageLayer con GUID G1 pero el PNG de cada frame se guardo
    como layers/<frame>/<G2>.png (G2 distinto: dos tiradas del
    generador). Fix: creados los 1.161 layers/<frame>/<G1>.png
    copiando el PNG existente en cada dir (8.190 ya existian bien).
    Abarca los 148 sprites TTB + spr_char_info (16 f) y
    spr_lobby_icon (13 f), que mezclan layers del upstream.
    Los <G2>.png viejos quedan huerfanos (inofensivos).
  Fix integrado + validador: scripts/fix_v22_compile.py (0 missing,
  eventList exacto {(0,0),(3,0),(8,0),(3,2),(2,4),(8,64),(8,76),
  (7,7)}, parents OK). Entregable: vanilla_v2_2_2_compilefix.zip.

## 8. CONVENCIONES Y TRAMPAS DEL CODIGO (lecciones pagadas — leer ANTES de editar)
1. SANGRIA MIXTA (mapa verificado en vanilla-v2): ESPACIOS de 4 en
   scripts/scr_survivors, scr_player_hurt, scr_carry, scr_parry,
   net_sounds, net_state_game, net_packets, scr_move_basic y
   obj_amycanon_indicators (este a 8); TABs en objects/obj_vanilla*,
   obj_netclient, obj_spawnpoint, pets y la mayoria de objects/*.
   Verificar SIEMPRE con `sed -n 'Np' archivo | cat -A` (o python
   repr) antes de intentar un match; hay espacios finales tras
   'else' y '{' en archivos del usuario (ej. obj_vanilla/Create_0).
2. Editar .gml SIEMPRE con script aplicador (scripts/apply_*.py) con
   verificacion de match exacto == 1 vez. Nunca Edit directo en archivos
   grandes (incidente: 554 lineas de diff por TAB->espacios).
3. Tras editar, correr el validador (scripts/*_validate.py). Checks fijos:
   sin CR, sangria consistente, llaves/parens balanceadas, contenido intacto.
4. .yy de indicadores: nacen con visible:false y en este runtime Draw GUI NO
   corre para invisibles. Todo indicador necesita: Step que ponga
   visible=true cuando haya algo que senalar + if(!visible) return en
   Draw_64 + Draw_0.gml VACIO (0 bytes) + eventList del .yy con los eventos.
5. && cortocircuita en GML: una macro/variable no definida explota SOLO
   cuando esa rama se evalua (crash a destiempo, caso del tarot). Las macros
   AMY_CANON_* se definen en obj_amy_canon/Create_0.gml junto a sus hermanas.
6. Sprites de flecha: 32x16 origin 3 pero bbox visible x[20..31] => la punta
   queda a la derecha del punto de dibujo. Dibujar PEGADO al player en
   (player.x, player.y) rotando hacia el objetivo. NUNCA anadir offsets
   extra hacia el objetivo (leccion de flecha-pegada-v2).
7. Instalar zips: extraer sobre la RAIZ del proyecto (la carpeta con .yyp)
   con GameMaker CERRADO; aceptar sobrescribir; recompilar F5. El server
   solo se recompila si el zip toca .c/Config (el worklog de cada task lo
   dice).
8. Server: anticheat:false permite mods de cliente. Conectar por 127.0.0.1
   = op (pasa duplicados); por IP LAN no es op (necesita allow_duplicate_ip:
   true para 2 ventanas en el mismo PC).
   CONFIRMADO EN VIVO (26/10): con anticheat:true, nuestro cliente (Amy
   Canon + Sonic Quiz + DLL portfix) da checksum 0 -> mod_tool=true ->
   NO puede ser elegido exe (CharSelect.c:71 exige !mod_tool) -> si TODOS
   son modificados charselect_choose_exe devuelve false -> RAssert de
   CHARSELECT.C:255 falla -> loop mapvote->charselect->lobby sin iniciar
   partida NUNCA. Con anticheat:false, mod_tool queda false y arranca
   normal. Config correcta para server + cliente propios de comunidad:
   anticheat:false (los bans por UDID siguen funcionando).
9. angle_difference/point_direction/degtorad: built-ins disponibles. En
   pantalla Y crece hacia abajo => los draws usan _y - sin(a)*d.
10. ERRATAS QUE ROMPEN LA COMPILACION (vanilla-v2-fix1): el validador
    comprobaba logica pero NO sintaxis pura. Dos clases se colaron:
    (a) insertar elementos despues del ULTIMO de un array (snd_parry
    era el final de global.net_snds sin coma -> pegar snd_mermer:
    "expected ',' or ']'"); (b) 'break:' con DOS PUNTOS en un switch
    ("unexpected symbol ':'"). Ambas vivian en las CADENAS del
    aplicador (apply_vanilla_v2.py). REGLA: todo parche que empalma
    con el final de una lista debe anadir la coma al elemento previo;
    y tras aplicar, correr scripts/gml_syntax_audit.py (0 sospechosos
    = compile limpio de esas familias; calibrado: 875 .gml del repo,
    0 falsos positivos). Ya integrado como seccion 13 del validador
    de vanilla v2 (check 'sintaxis <archivo>' por cada GML tocado).
11. avCharacters (slots de pj): NUNCA acceder directo con
    avCharacters[ch] ni duplicar el literal (causa del crash "Index [13]
    out of range [11]" del 31/10: 4 de 7 copias quedaron con 11 slots
    tras v2.2). Todo pasa por scr_avchar_get / scr_avchar_set /
    scr_avchars_reset de scr_characters.gml. Lo mismo chars[] del lobby:
    obj_lobby/Draw_0 ya clampa sprInd antes de indexar.

12. SPRITES LAYERED (hudbar-v2.5): al anyadir frames a un sprite por
    script, el composite <frameGuid>.png en la RAIZ de sprites/<spr>/ es
    OBLIGATORIO (la texture page NO mira layers/). El PNG interno va en
    layers/<frameGuid>/<capaDefault>.png con el GUID de la capa default
    del .yy (no un GUID aleatorio). Sintoma de composite perdido:
    sprite renderiza basura/nothing solo para los frames nuevos. Auditor
    reutilizable: scripts/audit_sprite_frames.py del workspace del agente.
    Los ~85 PNG huerfanos por carpeta (raiz+layers, GUIDs del TTB
    original) son casi seguro el arte de Silver/Shadow/Lord X/Koloosos
    para el port futuro: NO borrarlos.


14. COOLDOWN DEL SERVER vs RECARGA DEL CLIENTE (trampa-v2.8): el
    server JAMAS debe ser mas lento que la recarga legitima MAS RAPIDA
    del cliente (o come paquetes en silencio: el cliente ya gasto su
    recarga y sueno el spawn). Y ojo con los "max N vivas POR jugador"
    compuestos con entidades de vida larga: si vida > recarga, TODA
    colocacion del hueco vida-recarga se descarta sin feedback. Sintoma
    universal: "el cliente lo hace pero en el server no aparece".
    REGLA: cooldown server <= recarga minima legitima (trampa 15 s,
    bola de fuego 4 s) y sin limites de vivas: nid por entidad.
15. FISICA DE PROYECTILES EN EL SERVER SIN COLISION DE MAPA
    (blaze-v2.9): el server no tiene el tilemap; para que un proyectil
    REBOTE, cualquier cliente reporta el choque (nid + componentes a
    invertir + posicion del solape) y el server voltea la velocidad.
    DOS sincronizaciones obligatorias: lockout por entidad (todos los
    clientes ven el mismo choque y reportan casi a la vez: gana el
    primero) y throttle local (no re-reportar cada frame mientras
    llega el arreglo por TCP). Clasificar el eje del choque probando
    POR DONDE ESCAPA la mascara (retroceder 2 ticks de velocidad por
    eje), nunca con 1 px (el solape llega a ser de un tick entero).
    La chispa del choque va con scr_effect_quick LOCAL (net_quick_
    effect la reenvia a todos y se multiplica por cliente).

## 9. PENDIENTES / esperando al usuario
- v104 (FIX ZOOM + ICONO + BOTAS): pendiente PROBAR en partida real
  (RECOMPILAR el server OBLIGATORIO por las botas del ItemBoxMap.c).
  Guion: (1) caja grow: el rompedor crece al 150% y la pantalla
  QUEDA ENTERA (mundo mas chico alrededor, sin esquinas con basura);
  (2) caja shrink: idem al reves (mundo mas grande); (3) al expirar
  el zoom la vista vuelve a 480x270 limpio; (4) el susto de la
  darktower vuelve a hacer su flicker de tamaño; (5) icono del exe
  al lado de la barra del duelo LV 20 SIN cortarse; (6) Tails rompe
  una caja de BOTAS con el laser y las COBRA (musica speedboost +
  tope +3 con freno manual — NO la corrida forzada del kaf).
- v103 (SHRINK/GROW + GM2043 + BIT 7 + METAL AMY): pendiente PROBAR en
  partida real (RECOMPILAR el server OBLIGATORIO: tipos 5/6 + pesos +
  regla pid shrink en C). Guion: (1) caja shrink rota por un survivor
  -> el EXE (y demonizados) se ven al 50% en TODAS las pantallas y SU
  camara se acerca; el EXE recibe +50% de dano y su golpe no alcanza
  de lejos (probar contra un survivor pegado y a 3/4 de cuerpo); (2)
  el EXE rompe un shrink -> los SURVIVORS encogen (viceversa de la
  duena); (3) caja grow: el rompedor crece, cada golpe que le entra
  se niega con destello de escudo y su duracion baja de a 3 s (~3
  bloqueos con 10 s); el EXE la rompe y NO crece (v74); (4) parry de
  Sonic a una FLECHA DEMONIZADA de Fleetway: ahora SI vuelve cian en
  variante stun (el GM2043 la habia muerto); (5) Chaos en slime o FW
  Amy volando: SIN escudo electrico falso; una caja electrica
  recogida por FW Amy volando: escudo real visible en ambas. Ver
  LEEME_V103_SHRINK_Y_GROW.txt.
- relay-v1.3: pendiente PRUEBA REAL CON JUGADOR EXTERNO por el relay.
  Setup listo: server v1.3 + cliente con DLL portfix IP:PUERTO +
  anticheat:false CONFIRMADO arrancando partidas. Solo falta: alguien
  de fuera entra con IP:PUERTO al puerto del log "players can join
  at" -> debe ver el join con SU IP REAL (no 127.0.0.1). Avisar de
  cualquier rareza con pantallazo.
- anticheat: RESUELTO (26/10) — era el loop RASSERT de CharSelect con
  todos los clientes modificados; solucion = anticheat:false (ya
  documentado en lecciones, punto 8).
- conexiones fantasma: RESUELTO (26/10) — scanners de internet, normal
  e inofensivo (ver 6.2, diagnostico completo).
- enet: submodulo sin incluir en el repo GitHub => un clone fresco no
  compila (ver seccion 6). Decidir: commitear enet/ o dejar instrucciones
  de clonado en el LEEME.
- endings-v2: pendiente CONFIRMAR en partida real (prueba rapida en
  LEEME_ENDINGS_V2.txt: ronda con escapados => musica completa y salto
  al lobby ~1s despues de que termine la cancion).
- flecha-pegada-v2: pendiente PROBAR en partida (calibracion 14px / 20 grados
  ajustable en un minuto si no convence).
- LMS v5.0: pendiente PROBAR en partida real (2 ventanas: EXE mata al
  2do superviviente -> banner + Undefeatable + reloj 4:42 + Sonic a
  100; mitad de golpes bloqueados; stuns de 5 s; sin marca de Metal
  Amy). OJO: RECOMPILAR el server (enum nuevo en los 2 lados).
- carry-v1: pendiente PROBAR en partida real (2 ventanas: colgarse de un
  Tails volando, soltar con Z, soltar con V, auto-sueltas, y notar la
  acometida/tarot de Amy a 14). Guion de 8 pasos en LEEME_CARRY_V1.txt.
- (Los 2 bugs originales del tarot y los sensores ya estan cerrados por
  bugfix-tarot-v1. Worklog y CACHE sincronizados con el repo 26/10.)
- v76: pendiente PROBAR en partida real (recompilar server OBLIGATORIO):
  (1) caja en Volcano Valley cuando erupciona la columna -> se reubica
  sola; (2) anillos/cajas apareciendo en sitios variados (no repiten
  zona reciente); (3) romper cajas normal (regresion del nucleo v63).
- v77: pendiente PROBAR en partida real (recompilar server OBLIGATORIO):
  en Not Perfect las cajas deben aparecer DENTRO de la zona actual y
  mudarse con cada cambio (cada ~20 s, ~5 s al final); antes de que
  cambie la zona, romper una caja (regresion v63/v74); verificar que en
  el ultimo minuto (cambios cada 5 s) el server no se cae y las cajas
  siguen la rotacion; en OTROS mapas todo igual que v76.
- v79 (ANDROID): pendiente CONFIRMAR que tras borrar el runtime viejo
  (2026.0.0.23) + clean cache y recompilar, la app YA NO se cierra sola
  y el log de Igor muestra TODAS las lineas "Copying" desde
  runtime-2026.1.0.28 (ver LEEME_V79.txt). Si se confirma, cerrar este
  punto; si no, seguir el plan B del LEEME (Runtime Feeds / borrar
  GMS2CACHE del proyecto / reinstalar IDE).

## 10. HERRAMIENTAS PROPIAS (scripts/)
- IMPORTANTE (26/10): la carpeta scripts/ del workspace NO existe en este
  sandbox (rollback). La lista de abajo es el inventario HISTORICO; si se
  necesita una herramienta, recrearla segun la descripcion de su entrada
  en worklog.md. Convencion del proyecto: scripts/apply_<task>.py =
  aplicador de ediciones quirurgicas (match exacto == 1 vez, TABs
  literales); scripts/<task>_validate.py = validador post-edicion.
- (30/10, vanilla-v2) scripts/ EXISTE de nuevo en este sandbox con:
  apply_vanilla_v2.py (+v2_content.py), vanilla_v2_validate.py (195
  checks, seccion 13 = sintaxis), apply_flybuff_v1_*.py,
  flybuff/carry validadores, y gml_syntax_audit.py (AUDITOR
  SINTACTICO GML reutilizable: `python3 scripts/gml_syntax_audit.py`
  audita los GML de la ultima task; `--all` audita los 875 del repo.
  Caza: comas faltantes id+id/]+id dentro de expresiones, 'break:'/
  'continue:', ternarios encadenados a profundidad 0 (excluye
  accessor [?), desbalance de llaves. Entiende $hex, #hex, strings
  multilinea y el separador de sentencia por salto de linea).
- Aplicadores de parches (historico): apply_bugfix.py, apply_arrowfix.py.
- Validadores (historico): bugfix_v1_validate.py, flecha_roja_v1_validate.py,
  hammer_v1_validate.py, td2dr_validate.py.
- Recon/extraccion del juego (historico): td2dr_parse.py, td2dr_qoi_*.py,
  td2dr_extract.py, td2dr_amy_final.py, td2dr_server_*.py.
- Fraymakers (historico): fra_extract.py, analyze_fra.py, analyze_fra2.py.
- Misc (historico): check_arrow_colors.py (colores de sprites de flecha).

- (2026-11-25, v82) check_v82.py / sim_v82.py / tools_v82/ viajan DENTRO del zip
  (raiz: validador y simulador; tools_v82/: apply_v82_core.py +
  apply_v82_hooks.py + apply_v82_fix2.py reconstruyen los 15 archivos
  sobre un clon limpio de e0cb2b8d, en ese orden). check_v82.py [repo]
  = sintaxis GML con lexer, anclas de orden de los ganchos, uniforms por
  etapa, .yyp, git = 18 archivos. sim_v82.py [mods] [repo_con_sprites]
  [png] = numeros desde las macros reales + el shader real compilado en
  WebGL1 (Playwright + Chromium, requiere la venv con numpy/Pillow).
  Delivered first as "v81" by this session and relabelled: the v81 label
  belongs to the claims delivery.
## 11. CHANGELOG DEL CACHE
- 2026-11-29 (v105 — KRIS: RETRATO PROPIO DEL LOBBY): pedido minimalista
  de la duena: «crea una spr_menu_ para kris que sea un place holder ya
  que yo le pondre la imagen que le falta solo crea eso nada mas y
  conectalo». Hecho EXACTO y nada mas. NEW sprites/spr_menu_kris/
  (1-frame 214x205 RGBA placeholder magenta/negro "KRIS", origin custom
  107/205 bottom-centre, texture group Menus, parent Gifs; template
  byte-pattern = spr_menu_sallycanon, the proven 1-frame portrait of
  this same game/runner). .yyp: ONE line added at the alphabetical slot
  (after spr_menu_knux), 2545 -> 2546 resources, git diff 1+/0-.
  obj_lobby/Create_0.gml: chars[15] Kris stops borrowing spr_menu_knux
  and uses spr_menu_kris (array still 21 entries; knux keeps chars[1]
  and its own About page; spr_char_info_kris plate was already his).
  Zero server impact, zero mechanics, zero balance. The owner
  replaces the art from the IDE (import over frame 0; any size is
  fine, GM rewrites the .yy metadata on save).
  LESSON (rule: learn the local format before hand-writing resources):
  this repo has NO folders/*.yy and NO texturegroups/* on disk — those
  paths are VIRTUAL ids resolved by the .yyp `Folders`/`TextureGroups`
  arrays; sprite image data lives TWICE (frame png at sprite root +
  layers/<frameGuid>/<layerGuid>.png, byte-identical); .yyp resource
  entries are alphabetically ordered compact JSON with trailing
  commas (strict parsers choke — strip `,}`/`,]` first).
  check_v105.py NEW (59 OK / 0 FAIL): tree state, .yy key-by-key parity
  with the proven template, project-wide GUID uniqueness, PNG
  214x205 RGBA + visible placeholder, .yyp parse + 2546 + 1+/0- diff
  + neighbour-identical line format, chars[] 22 slots (1=knux,15=kris),
  v104 fixes intact, v98b..v104 suite re-run 0 FAIL. Tree guards of
  v98b/v98c/v98d/v99/v100/v101/v102/v104 (all 8) patched on the fly to
  accept the v105 flight state; parsers now strip git's C-quoting
  (the .yyp has spaces in its name) and the new sprite folder is ONE
  collapsed untracked dir entry (same pattern as every version).
- 2026-11-29 (v104 — FIX ZOOM GROW/SHRINK + FIX ICONO DEL EXE + FIX
  BOTAS POR PROYECTIL): 3 bugs reportados por la duena con capturas.
  (1) ZOOM DESCOLOCADO: el v103 dejaba la vista != puerto vivos y el
  runner de Windows dejaba de estirar la superficie a la ventana
  (mundo 1:1 en una esquina + basura del frame anterior). FIX todo
  en obj_camera: mientras dura el zoom, trio vista+puerto+
  superficie del MISMO tamano + presentacion MANUAL en Draw_77
  NUEVO (Post-Draw, auto-draw off durante el zoom, draw_surface_
  stretched al rect de application_get_position — patron del
  marijuna crystalcontroller); Destroy + CleanUp NUEVOS devuelven
  el auto-draw si cambia la sala en pleno zoom; EN REPOSO cero
  writes (el susto de la darktower RECUPERA su flicker 480±60, que
  el v103 machacaba). eventList del obj_camera.yy 3 -> 6 eventos.
  Limitacion documentada: overlays de GUI alineados al mundo
  (auras Amelia / lv Kris / nicks majong) levemente desplazados
  durante los 8-10 s del zoom. (2) ICONO DEL EXE RECORTADO en la
  esquina: los spr_lobby_exeicon* (los 7) tienen origen CENTRADO
  (29, 29..31) y el draw v99 suponia (0,0) -> media imagen fuera
  de pantalla. FIX: descontar sprite_get_xoffset/yoffset en
  obj_playerui/Draw_64. (3) BOTAS POR PROYECTIL: excepcion v98d en
  ItemBoxMap.c (proyectil + ITEMTYPE_BOOTS => reward 0) REVOCADA
  por la duena — el dueno del laser cobra TODAS las cajas de buff
  (quedan dueno 0 / dueno = Exe => nadie, v74; SHRINK identidad
  real v103). RECOMPILAR SERVER. RESPUESTA a la duena: cero
  confusion speedboots_box (obj_itembox tipo 4 = bootsTimer, Power
  Sneakers clasico con control total) vs kaf box (obj_kaf_
  speedboobster = isBoosting, corrida forzada creepypasta; OTRO
  objeto/OTRO paquete, INTACTO). check_v104.py 67 OK/0 FAIL;
  parcheados al vuelo v104: v98d/v99 (regla de botas + icono),
  v100/v101/v102/v103 (arbol + cero .yy con la excepcion del
  obj_camera.yy documentada).
- 2026-11-29 (v103 — CAJAS SHRINK/GROW + GM2043 + BIT 7 + METAL AMY):
  pedido de la duena: caja SHRINK (encoge al EQUIPO CONTRARIO del
  rompedor 8 s: 50% de tamano, camara al mismo factor "que quede
  acorde", hitbox de ATAQUE al 50%, +50% de dano recibido, acaba si
  muere/queda moribunda) y caja GROW (el rompedor al 150% por 10 s,
  bloquea cada golpe con 1 s de iframe pagando 3 s de duracion).
  SPRITES de la duena ya commiteados (spr_shirk_box/spr_grow_box,
  verificado .yyp + resource_order). SHRINK amplia la regla v74: es
  ANTI-equipo ("si es surv afecta exe si es exe surv") -> el server
  manda el pid REAL del rompedor aunque sea el Exe (los clientes
  computan el bando contrario con el; el veto v74 intacto para los 5
  buffs + grow). CERO protocolo nuevo: todo deriva del SERVER_BOX_STATE
  (bando del rompedor via puppet master_id->isDemonized, fallback
  exeId). TAMANO via scr_wss_draw (factor compuesto: los 22 Draws +
  puppet lo ganan sin editar un solo draw; identidad bit-a-bit
  preservada). CAMARA: obj_camera gana vw/vh + zoomCur con lerp
  (240x135/720x405/480x270, jamas mayor que el room) y los 7 emitters
  de audio siguen el centro dinamico. HITBOX de ataque en las DOS
  superficies: puerta maestra del puppet Step (rectangulo anclado a
  pies + TODOS los pads escalados por _shkAtkF, incluidos los de Amy
  Canon) y scr_attack_place_puppets (helper NUEVO en scr_player_hurt)
  envolviendo el instance_place_list identico de los 22 personajes.
  Dano +50% = modificador de victima junto al cyber v82. Fin por
  muerte (instakill, patron botas v69) o moribunda (tick de
  scr_move_basic con guard variable_instance_exists). GROW = familia
  de pasivas de bloqueo (deterministico antes que la Tower aleatoria,
  criterio v90), FX shieldbreak difundido. GM2043 x5: los deflects
  v99 NO aplicaban (var dir/var dmg de OTRAS ramas de la misma funcion
  net_state_game shadoweaban las variables de instancia dentro de los
  with(); el guard del bolt leia la local dmg SIN ASIGNAR -> 0<=0
  saltaba todas las flechas) -> self. (patron del tick del fireball
  v2.9). BIT 7: SLIME/DJ/ELECTROSHIELD comparten bit 7 y el receptor
  lo lee como electroShield para TODOS -> un Chaos en slime o una FW
  Amy volando dibujaban un ESCUDO FALSO (visual) -> bitflags2 = 3
  bytes al final [173, 211, flags] (patron v82: buffer UDP FIJO relee
  bytes viejos, por eso doble etiqueta; el bit 7 se sigue escribiendo
  para clientes viejos; server relay VERBATIM, 0 cambios C para esto).
  METAL AMY: pasiva DATOS TACTICOS (v93, recarga doble del dash en
  scan) RETIRADA; Jinna NO tiene pasiva de cooldown (su +2 es el
  PODER por capturas scr_jinna_power — duena decidira si era otra
  cosa). SERVER: ItemBox.h tipos 5/6 + ItemBoxMap pesos
  30/17/13/12/13/7/8 + regla pid shrink -> RECOMPILAR. SUITE: modulo
  Cajas 4 -> 8 filas. check_v103.py 153 OK/0 FAIL; parcheados al
  vuelo v98b/c/d, v99, v100, v101, v102 (cadenas de arbol + formato
  botas v98d + self.dmg en v99). v97/v98/v98_pass2 ya fallaban en HEAD
  limpio ANTES de v103 (drift de commits "ewe": enums 197 del v102,
  tabla pool v100, KRIS_LV_XP_NORMAL 3) — verificado con git stash,
  no se tocan (v99+ los reemplaza).
- 2026-11-28 (v102 — AUDITORIA DE ESCUDOS): pedido de la duena «aver
  que otro bug hay en el juego con los escudos y eso... no quiero mas
  sorpresas». Auditoria completa de todos los caminos de
  escudo/bloqueo/dano. HALLAZGO 1: el zap del escudo electrico
  (scr_player_hurt) corria por CUALQUIER dano > 0 y sin filtro de
  bando — un peligro del MAPA rompia el escudo y stuneaba al exe mas
  cercano atacando (castigo sin culpa) y un aliado saltando cerca le
  robaba el zap al exe real. FIX: zap solo si el golpe vino del bando
  EXE (exeSource || attackerNid) y busqueda filtrada a puppets
  globalExe||isDemonized. HALLAZGO 2: el laser de Tails era de
  INSTANCIA UNICA en el cliente (guard del spawn) mientras el server
  permite 3 (cooldowns por jugador: 2+ Tails) — el 2.o laser era un
  FANTASMA invisible e imposible de parrear; y destroy/deflect/tick/
  HIT apuntaban a "la primera instancia". FIX patron fwId: id u16 AL
  FINAL en todos los paquetes del tproj + CLIENT_TPROJECTILE_DEFLECT_
  ID / CLIENT_TPROJECTILE_HIT_ID (al final del enum en los dos lados,
  server valida id+tag); buffer_read_s devuelve -1 sin id (server
  viejo): fallback al comportamiento de siempre. Server C incluido:
  RECOMPILAR. gcc -fsyntax-only limpio.
- 2026-11-28 (v101 — CASTIGO AUN CON LAG): pedido de la duena «el
  bloqueo debe castigar ataques terminados — si el jugador tiene
  demasiado lag termina el ataque antes de que el server se entere y,
  como termino en su cliente, el juego no lo contaba». El gate v3.0 de
  scr_parry_stun_signal (solo castigar ataques ACTIVOS en la pantalla
  del ATACANTE) regalaba inmunidad por lag. RETIRADO por completo: la
  negacion ocurrio de verdad en el cliente de la VICTIMA (la autoridad
  del golpe) y su senal viaja por TCP — un ataque terminado antes de
  que la senal llegue es el caso a castigar. El dedup shockedTimer
  queda (no re-stun por las senales repetidas del mismo bloqueo); el
  pool ya contaba igual desde el v100. Checks viejos parcheados al
  vuelo v101. CERO server (solo scr_parry.gml).
- 2026-11-28 (v100 — EL BLOQUEO SIEMPRE CUENTA): fix del parry/escudo
  (Kris/Sonic/Amy Canon) tras el reporte «bloquea pero daña; niega sin
  stun; stunea sin Love». TRES causas: (1) la SENAL de stun de la
  negacion vivia DENTRO del throttle de 200ms de los FX — un 2.o ataque
  negado en esa ventana quedaba SIN senal y el camino del atacante falla
  a alta velocidad: ahora las senales salen SIEMPRE (TCP, receptor
  deduplica; el throttle queda solo para ting/FX/shake). (2) el -35 al
  pool SOLO ocurria si el stun se aplicaba: exe ya stuneado (deflect
  devuelto) o espejo krisLvNet atrasado en el cliente del ATACANTE ->
  bloqueo sin Love. Ahora el pool cae IGUAL en el bloqueo (ramas nuevas
  en los dedups de try_stun/stun_signal, gates con ringOff TCP de
  respaldo via helper scr_kris_exe_pool_ready, throttle 250ms en
  pool_hit contra el doble-fuego de los dos caminos). (3) el tap de C/V
  se perdia durante isAttacking/isSpinCharging/rebote (solo el aire
  tenia buffer v90) -> escudo que nunca abria: BUFFER GENERAL (_hardOk
  duros + transitorios despejados al arranque). CERO server. Reglas
  intactas: direccional -8, gate v3.0 del stun, tierra/CD, tweak
  KRIS_LV_XP_NORMAL 3 de la duena.
- 2026-11-28 (v99 — PARRY DEVUELVE TODO + BALANCE): 6 pedidos. (1)
  ATRIBUCION en TODOS los proyectiles (patron v98d): bala de Metal
  Amy + flecha demonizada de Fleetway + bola demonizada de Blaze
  guardan ownerNid y lo pasan a scr_player_hurt (attackerNid): si
  rompen un escudo electrico, el ZAP cae sobre su dueno — y el de la
  bala ES EL EXE ("excepto si son exes esos son ejecutados"). El
  server difunde owner en los spawns de mabul/bfire (fwbolt ya lo
  traia). (2) PARRY DEVUELVE los 3 proyectiles exe-side (patron del
  deflect del laser): CLIENT_METALAMY_BULLET_DEFLECT (state 3: aturde
  3 s al killer), CLIENT_FWBOLT_DEFLECT (u16 fwid, state 4: SOLO la
  demonizada damage>0 — vuelve convertida en la variante stun dmg 0),
  CLIENT_BLAZE_FIREBALL_DEFLECT (u16 nid, state 5: vuelve anti-exe).
  El ESCUDO de Kris los BLOQUEA sin devolver (como el laser). Las
  stompballs de Exetior son SOLO efecto (no dañan: fuera). (3) NERF:
  guard CHARACTER_KRIS en scr_weak_mark_hit — Kris inmune a la marca
  de CD de Metal Amy y Jinna ("bajo ningun prospecto"). (4) La barra
  del LV 20 usa el ICONO DEL EXE del lobby (spr_lobby_exeicon*, switch
  del charselect) a la IZQUIERDA de la barra. (5) compilar_server.bat:
  cierra el exe ABIERTO automaticamente (sin el [S/N]). (6) DAÑOS:
  Exetior 50 / exe normal 45 / Exeller 40 / Chaos 35 / Metal Amy 30 /
  Jinna 45 (plano: el bono de atrapadas ya NO engorda el golpe — sigue
  en agarre/trampa). RECOMPILAR CLIENTE+SERVER JUNTOS (3 paquetes
  nuevos + owner en 2 spawns).
- 2026-11-28 (v98d — STUN AL CAUSANTE + CAJAS COBRAN AL LANZADOR): 2
  pedidos de la duena. (1) "buscar al que causo el ataque y aplicarle
  el stun tambien": el nid del tirador VIAJA en el paquete de spawn
  del laser desde siempre (net_state_game solo lo usaba para isOwner
  y lo tiraba) — ahora el laser lo guarda (ownerNid) y lo pasa como
  8.o param de scr_player_hurt (attackerNid=-1 default): el zap del
  escudo electrico stunea al DUENO exacto, sin distancia ni
  "atacando"; la heuristica v92 queda de FALLBACK (melee/hazards).
  (2) "si un proyectil destruye una caja no cuenta para el que la
  destruyo": CLIENT_BOX_ACTIVATE gano un 3.er campo (owner u16; melee
  escribe 0) y ItemBoxMap cobra al DUENO. EXCEPCIONES: BOTAS (type 4)
  = nadie ("tener la speed sin querer seria una pendejada"), dueno
  0/Exe = nadie (v74). Monitores Kaf (KindAndFair.c + Step_2 del
  kaf_speedboobster) INTACTOS. OJO: itembox_activate perdio el param
  is_proj (pid ya resuelto por el caller, unico caller). RECOMPILAR
  CLIENTE+SERVER JUNTOS (el formato de CLIENT_BOX_ACTIVATE cambio).
  Con 2+ Tails: instance_place en la caja manda el nid del laser QUE
  TOCA, no el primero (hasta 3 vivos). fw_bolt (Amy Fleetway) NO
  lleva nid de dueno — mismo patron pendiente si se pide.
- 2026-11-28 (v98c — FIX CRASH DEL ESCUDO ELÉCTRICO): «Variable
  obj_player_puppet.isJumping(100191, -2147483648) not set before
  reading it» (crash real de la dueña: obj_tails_projectile ->
  scr_player_hurt -> romper escudo eléctrico). Bug v92 PREEXISTENTE
  (v98b no lo causó): el zap del escudo roto lee _pp.isAttacking ||
  _pp.isJumping || _pp.isSpinning sobre TODOS los puppets, pero
  isJumping/isSpinning NO viajan por red ni tenían default en el
  Create del puppet — y si isAttacking=true el || corta antes, así
  que el crash SOLO sale con un puppet NO-atacando en el room (por
  eso sobrevivió los playtests con el atacante en pleno golpe).
  Fix: defaults defensivos en el Create (isJumping = false;
  isSpinning = false;), mismo patrón del isDead v76 / isGrounded
  v2.1.1. REGLA para todo lo que lea estado en puppets: cada _pp.VAR
  que lea cualquier sistema exige default en el Create (check_v98c.py
  extrae los _pp.VAR reales de scr_player_hurt y exige default para
  cada uno: el check que habría atrapado el v92). NOTA de repo: la
  dueña commitea los zips upstream tal cual (v98b = «ewe» fd4c159b);
  tras un commit suyo el árbol queda LIMPIO y los checks de
  «modificados = N» dan FALSOS FAIL (real: []) — hacer los checks de
  estado git state-aware (limpio / overlay clásico / vuelo de la
  versión siguiente; ya nos pasó con el «ewe» del v89).
- 2026-11-27 (v98b — FIX DEL DUELO FINAL: anillo activo tras el LV 20
  en el 1v1 + TIEMPO INFINITO del duelo — reporte de la duena):
  CAUSA RAIZ del anillo: el gate v98 exigia lms_natural, que se setea
  UNA VEZ al arrancar el show (lms_natural = !kris_show en el disparo,
  Game.c) y el LMS es LATCH — en el camino NORMAL (Kris llega a LV 20
  con mas gente viva -> show AUTOMATICO del item 7 con lms_natural
  = false -> luego caen los demas) lms_natural quedaba false PARA
  SIEMPRE y ring_off JAMAS disparaba: el anillo que aparecio durante
  el show (map_tick lo spawnea a los 60 s y lo activa a los 50 s de
  reloj; con el reloj extendido a 232 s del show vuelve a cruzar la
  marca) seguia LISTO y Kris escapaba en pleno 1v1. FIX: nuevo helper
  estatico game_kris_alone() (MISMOS criterios del gatillo del LMS:
  in_game && id != exe && !(DEAD|DEMONIZED|ESCAPED), alive == 1 &&
  CH_KRIS — CAUGHT cuenta vivo, igual que el conteo del disparo) y el
  gate pasa a VIVO: kris_lv >= 19 && lms && lms_char == CH_KRIS &&
  game_kris_alone() && !ring_off, cada tick; lms_natural queda
  DOCUMENTAL (ya no gatilla nada). SEGUNDA desviacion (spec original
  de v98: «volvera a estado inactivo»): v98 DESTRUIA el obj_bigring —
  ahora RING_OFF lo devuelve al estado «recien aparecido»
  (sprite_index = spr_bigring, el sprite de los 10 s de espera; el
  Step del obj_bigring SOLO acepta spr_bigring_ready -> imposible
  escapar) y el server DESCARTA CLIENT_PLAYER_ESCAPED con ring_off
  (antes: CERO validacion server del escape — cualquiera con el
  paquete "escapaba"; ahora manda el server). TIEMPO INFINITO
  (pedido): con ring_off el bloque del reloj congela el acumulador
  (time += server->delta contra el -= del final del tick: bloque
  estable que re-entra en vano) -> SIN TIME_SYNC (la aguja se congela
  sola: timeFrame solo avanza con ese paquete; el HUD dibuja el
  INFINITO en su lugar), sin anillos por reloj (anti-stall: no
  renacen) y SIN ED_TIMEOVER — la ronda solo acaba con Kris o el exe
  en el suelo. El ∞ del HUD: el «8» de spr_counter (frame 8, orden de
  frames = orden del array del .yy; frame 10 = «:») girado 90 grados
  (dos bucles lado a lado, misma placa negra + glifo brillante, CERO
  sprites nuevos), en (238, 15) — OJO: el +90 de GM gira ANTIHORARIO
  en pantalla (la aguja del reloj del propio HUD usa -45*timeFrame
  para girar horario), asi que el contenido girado cae ARRIBA-DERECHA
  del punto de dibujo (x' en [px, px+14], y' en [py-10, py]). El
  primer intento (252, 6) suponia arriba-izquierda y el glifo quedaba
  +14/-6 del centro y cortado por arriba (reporte de la duena:
  «mal posicionado»); el (238, 15) centra el glifo en (244.5, 10.5) —
  el centro del bloque «M:SS» que reemplaza, verificado por render
  PIL contra el «4:37» real (delta +0.5/0 px) y ahora medido por
  check_v98b.py con tolerancia 3 px.
  NOTA de gameplay (heredada del reloj congelado, ya pasaba igual en
  v98 corriendo el reloj): si el duelo arranca con menos de 1:00 en
  reloj, hurttime queda en 1 s de i-frames (scr_player_hurt lee
  timeMinutes/timeSeconds); la muerte subita (>2:00 congelado) nunca
  dispara en el duelo. SIN paquetes nuevos (RING_OFF ya existia): no
  exige recompilar cliente y server juntos. Verificado: check_v98b.py
  55 OK / 0 FAIL (gate vivo sin lms_natural, congelado con else
  alrededor de TIME_SYNC/ED_TIMEOVER, guard del escape antes del
  SET_FLAG, handler sin instance_destroy, ∞ pixel-check: el frame 8
  tiene DOS huecos encerrados — y OJO: los PNG del contador son
  PLACAS opacas negras con el glifo BRILLANTE dentro, el umbral
  correcto es LUMINANCIA, el alfa muestra un bloque solido; gcc
  -fsyntax-only Game.c + 6 .c sanos, llaves balanceadas, archivos
  tocados = 8 de juego + 3 docs).
- 2026-11-27 (v98 — KRIS LV 20: EL DUELO FINAL — 8 pedidos: barra con
  nombre, barra para todos, parry = daño, espada -2s LMS/-4s LV20,
  anti-camp off en LMS, pool 0 = victoria escapada, show auto a LV20,
  anillo off en el 1v1): P1: el «?????» de la barra del exe eran las
  MAYUSCULAS — scr_text_spr/spr_letter1 es fuente MINUSCULA (base
  ord('a'), default glifo 44) y el rotulo v95 «EL ASESINO» se leia
  «?? ??????»; ahora el rotulo es string_lower(nick del exe: puppet
  master_id==exeId, o global.nickname en la pantalla del propio exe) +
  «N golpes». P2: la barra la dibujan TODOS (obj_playerui/Draw_64)
  desde que SU Kris espejado llega a LV 20 (krisLvNet del puppet; el
  propio Kris usa su krisLv; se retira si ese Kris cae). P3: helper
  NUEVO scr_kris_exe_pool_hit(_stun) en scr_kris_special (‑35 + senal
  cruda + chime; a 0: CLIENT_EXE_DEFEATED y devuelve el knockdown 10 s;
  SIN refill) compartido por la espada (obj_player_puppet/Step_0) y el
  PARRY (scr_parry_apply_stun, mismo gate krisLvNet>=20, solo EXE
  REAL). P4: scr_kris_sword_recharge() = 645 f −120 (LMS) −240 (LV20),
  suelo 120 (macros KRIS_SWORD_CUT_LMS/_LV20/_RECHARGE_MIN); la usa el
  input y el icono del HUD. P5: anti-camp (obj_player_warning) fuera
  con global.lmsActive (scr_move_basic gate + fade del aviso activo en
  Draw_75). P6: paquete NUEVO CLIENT_EXE_DEFEATED (cliente del exe →
  server): el server valida emisor==exe, marca PLAYER_ESCAPED a los
  vivos NO corrompidos (excluye DEAD/DEMONIZED/NEGATIZED=nega de
  Jinna/CAUGHT/ESCAPED) reenviando los DOS paquetes del escape («como
  si pasaran por el ring») y cierra ED_SURVWIN; refill retirado de los
  3 lados (helper/espada/espejo). P7: el server ESPEJA el LOVE
  (game.kris_lv: cuenta snd_none broadcast idx 0 del CH_KRIS que no
  sea el exe, cap KRIS_LV20_SIGNALS=19) y en el tick del LMS, si
  kris_lv>=19 y Kris vivo, fuerza SU show IGNORANDO el solo-1
  (lms_natural=false). P8: si Kris llega a LV20 DURANTE su show
  NATURAL (lms && lms_natural && lms_char==CH_KRIS): ring_off=true +
  paquete NUEVO SERVER_GAME_RING_OFF (clientes: destruir obj_bigring,
  obj_level state=0 sin «Escape!!!», npring invisible de NotPerfect) +
  game_bigring NO-OP + reenvio en game_state_join; el show AUTO del P7
  NO retira el anillo. 2 paquetes AL FINAL de AMBOS enums (191/192,
  tras SERVER_CLAIM_STATE). Verificado: check_v98.py 93 OK (incluye
  gcc -fsyntax-only del server con stub de enet: TODO el build limpio)
  + check_v98_pass2.py 40 OK (roundtrip BYTE A BYTE de los 11,
  indices numericos identicos, escenario end-to-end con constantes
  parseadas). REQUIERE recompilar cliente Y server JUNTOS.
- 2026-11-27 (v97 — KRIS: FIX desync del LOVE — el cliente subia a LV 20 y los demas veian LV 13):
  reporte de la duena: «kris sube rapido en el cliente pero en el server
  no lo reconoce, los demas lo ven a lv 13 mientras que en su cliente ya
  es lv 20». CAUSA (demostrada por simulacion, coincide EXACTO con el
  reporte): el repo tenia la perilla KRIS_LV_XP_LMS en 5 (la duena la
  subio del 3 que entrego v96) y con umbrales espaciados 3 en 3
  (scr_kris_love_lv: 2,5,8...56) un golpe a 5 CRUZA DOS umbrales: el
  krisLv LOCAL salta 2 niveles de un golpe pero la senal silenciosa
  (net_sound_emit(snd_none)) viajaba UNA por evento y el espejo
  krisLvNet solo hace +1 por senal → drift permanente sin resync.
  12 golpes de LMS a 5: local LV 20, espejo LV 13 (NUMEROS EXACTOS del
  reporte). CONSECUENCIAS del drift (todas la misma causa): los demas
  veian su barra de vida al tope del espejo (LV 13 = 340 contra 480
  real), su stun escalado quedaba corto y el EXE jamas veia el LV 20 →
  el duelo final (dano real al pool con la espada) NUNCA se activaba en
  las pantallas ajenas. FIX = MULTI-SIGNAL FLUSH en scr_kris_love_event
  (scr_kris_special.gml): _up = niveles cruzados ANTES de asignar,
  cura KRIS_LV_HP_BONUS * _up (+20 POR nivel: antes un golpe doble solo
  curaba +20) y repeat(_up) net_sound_emit(snd_none) — una senal POR
  NIVEL cruzado. El espejo queda EXACTO con CUALQUIER perilla (5, 3,
  1.5, 10, mezclas normal→LMS: todo verificado en ambos checks). La
  perilla SE RESPETA (sigue en 5 — LV 20 en 12 golpes de LMS): la
  advertencia «no pasar de 3 por golpe» del v96 queda OBSOLETA. CERO
  cambios de red: receptor (+1/senal) intacto, server reenvia el
  broadcast snd_none sin dedup (la validacion de stun y el tope de
  Chocola solo aplican a senales DIRIGIDAS nid != emisor). Bonus doc:
  net_sounds.gml corregia el comentario obsoleto del indice de
  snd_kris_lvup (124 → real 126: los taunts de Jina lo empujaron;
  inocuo porque AMBOS lados lo resuelven por VALOR con array_find_index;
  diff 100% comentarios). Anti-cheat: superficie SIN cambios (misma
  senal, mismo canal; un Kris hackeado ya podia spamear snd_none antes
  — la autoridad real sigue siendo la victima/exe con su propio
  espejo). Archivos: scr_kris_special.gml + net_sounds.gml (comentario)
  + docs + checks (check_v97.py 49 OK / check_v97_pass2.py 38 OK, 0
  FAIL en ambos). KNOWN LIMIT (pre-existente, sin cambio): un
  espectador que ENTRE a mitad de ronda arranca su espejo en LV 1 y no
  recibe las senales pasadas (no hay resync absoluto) — solo afecta al
  que entra tarde, no a los presentes desde el inicio.
- 2026-11-27 (v96 — KRIS: ritmo del LOVE retuneado — LMS +200% (3 impactos/golpe) y modo normal +50% (1.5)):
  pedido de la duena: «ok bn pero esta vez aumentaremos a 200% lo del
  aumento de nivel en lms y 50% en modo normal». UNA sola linea de logica
  cambia (scr_kris_love_event en scr_kris_special.gml): krisLvHits +=
  lmsActive ? KRIS_LV_XP_LMS : KRIS_LV_XP_NORMAL — macros NUEVAS junto a
  las LOVE v46: KRIS_LV_XP_LMS 3 (antes literal 2) y KRIS_LV_XP_NORMAL
  1.5 (antes literal 1). Umbrales v46 INTACTOS (LV 20 = 56 impactos
  siempre): LMS llega a LV 20 en 19 golpes (antes 28) y el modo normal en
  38 (antes 56). La acumulacion fraccional es EXACTA en float (1.5 y 3
  son binarios exactos: 1.5*N nunca arrastra redondeo) y con umbrales
  espaciados 3 en 3 y NINGUN modo sumando mas de 3 por golpe es imposible
  cruzar dos umbrales de un golpe: el espejo krisLvNet (+1 por senal
  snd_none, la del primer senal = 2) sigue exacto SIN cambios. — SUPERSEDIDO
  por v97: la duena subio la perilla a 5 y el invariante se rompio (bug
  20 vs 13); el MULTI-SIGNAL FLUSH lo vuelve innecesario (ver entrada v97
  de arriba). El resto
  del sistema v95 (flecha de salida, +20 max/cura por LV, barra del
  asesino, 35/golpe solo a LV 20, anticheat 480) queda INTACTO — solo
  cambia la VELOCIDAD de subir LV. Archivos: scr_kris_special.gml (macros
  + formula + comentarios) + docs + checks (check_v96.py / pass2).
- 2026-11-27 (v95 — KRIS: salida SIEMPRE visible + LOVE = crecimiento (+20 max/cura por LV) + DUELO FINAL del LV 20 + LMS al doble):
  pedido de la duena: «que el pueda ver donde se ubica la salida; que cada que
  suba de nivel su vida max aumente 20 y el se cura esa misma cantidad; al
  llegar al nv 20 el asesino le aparecera una barra de vida, el dano de kris
  seria de 35 por golpe a nv 20 (solo puede danarlo al nv 20); en LMS su
  nivel subira 100% mas rapido». TODO cuelga del sistema LOVE v46 (krisLv
  1-20, krisLvHits, krisLvNet espejo via senal silenciosa snd_none) — cero
  sistemas nuevos inventados (regla EXTEND, DON'T INVENT). (1) SALIDA:
  flecha verde spr_sindicator2 pegada al cuerpo en obj_kris/Draw_64.gml
  (patron EXACTO del sensor de salida de Amy Canon v83), apunta al
  obj_bigring MAS CERCANO, activa sin condiciones desde que aparece el
  anillo; apagada para demonizados (revivalTimes >= 2, juegan para el exe)
  y para muertos (vive dentro del if(hp > 0)). (2) CRECIMIENTO: macros
  KRIS_LV_BASE_HP 100 + KRIS_LV_HP_BONUS 20 en scr_kris_special.gml;
  scr_player_maxhp(char, inst = noone) — NUEVO caso CHARACTER_KRIS =
  100 + 20*(LV-1) (LV 20 = 480): LV del puppet (krisLvNet, si el llamador
  pasa inst) o del local (krisLv) — asi TODAS las llamadas existentes
  (clamp del CLIENT_PLAYER_DATA en obj_netclient/Step_2, TODOS los gates de
  cura, LMS heal, revival, spawn, minion de Jinna) quedan alineadas solas;
  las 4 llamadas puppet de obj_level/Draw_64 pasan inst. La cura por
  subida: en scr_kris_love_event, hp = min(hp + 20, max del LV nuevo).
  SERVER: hp_cap de CH_KRIS 100 -> 480 en las DOS copias (states/Game.c es
  la compilada — v14.3; la de la raiz es muerta pero se alinea igual) —
  sin esto el anticheat botaba a Kris con «garic forn» al primer heal.
  (3) DUELO FINAL: pool del asesino = global.exeHpPool (UN global, NO una
  variable del player del exe — vale igual para las 6 variantes de
  asesino sin tocar sus Create), reset por ronda en obj_level/Create (arranque
  en scr_globals.gml con la macro). Macros KRIS_EXE_DAMAGE 35 (pedido),
  KRIS_EXE_MAXHP 350 (10 golpes, tuneable), KRIS_EXE_DOWN_SEC 10 (derribo).
  AUTORIDAD = el cliente del EXE (patron victima-autoridad de todo el juego):
  en obj_player_puppet/Step_0.gml, en la rama de stun del superviviente que
  golpea al exe local, tras el escalado LOVE del stun — si el atacante es
  un Kris con krisLvNet >= 20 y la victima es el EXE REAL: pool -= 35,
  senal + knockdown al llegar a 0 (stunTime = max(stunTime, 10), se aplica
  abajo) + refill del pool. Debajo de LV 20: cero dano (solo el stun de
  siempre). ESPEJO: senal silenciosa con el chime snd_kris_lvup como
  indice NUEVO al FINAL de global.net_snds (indice REAL 124 — los comentarios
  del array vienen desfazados desde la v4.7, lo que manda es el ORDEN; el
  array de la v94 tenia 124 entradas 0..123, un cliente viejo ignora el
  124). La rama del CLIENT_SOUND_EMIT (net_state_game.gml, dentro del with
  de puppets, gate character == CHARACTER_EXE del puppet EMISOR) espeja el
  -35 en el global.exeHpPool LOCAL de cada cliente; el REFILL no viaja: lo
  DERIVAN los dos lados del mismo evento (TCP ordenado: misma secuencia
  desde 350, llegan a 0 juntos). scr_kris_exe_hp_signal es un PAQUETE
  CRUDO (mismo layout que net_sound_emit) a proposito: net_sound_emit
  silencia al exe INVISIBLE (gate de net_sounds.gml) y la espada SI pega
  al exe invisible — sin el crudo la barra desincronizaria para siempre;
  la senal NUNCA suena (la rama excluye el indice del scr_audio_play_3d:
  ni ruido para terceros ni regalar la posicion del exe invisible). En el
  cliente del exe suena el chime local al recibir dano real. BARRA: solo la
  ve KRIS (es su duelo), en obj_playerui/Draw_64.gml top-center 200 px
  «EL ASESINO N golpes» — y=51 ARRIBA de nada (VLM catch del preview:
  spr_status «Escape!!!» es 168x15 origen (84,0): ocupa y=32..47; primera
  version en y=38 lo pisaba — movida a y=51, verificado por pixel-mock +
  vision). (4) LMS: scr_kris_love_event contaba krisLvHits += lmsActive
  ? 2 : 1 (100% mas rapido) — SUPERSEDIDO por v96: ahora KRIS_LV_XP_LMS 3
  : KRIS_LV_XP_NORMAL 1.5 (ver entrada v96 de arriba). ANTICHEAT:
  mismo modelo de confianza que el stun escalado v46 (la victima decide con
  el krisLvNet espejado); un exe que spamee la senal solo ensucia SU PROPIA
  barra display (el pool real vive en su cliente y solo se baja por
  contactos reales) — un superviviente malicioso con la senal no hace nada
  (el gate del puppet del exe exige emisor exe). Verificacion 2 pasadas:
  check_v95.py TODO LIMPIO + check_v95_pass2.py TODO LIMPIO (roundtrip
  byte a byte HEAD+29 pares por POSICION del diff — ojo: los hunks de
  INSERCION pura van en @@ -l,0 @@ (despues de la linea l), un -1 arrastra
  el hunk una linea arriba y rompe la reconstruccion) + gcc -fsyntax-only
  de states/Game.c COMPLETO contra los headers reales (stub minimo de enet
  en /tmp — la lib no esta en el sandbox; la copia muerta de la raiz: 23
  errores PRE-EXISTENTES de HEAD, mis hunks no anaden ninguno) + simulacion
  de las 4 reglas (umbrales, LMS 28 eventos, cura clampada, pool
  350/175/0-knockdown autoridad==espejo) + mock pixel-exacto + vision.
  Detalle: seccion v95 del worklog + LEEME_V95_KRIS_DUELO_FINAL.txt +
  PREVIEW_V95_KRIS_DUENO.png.
- 2026-11-27 (v94 — KRIS + AMY CANON: iconos de habilidad ANIMADOS, "el mismo tratamiento" de Metal Amy v93):
  pedido de la duena: «ok has el mismo tratamiento con kriss y amy canon.» — REUSO puro
  de la maquina v93 (drawMiniIcon, patron «Chocola» de Vanilla), CERO gameplay nuevo
  (regla v81 «EXTEND, DON'T INVENT»): Kris y Amy Canon conservan su kit 100% intacto,
  solo cambia el DIBUJO del HUD. KRIS (sus 3 iconos eran placeholders prestados —
  jetpack de Eggman, ataque de Amy, escudo de Eggman — esperando sprites GUI que nunca
  llegaron): Z = spr_kris_jump (6f, 38%, zona (5,1,35,42)), X = spr_kris_attack1_air1
  (4f, 24%, (8,0,53,70) — air1 gano a air2 por legibilidad del tajo, verificada con
  contact-sheet + vision), C = spr_kris_block_success_ground (9f, 40%, (10,7,35,40)),
  blancos solo cuando toca (escudo exige suelo). AMY CANON: Z = spr_amy_attack2_canon
  (4f, 28%, (1,0,47,59)), X = spr_amy_attack1_canon (2f loop, 38%, (1,2,45,42)), C con
  TRES caras animadas segun lo que hara la tecla (patron de color v83, ahora tambien de
  arte): super fase 2 en tierra = spr_super_amy_hrow_hammer (10f, 30%), en aire = LSA
  con spr_amy_light_speed_canon (1f, 42%, + vaiven _fly), en tierra =
  spr_amy_attack3_canon_ (8f, 30%); V = spr_amy_parry_exitoso (10f, 38%) al lado de la
  C (v4.1). Los 4 sprites GUI estaticos canonicos dejan de referenciarse (quedan sin
  usar en el proyecto, cero .yy tocados). Unico archivo editado en v94:
  objects/obj_playerui/Draw_64.gml (los otros 3 del diff son los de v93, que viaja en
  el mismo zip). Logica de recarga/color/esbirro intacta (mismas condiciones y 2
  lecturas scr_esbirro_hud). Zonas medidas pixel a pixel (regla v4.3b, union sobre
  todos los frames). Verificacion 2 pasadas: check_v94.py 94 OK / 0 FAIL + 
  check_v94_pass2.py 50 OK / 0 FAIL (reconstruccion byte a byte HEAD+17 pares v93+2
  pares v94, zonas re-medidas alpha>16, escenario duena en clon limpio: 94/0) +
  check_v93.py re-ejecutado 72/0 + pixel-mock 4x (mock_v94.py) revisado por vision
  (KRIS: listo/recargando; AMY: suelo/aire-LSA/super2-lanzada/recargando). Detalle:
  seccion v94 del worklog + LEEME_V94_ICONOS_KRIS_AMYCANON.txt.
- 2026-11-27 (v93 — METAL AMY REWORK: caza confirmada + datos tacticos + bala 4 s + HUD con iconos ANIMADOS):
  pedido de la duena: rework de Metal Amy (habilidades + GUI) con el patron «Chocola»
  de Vanilla para los iconos — cada habilidad con SU PROPIA animacion de juego (aclarado
  por ella: sin pegar a Chocola en ningun lado). HABILIDADES: (1) CAZA CONFIRMADA — la
  embestida X que TOCA a un superviviente hiteable devuelve 1,5 s de recarga de cargas
  (METALAMY_DASH_HIT_REFUND, 1 vez por embestida via dashHitConfirm, tope min(+90,225),
  feedback snd_metal_hiit + shake, patron Adaptabilidad: dano sigue en el cliente de la
  victima); (2) DATOS TACTICOS — durante el revelado del escaner la recarga del dash va
  AL DOBLE (3,75 -> 1,88 s por carga); (3) BALA 5 -> 4 s (el cooldown de la bala en el
  server es 0: solo exige 1 bala viva, es todo cliente). GUI: drawMiniIcon (helper nuevo
  en obj_playerui/Draw_64 junto a drawKeyIcon, patron Chocola generalizado: frames con
  current_time/150, color de estado, alpha de recarga, desliz, tecla real, _fly vaiven
  ±3 px para sprites de 1 frame) y los 4 iconos del caso EXE_METALAMY pasan a las
  animaciones propias: Z = spr_metalamy_jump (5f, 40%), X = spr_metalamy_attack2 (4f,
  40%, logica de cargas v4.6 intacta), C = spr_metalamy_bullet (1f + vaiven, 70%), V =
  spr_metalamy_scan (8f, 30%, logica dorada de la cazadora v4.8 intacta). Recortes =
  cajas de contenido medidas sobre los PNG (regla v4.3b). Comentarios desactualizados de
  los macros corregidos a los valores reales (15,5/14,5/11,25/3,75 s; los respaldos de
  la SUITE 2026-11-10 prueban que el drift fue tuning posterior de la duena: NO se
  tocaron los valores). 4 archivos de codigo, cero .yy/.yyp, cero server, cero paquetes
  nuevos. Verificacion 2 pasadas: check_v93.py 72 OK / 0 FAIL + check_v93_pass2.py
  31 OK / 0 FAIL (reconstruccion byte a byte de los 4 con 17 pares documentados +
  escenario duena: clon limpio de HEAD + overlay re-ejecuta la pasada 1: 72 OK / 0
  FAIL) + pixel-mock 4x con sprites reales revisado por vision (3 estados, sin
  solapes/cortes). Detalle: seccion final de LEARNING.md + worklog v93.
- 2026-11-27 (v89 — FIX JINNA + LIANAS DE AIZ / HideAndSeek): reporte de la duena:
  al agarrarse de las lianas (tirolinas de Angel Island, obj_aiz_zipline) Jinna
  quedaba en la pose de agarre para siempre y no podia volver a usarlas. RAIZ:
  a Jinna le faltaba el bloque «if(isZipline) { if(isGrounded) isZipline = false;
  ... }» de su Step_2 que los 22 demas personajes tienen (la liana solo apaga el
  flag al soltar con SALTO; el fin natural del viaje lo deja ON, y el guard de
  re-agarre «if(global.player.isZipline) return;» la bloqueaba para siempre).
  Fix: bloque estandar de la familia (forma de Sonic, sitio de obj_metalamy) +
  retiro del else-if muerto del final. Bonus: durante el viaje ahora muestra la
  pose de liana (antes FALL) y el CARRY la ve colgada como todos. 1 archivo de
  codigo, sin .yy/.yyp, cero server, cero superficie anti-cheat. Verificacion:
  check_v89.py (391 checks: ejecucion del archivo real con mini-interprete,
  regresion del archivo viejo que reproduce el bug, cableado cruzado, alcance
  git) + fuzz 2000x30 frames (0 crashes) + paridad con el Step_2 real de
  Metalamy. Detalle: seccion v89 (final).
- 2026-11-25 (v82 - SALLY CANON CYBER FORMAS + SHADER CYBER V3): pedido de la duena: mejorar el
  shader cyber (amy_cyber), llevarselo a Sally Canon y darle 3 formas
  (normal / semi cyber / cyber completa) con la tecla V, solo si hay una
  Amy Canon en la partida. 15 archivos de cliente, cero server, sin
  .yyp/.yy, BUILD_VER sigue 1103. Semi = 35% resistencia, escudo 45%,
  hitbox de patada x1.45; Completa = 60%, 70%, x1.70 (todo macros
  SALLY_CYBER_* en scr_amy_cyber.gml). Detalle completo: seccion 9.z6.
  Entregable: download/v82_sally_cyber_forms.zip.
- 2026-11-23 (v79 — ANDROID CRASH AL ARRANCAR, TOOLCHAIN): la duena
  reporto "en el android cuando se instala se abre pero se vuelve a
  cerrar". Analizado el log Igor+logcat completo: BUILD SUCCESSFUL,
  instala OK, y SIGSEGV nativo en CObjectGM::LoadFromChunk 3/3
  intentos ANTES de ejecutar GML. Causa raiz verificada (script
  check_v79_android.py, 34 OK/0 BAD): el APK mezcla el asset
  compiler de runtime-2026.1.0.28 con el runner Android (libyoyo.so
  arm64+armv7 + 54 archivos) de runtime-2026.0.0.23. NO es culpa del
  proyecto (v78 re-verificado integro). Fix entregado en
  LEEME_V79.txt: borrar la carpeta del runtime viejo
  (C:\ProgramData\GameMakerStudio2-LTS2026\Cache\runtimes\
  runtime-2026.0.0.23), broom/clean cache, recompilar; plan B =
  Runtime Feeds alineado + borrar GMS2CACHE del proyecto. Cero
  cambios de codigo en el repo. Precedente YoYo: issue #15043.
- 2026-11-23 (v78 — OPERATOR-ONLY + ENFRIAMIENTO POR CAJA + FIX CURA RINGS + INMUNIDADES DE ESCUDO + BOTON V MOVIL): 5 pedidos de la
  dueña en una tanda. (1) Sonic/Kris solo-operador (doble seguro
  CharSelect.c + scr_char_locked, sección 3.4.5). (2) Enfriamiento 30 s
  por caja destruida en el server + FIX del bug raíz v62-v77:
  FIRST_DELAY/SPAWN_COFF se usaban en ticks sin *TICKSPERSEC (roll cada
  0.33 s = el "aparece otro de la nada"). (3) Rings de la caja cuentan
  para la cura de 10 (case 0 de SERVER_BOX_STATE). (4) Eléctrico explota
  -> 2.5 s inmunidad; escudo Sally (caja) roto -> 4 s (macros
  ITEMBOX_ELECTRIC_BREAK_INVULN/ITEMBOX_SHIELD_BREAK_INVULN con max()).
  (5) Botón V móvil 4º principal: frames 6/7 de spr_mobile_button con
  paleta exacta de la casa + config vMainTouch + handle bid 10 + fallback
  por código. Validadores check_v78.py (86 OK) + sim_v78.py (20 OK).
  Sección 3.4.5. ZIP: v78_operator_only_box_cooldown.zip. RECOMPILAR
  SERVER OBLIGATORIO (3 archivos C cambiaron).
- 2026-11-23 (v77 — NOT PERFECT ZONE FOLLOW): pedido de la duena para
  Not Perfect ("la zona cambia, las cajas se quedan en un solo lugar").
  Diagnosticado: tabla v68 mitad-inferior-only + zonas rotantes 4
  cuadrantes. Entrega: (1) ItemBoxSpawnTables.c 29->56 zonas (27 nuevas
  TL/TR, metodo v68 reversado y verificado 29/29); (2) ItemBoxMap.c
  zona-aware (spawn dentro de la zona actual + relocate por cambio de
  zona cada tick + repoblacion inmediata + FIND_MAX 24). Cero cambios
  de cliente/protocolo. Validadores check_v77.py + sim_v77.py.
  Seccion nueva 3.4.4. ZIP: v77_notperfect_zone_follow.zip.
- 2026-10-30 (vanilla-v2-fix1/rev2): el usuario compilo la v2 y GM
  fallo: (1) net_sounds.gml 'snd_parry' sin coma (los 6 sonidos de
  Chocola se insertaron tras el ULTIMO elemento del array), error
  "got 'snd_mermer' expected ',' or ']'"; (2) obj_vanilla/Draw_76
  dos 'break:' con dos puntos (RUN/JUMP y VANILLA_FLOAT_RUN), error
  "unexpected symbol ':'". Corregidos en repo + en las cadenas del
  aplicador. NUEVA HERRAMIENTA scripts/gml_syntax_audit.py
  (lecciones seccion 8.10): 21 GML de v2 y 875 del repo = 0 errores/
  0 falsos positivos -> los 3 typos eran los unicos. Validador
  195/195 (seccion 13 nueva de sintaxis). HALLAZGO 2: el .yyp y
  .resource_order del usuario (a10d81d2) NO tenian las 4 entradas
  nuevas (no se sobrescribieron al extraer el zip) -> restauradas
  con rebase encima de su arbol. Entregable:
  download/vanilla_v2_rev2.zip (misma logica y server que v2). EL
  PUSH A GITHUB LO HACE EL USUARIO (sandbox sin credenciales).
- 2026-10-30 (vanilla-v2): KIT COMPLETO de Vanilla top-3 (seccion
  7.4): Chocola la guardiana (paciencia 5 s + stun 5 s al exe con
  reloj congelado, bloqueo 50%, ataque 33%, V hacia Cream con cura
  15% y custodia), float run 11->14 con estela local+remota,
  anillos x4 (Cream x2 con Vanilla), moribunda (NUNCA muere ni se
  demoniza, guards CH_VANILLA server), des-demonizacion por 15
  anillos (PAQUETE NUEVO 144/145 con validacion server — sin el
  DEL_FLAG el esbirro se desconectaba en su siguiente caida),
  Fortaleza 15%/30% min 3, madre-hija flecha amarilla > 400 px,
  detectores exe/ring de Vanilla. 6 senales de sonido nuevas en
  net_snds (108-113). Validador 174/174, server compilado+smoke.
  Requiere recompilar server. Entregable: download/vanilla_v2.zip.
  REGLA NUEVA del usuario: SIEMPRE git pull antes de empezar.
- 2026-10-30: carry-v1 (seccion 7.3): Tails/Cream llevan aliados (agarrarse
  al tocar en el aire, soltar con Z, portador suelta con V, estado ZIPLINE
  reutilizado, senal snd_snap por red) + fix v4 del clamp para la velocidad
  real (14) de la acometida/tarot de Amy Canon. Tabla de mods actualizada.
- 2026-10-24: v1 creada con barrido completo del proyecto: workspace, juego,
  cliente (302 objetos clasificados), personajes, mapa de flechas con
  colores verificados por pixels (roja=exe->survivor, azul=survivor->exe,
  verde=salida, amarilla=lampara), server, historial de mods, convenciones.
- 2026-10-26: sync con el repo GitHub real del usuario (analisis-oss-1 +
  docs-sync-v1): workspace re-mapeado (la raiz del repo = proyecto GM),
  documentado ENDINGS MUSIC v2 completo (NUEVA seccion 7.1: estaba
  instalado pero sin documentar), anotada la extension MultiClient (3.6),
  server VALIDADO (compila limpio + smoke test v1101 OK), pendiente del
  submodulo enet anotado (secciones 6 y 9), estado Amy Canon verificado
  intacto (macros, flechas, martillo, token, allow_duplicate_ip).
- 2026-10-26 (relay-v1): NUEVA seccion 6.1 RELAY/PUERTOS: analisis del
  sistema relay de penguinehis (betterserver v1.6 + relaysc.dr2.site),
  veredicto (v1101 ni soporta ni bloquea relay; no existe en el codigo),
  esquema de puertos verificado (base_port+id), parche PortFIX analizado
  (DLL proxy x64 compatible con nuestro juego), matiz CHANGELOBBY y las
  3 opciones para tener relay. Repo td2dr-updated clonado en workspace.
- 2026-10-26 (portfix-gml-v1): APLICADO el soporte IP:PUERTO del cliente
  en la fuente del juego (net_join parsea ":", ip limpia + base_port en
  obj_netclient/Create_0.gml; validador 8/8 OK; ver seccion 6.1).
  Dimensionada la RE del relay v1.6 (~20 funciones con cifrado propio,
  no stripped) => via recomendada = relay propio o proxy, no RE.
- 2026-10-26 (relay-re-v1): RE estatica COMPLETA del protocolo relay del
  v1.6 (cero conexiones, cuenta del usuario intacta). Especificacion
  guardada en td2dr/relay_server/RELAY_SPEC.md: 3 fases (directorio
  relaysc.dr2.site:9000/9001 con challenge-response HMAC-SHA256; handshake
  relay con ticket; tunel cifrado con 4 llaves h2r/r2h-enc/mac derivadas
  por HMAC con labels de 7B, keystream HMAC-SHA256(seq_be||bloque_le),
  frames sellados BE 01 <tipo> <lobby> <session_id> || seq_be || payload
  || MAC16, tipos 09/07/06/08, sesiones=sockets UDP locales que mandan a
  127.0.0.1:(port+lobby) = IPs sinteticas). Mapeo ~90%; pendiente
  handlers 0x06/TX/session_open y escribir Relay.c (ver spec seccion 11).
  El usuario confirmo: usara su cuenta relay real (port 9001) y pidio NO
  probarla en vivo — porteo con enabled=false y credenciales vacias.
- 2026-10-26 (relay-port-v1): RELAY PORTADO E INTEGRADO (NUEVA seccion
  6.2). RE completada al 100% (correcciones v2: AUTH = magic||proof||
  username, relay_ip en reply[112..116], 0x06=abrir/0x07=reset, sid u32
  LE, ventana anti-replay 64b, ping 15s/muerte 45s). Relay.c+Relay.h
  nuevos (SHA-256/HMAC propios 9/9 vectores OK), Config relay anidada,
  CHANGELOBBY x2 con relay_public_port, .bat con estado relay + opcion
  7 + anti-exe-bloqueado, configurar_relay.ps1. Config.json del repo ya
  trae la cuenta del usuario (password vacia a proposito). Validado
  compilando + 3 smoke tests SIN usar la cuenta.
- 2026-10-26 (tarde, sesion 2): v1.3 empaquetada y subida (r2h-enc +
  MTU + IP real). Diagnostico anticheat RESUELTO EN VIVO con el
  usuario: loop RASSERT CHARSELECT.C:255 = todos los jugadores
  modificados (checksum 0 -> mod_tool) -> nadie elegible como exe;
  con anticheat:false arranca normal. Diagnostico conexiones
  fantasma: scanners (Sudafrica), inofensivos. LEEME_RELAY.txt
  v1.3 con seccion fantasma. Links tmpfiles (60 min) para v1.3.

- 2026-10-30 (flybuff-v1.1): MEJORA DE VUELO (usuario: "el vuelo dura
  demasiado poco"): Tails 2.67 -> 5.5 seg y Cream 2 -> 5.5 seg.
  Macros nuevas TAILS_FLY_TIME / CREAM_FLY_TIME (60*5.5 = 330) en los
  Create_0 de cada personaje; scr_tails_special usa TAILS_FLY_TIME
  para el flyTimer inicial y scr_cream_special usa CREAM_FLY_TIME
  para el limite del flyTimeout. Recargas intactas (Tails: -420 en
  suelo = 7 seg; Cream: CREAM_FLY_RECHARGE = 15 seg reales), GUI
  intacto (barras mapean recarga, no duracion), carry intacto (drain
  1.5x de Tails => ~3.7 seg cargando pasajero). Textos obsoletos
  actualizados en scr_carry.gml y LEEME_CARRY_V1.txt. Entregable:
  download/fly_buff_v1.zip. Detalle tecnico completo: worklog
  flybuff-v1.1.


- 2026-10-30 (flybuff-v1.2): CORRECCION por diseno del usuario: los
  5.5 seg aplican SOLO llevando pasajero; solos = tiempos vanilla
  (Tails 160 = 2.67 s; Cream 120 = 2 s). Modelo: reloj compartido con
  tope conmutado (Tails: flyElapsed nuevo + flyTimer = max(0, tope -
  flyElapsed), guard flyTimer > 0 para respetar resets externos;
  tope *_FLY_SOLO/_CARRY segun find_hanger; Cream: flyTimeout >
  tope). Soltar pasajero = tope vuelve al solo (corta si ya paso la
  marca). ELIMINADO drain 1.5x del carry + var carryDrainTick.
  Macros renombradas *_FLY_SOLO/_CARRY en los Create_0. Sims:
  solo 160/120, grab@40 -> 330, drop@100 -> 160/120, drop@200 -> 200.
  Requiere carry v1. Entregable: download/fly_buff_v1_rev2.zip
  (superset con carry v1 dentro).


- 2026-10-30 (vanilla-v1): Vanilla the Rabbit superviviente #10 (solo
  token amy). obj_vanilla = clon byte-exacto de obj_cream SIN
  redeclarar macros (CREAM_*/ECREAM_* viven en obj_cream: patron
  sally_canon con las de Sally); specialFunc = scr_cream_special
  directo; estados por red = CREAM_* (layout anims 14-16). UI: retrato
  spr_menu_cream (slot 9 de chars[]), barra de vida/escapados/iconos
  mapeados Vanilla->Cream en obj_level (x3), net_state_charselect (x2),
  menu_waiting (crudo 9->4), results (crudo 9->4), placa 9->4.
  CHARACTER_VANILLA = TAILS+9 = 10 (1-based cliente); server
  CH_VANILLA = 9 (0-based tras id--). Gate: MISMO token de Amy Canon
  (amyCanonToken cliente / amy_authed server); operador NO la abre.
  Server: SOLO states/*.c + include/ son compilados (los .c raiz de
  disasterserver son legacy SIN el codigo de sally/amy canon: NO
  parchearlos). CLIENT_CREAM_SPAWN_RINGS acepta CH_VANILLA (si no,
  anticheat la kickea). Vanilla SI se demoniza (cooldown
  CREAM_RING_SPAWN reset como Cream). FIX regresion sally canon:
  placas EXE en obj_lobby iban 8-11 en vez de 7-10 (offset +9 sin
  ajustar el -1); ahora sprInd - (CHARACTER_VANILLA - 7) = 7-10 ok.
  avCharacters = 11 entradas (2 sitios). Server compilado+linkeado con
  gcc (enet estatico) y smoke-testeado. 108/108 checks. Requiere
  recompilar el server (compilar_server.bat). Entregable:
  download/vanilla_v1.zip.

## 2026-10-30 vanilla-v1-fix1 (GM LTS 2026)
- GM LTS 2026 (runtime 2026.0.0.23) NO compila ternarios encadenados
  `a ? b : c ? d : e` -> "unexpected symbol ?" / "got '?' expected ')'".
  Ternarios simples y separados-por-argumento: OK (originales compilan).
  REGLA: segundo remapeo = ternario simple + if plano.
  Cascada tipica: error atribuido a la DEFINICION de macro en
  scr_survivors ("got '+' expected '}'") cuando la macro se expande
  dentro de un ternario roto en OTRO archivo.
- obj_level/Draw_64.gml usa ESPACIOS; net_state_charselect,
  obj_lobby_icon, obj_menu_waiting usan TABs (verificar repr antes
  de parchear).
- Entregable: download/vanilla_v1_rev2.zip (115/115 checks).

## 2026-10-30 vanilla-v2-fix1 (erratas de sintaxis que rompen compilacion)
- El validador de vanilla-v2 daba 174/174 pero GM no compilaba: los
  checks miraban LOGICA, no sintaxis. Dos erratas en las cadenas del
  APLICADOR (apply_vanilla_v2.py) y por tanto clonadas al repo:
  1. net_sounds.gml: NS_NEW empalmaba los 6 sonidos de Chocola tras
     'snd_parry   // 107', que era el ULTIMO elemento de
     global.net_snds SIN coma -> "got 'snd_mermer' expected ',' or
     ']'". Fix: 'snd_parry,'. LECCION: al insertar al final de una
     lista, anadir la coma al que era ultimo.
  2. obj_vanilla/Draw_76.gml: VD76_RUN_NEW tenia 2 'break:' con dos
     puntos (casos RUN/JUMP y VANILLA_FLOAT_RUN) -> "unexpected
     symbol ':' in expression". GM reporta la linea ANTERIOR a la del
     typo (senalaba la 32 cuando el ':' estaba en la 33).
- Creado scripts/gml_syntax_audit.py + seccion 13 del validador (ver
  seccion 8.10 y 10). Flujo nuevo OBLIGATORIO tras aplicar cualquier
  parche: validador de la task + gml_syntax_audit.py (o --all).
- 2a LECCION (yyp fantasma): el push del usuario (a10d81d2) demostro
  que al extraer el zip en su PC NO se sobrescribieron el .yyp ni el
  .resource_order -> los 4 recursos nuevos (obj_chocola,
  obj_vanilla_indicators, obj_family_indicator, scr_chocola) NO
  existian para GM. REGLA: todo zip que cree recursos DEBE incluir
  .yyp + .resource_order y el LEEME debe decir EXPLICITAMENTE que se
  verifique su sobrescritura (y como comprobarlo: obj_chocola debe
  aparecer en el arbol de recursos). Sin eso, arreglar los typos
  solo cambia el error por "scr_chocola no existe".
- 3a LECCION (flujo git real): este sandbox NO tiene credenciales de
  GitHub (push falla). El flujo real es: yo commit local + zip ->
  usuario extrae + compila + pushea. Ante un push nuevo del usuario
  con contenido de un zip mio: rebase de mis commits (git rebase
  --onto origin/main <mi-commit-viejo> main) y diff contra mi
  version para detectar archivos que el NO sobrescribio.
- 2026-10-30 (vanilla-v2.1): pedido del usuario tras probar la rev2.
  (1) La mini-embestida del 33% (y la de la custodia) solo la veia
  el cliente que la rollaba -> nueva senal snd_chocola_dive (114,
  asset nuevo sintetizado: picado 1500->420 Hz, 0.30 s) lanzada en
  broadcast desde scr_vanilla_v2_step y obj_chocola CHOCOLA_GUARD;
  rama CHOCOLA_NET_HUNT_SMALL (macro 5) que pone la Chocola local a
  cazar al exe SIN reposicionar + authority=false. El exe ahora la
  ve venir en su pantalla. (2) Balance: BLOCK_CHANCE 50->65 y CD
  compartido 4.5->2.5 s (macros en scr_chocola.gml). Cero server.
  Validador 82/82. Entregable download/vanilla_v2_1.zip.
- HALLAZGO pendiente de avisar al usuario (su rama, no la nuestra):
  EVASI1/2/3 y SALLY1-5 NO estan registrados en el .yyp pero
  scr_sally_canon_fase2.gml usa EVASI2 (local y por red): fallaria
  en runtime con "unknown variable EVASI2". Si Sally Canon fase2 se
  juega sin errores, su .yyp local tiene sonidos que el repo no
  recibio al pushear.
- 2026-10-31 (sync tras pull + vanilla-v2.1.4): el push del usuario
  ("Mejora" 57b9ae94) traia el CODIGO v2.1.2+v2.1.3 aplicado (todos
  los .gml identicos a mis commits) pero los docs (LEEME/CACHE/
  worklog) quedaron en estado v2.1 — al extraer los zips no
  sobrescribio los 3 docs (mismo patron del .yyp fantasma, leccion
  2a). Resincronizado con reset a origin/main y re-anadidas las
  filas/entradas de v2.1.1-2.1.3 (compactas, seccion 7.4.1).
  v2.1.4 (fix de sonido del stun de Chocola): scr_chocola_stun_signal
  tenia el grito (scr_exe_stunsound) DESPUES del return del dedup =>
  exe ya stuneado = golpe mudo; y cuando sonaba era solo el grito, no
  el golpe canonico. Fix: audio_play_sound(snd_exe_stun) +
  net_sound_emit(snd_exe_stun) + scr_exe_stunsound() ANTES del dedup
  (patron exacto de scr_parry_apply_stun / obj_tails_projectile /
  obj_player_puppet). Solo scr_chocola.gml, cero server, cero assets.
  Validador vanilla_v2_1_4_validate.py 28 checks + regresion completa
  (52+90+34). Entregable download/vanilla_v2_1_4.zip.
- 2026-10-31 (vanilla-v2.2 — RESCATE TTB): el mod "TD2D Through the
  blood" (maxbaxwer, GameJolt, CERRADO) fue rescatado de sus builds
  (data.win 134 MB, YYC): 1343 sprites + 297 sonidos extraidos con
  UndertaleModCli (scripts/ttb_export*.csx). PORTADOS 4 personajes
  con assets completos (148 sprites + 20 sonidos via
  ttb_import_assets.py, .yy generados + .yyp 1926 recursos):
  METAL SONIC (dash 10 s stun 3 s CD 40 + electro 1 s stun 3 s CD 30,
  scr_metal_special), AMELIA (vuelo estilo Cream con carry + BANANA =
  resorte-trampa colocable [entidad server aban, 12 s, el rebote lo
  aplica el sistema de resortes del cliente que la pisa] + BOMBA
  [abomb, mecha 5 s o pisada del killer, boom state 2, stun 2 s radio
  90 en el cliente del exe], scr_amelia_special), BLAZE (salto de
  fuego + BOLA DE FUEGO [bfire, patron laser de Tails, stun 2 s en el
  cliente del killer, parry-able, CD 9 s = placa TTB] + forma
  ARDIENTE 1.5 s [+30% vel, stun 3 s contacto, estela POWERBOOST en
  puppets], scr_blaze_special) y el killer METAL AMY (EXE_METALAMY:
  golpe estandar + BALA DEL CANON [mabul, patron laser exe de Tails,
  dano 20 en el cliente de la victima, parry-able, CD 7 s],
  scr_metalamy_special). Estados propios BALANCING+1..7 en sus
  Step_2; eanims completos (emetal_/eamelia_/eblaze_); puppet
  PLAYER_POWERBOOST para dash/burning (obj_netclient Step_2).
  Integracion: enums CH_METAL/CH_AMELIA/CH_BLAZE + EXE_METALAMY
  (mismo orden cliente/server), avCharacters x3 +11..13, lobby
  (chars[] 18, tiras spr_lobby_icon 13 f [met 10/amel 11/blaze 12,
  pixel-matching contra TTB] y spr_char_info 16 f [placas 12-15, OCR
  para identificarlas], exeicon6 = 5.o killer), playerui iconos CD,
  resortes cancelan dash/electro/vuelo, scr_player_slow, scr_carry
  (Amelia portadora), scr_move_basic gates. SERVER: Packet.h +11
  paquetes (paridad byte a byte verificada), Server.h CH_*/EX_* +
  PLAYER_COOLCOUNT 10 (cooldowns por jugador banana/bomb/bfire/mabul),
  4 entidades (AmeliaBanana/AmeliaBomb/BlazeFireball/MetalAmyBullet,
  patron TailsProjectile), Game.c 7 cases + resets al demonizar,
  CharSelect.c limites CH_BLAZE/EX_METALAMY + memsets + nombres.
  Blaze fireball CD = 9 s (dato de la placa original del mod, OCR).
  Validador vanilla_v2_2_validate.py 316 checks (paridad enums,
  anims 17 slots, referencias, macros unicas, sintaxis, registro,
  lobby, player_get, server) + gcc -fsyntax-only limpio en los 6 .c.
  Entregable download/vanilla_v2_2_ttb_characters.zip (~230 entradas,
  server incluido: RECOMPILAR antes de hospedar).
- 2026-10-31 (vanilla-v2.2.1 + v2.2.2 — v2.2 abria pero no compilaba):
  v2.2.1 (linkfix, ya entregado): parents Net.yy x4 ->
  Networking/Specific (proyecto no abria). v2.2.2: (a) crash
  IndexOutOfRange en GetEventName_Simple: eventList de los 4 objetos
  player con "eventNum":0,"eventType":64/76 (campos invertidos;
  reales: eventType 8, num 64/76 = Draw_64/Draw_76, ref obj_aiz_
  zipline); (b) ~200 "File missing for GMSprite": el importador
  declaro la capa GMImageLayer con un GUID y guardo el PNG con otro
  -> creados 1.161 layers/<frame>/<GUID-del-yy>.png (copia del PNG
  existente en el dir; 8.190 ya existian). Abarca los 148 TTB + las
  2 tiras ampliadas (char_info/lobby_icon). Fix integrado:
  scripts/fix_v22_compile.py; validacion 0 missing + eventList exacto.
  Zip v2.2 original recuperado de litterbox (SHA verificado) tras el
  reciclado del sandbox. Entregable download/vanilla_v2_2_2_compilefix.zip.
- 2026-10-31 (charsafe-v2.2.3 — SEGURO DE SLOTS de personaje): el
  usuario reporto crash "Variable Index [13] out of range [11]" en
  obj_lobby Draw_0:121 y pidio un sistema que evite esta familia de
  errores al agregar pjs. Causa: literal avCharacters duplicado en 7
  sitios, v2.2 solo actualizo 3. CREADO scripts/scr_characters
  (seccion 4 nueva arriba: macros de tope derivados de los
  CHARACTER_*/EXE_*, reset/get/set blindados, sanity [charsanity] al
  crear obj_lobby, scr_char_name). Sustituidas las 7 copias + 5
  accesos directos blindados + clamp de sprInd en obj_lobby/Draw_0.
  Validador workspace scripts/validate_slots.py TODO OK (sin
  literales/accesos directos fuera del script, registro .yyp con
  formato exacto, delimitadores balanceados en los 10 .gml tocados).
  NO toca el server (el de v2.2 sigue valiendo). Entregable:
  download/charsafe_v2_2_3.zip (extraer sobre la raiz con GM cerrado).
- 2026-11-01 (amelia-v2.3+v2.4 reconstruidos sobre 1af7dce3 "ok"):
  el sandbox del agente se reciclo (commits locales perdidos) y se
  rehizo TODO sobre el commit del usuario, que ya traia SU fix
  v2.2.4 del acc (0.35 -> 0.046875, "salía disparada al instante")
  — respetado tal cual. KIT FINAL: trampolin (X, sin cambios) +
  TRAMPA (C): vida 60 s server (retiro state 1), pisada detectada
  por el cliente de la victima (lado EXE) => stun 3 s + slow -40%
  3.5 s tras el stun (scr_player_slow por el total 6.5 s),
  CLIENT_AMELIA_TRAP_TRIGGER con nid y busqueda tag "atrap"+id
  exacto (mata los 2 bugs latentes de la bomba v2.2: boom por
  pisada jamas emitido y game_find("abomb") cruzando Amelias), max
  1 viva POR Amelia. VUELO fuera (macros, estado defensivo, carry,
  resortes, icono); velocidad NUNCA entra (pedido v2.4 tras el bug;
  ademas habria pisado isBoosting de las botas con la tecla de
  salto = carrera forzada). Renombres bomb->trap completos cliente+
  server (mismo orden numerico, actualizar juntos). UI 2 iconos con
  sprites ya registrados. Extra: case SONIC en scr_player_slow.
  Validado (.yyp 1927 sin duplicados, delimitadores OK, 0 stale) y
  server compilado+probado con gcc (v1101 en 8606, Lobby OK; enet
  clonado a mano, build agent scripts/build_server.sh replica el
  CMakeLists). OJO: disasterserver/Game.c raiz es huerfano (usa
  game.cooldowns inexistente, fuera del build real = states/Game.c).
  Entregable: download/amelia_v2_4.zip.
- 2026-11-01 (hudbar-v2.5): barra de vida bugeada de Amelia = ASSETS,
  no codigo. 1af7dce3 anyadio los frames 56-90 de spr_playerhealth (y los
  de redring/hit/demon/escaped/tab_entry) dejando los PNG en
  layers/<frameGuid>/ (capas GMS2.3) en vez de la raiz (composite que
  consume la texture page) => GM renderiza basura para esos frames. 88
  frames en 6 sprites reparados (composite a raiz + layer renombrado al
  GUID default; scripts del agente fix_healthbar_composites.py +
  audit_sprite_frames.py reutilizables). Slots 8/9 = placeholder
  transparente a proposito (remapeados en el draw, jamas se renderizan).
  Extra: remapeo SALLY_CANON/VANILLA anyadido a drawPing (marcador TAB),
  que Draw_64 ya tenia (icono hit/demon invisible para ellos). Server: 0
  cambios. Entregable: download/hudbar_v2_5.zip.
- 2026-11-01 (placas TTB + amelia-v2.6): decodificacion pixel-exacto
  de las placas de spr_char_info (12-15): Amelia = MOBILITY HIGH/HIGH +
  SPINDASH + SUPPORT: TRAP (2 SEC) + SPRING + NEW PASSIVE ABILITY:
  SPINNING; Metal = SPARK FIELD (2s) + OVERDRIVE (2s); Blaze = FIRE BALL
  (3s) + FIRE DASH (3s); todos con la pasiva SPINNING (que ya tenian:
  canSpin=true v2.2). Hallazgos: el "FIRE BALL 9 SEC" del OCR de v2.2
  era un 3 mal leido (juego usa 9s, ajustable a pedido); la P de
  "PASSIVE" en las placas TTB quedo en gris tenue (artefacto del
  modder, por eso los OCR leian "ASSIVE"). IMPLEMENTADO el SPINDASH de
  Amelia (la firma de su fila 1, faltante desde v2.2): porte del de
  Sonic sin drop dash, abajo+Z parada = revolucadas (tono creciente +
  polvo por red), soltar abajo = bola a 8+carga (tope 18 con clamp
  propio en scr_collision_basic), estado AMELIA_SPINDASH=BALANCING+2
  con slot 15 = spr_[e]amelia_spindash (reemplaza el srings sin uso),
  sin salto/trampolin/trampa mientras carga, cancelaciones completas,
  reset de ronda. Server: 0 cambios. Scripts del agente:
  letters_placas.py / apply_amelia_spindash_v26.py /
  validate_amelia_spindash_v26.py. Entregable:
  download/amelia_spindash_v2_6.zip.

- 2026-11-01 (trampa-v2.8 RE-APLICADA + blaze-v2.9 "el fuego que
  rebota"): el sandbox se reciclo y el repo se reclono desde 7712ef6f
  ("ewe"); el fix v2.8 (commit local 10ae6f5e nunca pusheado) se
  volvio a aplicar a mano: identico al zip trampa_multiple_v2_8.zip.
  v2.9 Blaze: (1) BOLA DE FUEGO = proyectil rebotante: gravedad +
  vy en el server (BFIRE_*), rebotes reportados por los clientes con
  CLIENT_BLAZE_FIREBALL_BOUNCE (nid+flip+pos; bfire_bounce voltea
  elasticamente con lockout 0.12 s; throttle local 15 frames; chispa
  local), nid por bola (varias simultaneas, HIT por nid, sin limite
  global, cooldown 8->4 s), tick con dir+vy y cometa rotando con
  point_direction; paquete añadido AL FINAL del enum en ambos lados
  (cliente y server JUNTOS o nada). (2) GIRO DE FUEGO (C, spr_blaze_go
  = tornado confirmado por VLM): mientras arde Blaze rebota en suelo
  (BLAZE_BURN_BOUNCE 7.5) / paredes (elastico min 3, ±4, solo suelo
  plano) / techo (0.6x tras yspd==0); TODO lo demas intacto (stun 3 s,
  +30%, 1.5 s, recargas 9/4 y 30/12). Validador
  validate_blaze_rebote_v29.py (102 checks) + sim de trayectoria.
  Entregable: download/blaze_rebote_v2_9.zip (recompilar server Y
  cliente). Pendientes mismo patron: banana (20 vs 10 s) y bala de
  Metal Amy (limite 1 + sin nid).

- 2026-11-01 (tierlist-v1 + sync v2.10/v2.11): pull con merge (4
  commits del usuario: metal-sprites v2.10 = electro/overdrive
  DESCRUZADOS; vanilla-rescate v2.11 = Chocola detecta esbirros con
  stun 3,5 s + rescate con la barra del revive + CLIENT_VANILLA_
  DEDMONIZE_PROGRESS + float run arreglado). Conflicto de enum
  resuelto al lado remoto (superset); 157 paquetes alineados.
  NUEVA HERRAMIENTA: tier list HTML del plantel completo (descarga
  TierList_TD2DR.html) — extract_sprites_tierlist.py saca el frame 0
  del compuesto RAIZ de cada sprite (los .png con GUID de frame en
  sprites/<spr>/), build_tierlist.py inyecta los base64 sobre
  tierlist_template.html (marcas %%SPRITE_x%%), shot_tierlist.py
  captura las 5 pestañas con Playwright. PENDIENTE: decision del
  usuario sobre la pasiva de Amelia (4 propuestas en la pagina;
  recomendada "Deducción del detective", solo cliente).

- 2026-11-01 (tierlist-v2 + verificación de Amelia): la lore de
  personajes se puede verificar VÍA WAYBACK aunque Fandom esté tras
  Cloudflare: curl y WebFetch directo fallan (WebFetch además tira la
  query string de api.php) y agent-browser no pasa el challenge
  interactivo; en cambio web.archive.org/cdx/search/cdx?url=... lista
  las capturas y la captura archivada carga completa. Wiki clave:
  exenightmare.fandom.com (universo Nightmare de Jayz): Amelia = Amy
  alternativa CIEGA que ve AURAS DE CALOR (suero de Nate; el impostor
  la delató con un aura MÁS FUERTE) — de ahí la pasiva recomendada
  «Auravisión» (radio ~350 px, EXE real más brillante, marcadores
  locales estilo Amy Canon). LECCIÓN de la v1: el array SPR de la
  página y sprites.json deben cubrir TODAS las keys de SURV/EXES
  (faltaba sonic: img() devolvía src="undefined" y el chip quedaba sin
  imagen SIN error de consola — detectar con
  Array.from(document.images).filter(i=>!i.complete||i.naturalWidth===0)).
  Hallazgos de código al verificar a Amelia: banana del servidor
  20 s vs 10 s demonizada (familia v2.8), mabul con tope global 1 viva
  + HIT sin nid, comentario viejo «máximo 1 trampa» en
  scr_amelia_special (v2.8 lo quitó) y carpetas huérfanas
  obj_amelia_bomb/net_amelia_bomb presentes en disco pero fuera del
  .yyp.

- 2026-11-02 (amelia-page): la página de fan de Amelia existe ahora
  como HTML AUTOCONTENIDO en docs/Amelia_La_Luna_Encarnada.html
  (4,2 MiB con el OST «Lobby Music» incrustado en base64: doble clic
  y suena en bucle; play/mute/volumen en el dock). Es el port del
  Next.js del sandbox (zip amelia-la-luna-encarnada.zip): mismo
  diseño y textos, interacciones en JS plano (pestañas Sol/Luna,
  goteo de rings, velo gracia 3 s/CD 15 s, simulador del EXE con
  eclipse y cuenta atrás). LEEME propio en docs/. Build: scripts/
  amelia_page/build.py del workspace (plantillas head/body/app +
  inyección del mp3 y de la geometría SVG de decor.tsx). LECCIONES:
  (1) los elementos DENTRO de un <symbol> usado con <use> no reciben
  CSS de clases externas — las animaciones internas (p. ej.
  flame-flicker del ojo de Auravisión) deben ir con style= inline;
  (2) revisar el z-index de badges sobre overlays opacos: el de
  «TRAMPA DE AMY · STUN» quedó invisible tras el velo del eclipse
  (z-30 < z-40) hasta subirlo a z-45 — mismo bug tenía el React
  original; (3) para verificar «texto cortado» reportado por VLM,
  confirmar con captura DEL ELEMENTO + comparación DOM: suele ser el
  pliegue del viewport, no un recorte real.

- 2026-11-02 (amelia-auravision v2.12): la pasiva de Amelia YA ESTÁ
  EN EL CÓDIGO (antes era solo propuesta de la tierlist):
  «Auravisión», la de su biografía — ciega, ve firmas de calor (el
  suero de Nate). obj_amelia_auras (nuevo, patrón obj_amycanon_
  indicators: lo crea el Create de obj_amelia, SOLO en su cliente)
  escanea en el Step el bando EXE en 350 px (EXE real por
  character == CHARACTER_EXE; esbirros por revivalTimes >= 2; clones
  obj_exeller_clone en pasada aparte; isInactive fuera) y lo dibuja
  en Draw GUI con mezcla aditiva: halo que late + silueta del
  PROPIO sprite del puppet tintado de calor, A TRAVÉS de paredes e
  invisibilidad. EXE real arde más fuerte (r=26 + aro + núcleo, late
  al doble) que esbirros/clones (r=14 tenue): la diferencia de
  tamaño ES la lectura táctica. Se apaga si Amelia se demoniza (el
  juego ya da la flecha del exe). Macros AMELIA_AURA_* en
  scr_amelia_special. Registro en el .yyp (+1 línea en resources).
  LECCIONES: (1) registrar el objeto NUEVO en el .yyp o queda
  huérfano (bug conocido de obj_amelia_bomb); (2) los clones NO
  declaran angle — variable_instance_exists antes de leer un var de
  instancia ajena (patrón obj_ghz_water); (3) var re-declarado en un
  mismo evento es legal en GML y es estilo local (obj_unlockables
  tiene 13 bucles for(var i)); (4) el puppet dibuja con
  _f2xs=image_xscale (salvo squash de Sally fase 2) y pasa angle
  TAL CUAL al draw_sprite_ext (obj_amelia en cambio usa
  radtodeg(angle): convenciones cruzadas) — la silueta copia la del
  puppet para caer sobre el sprite real que se ve en pantalla.

- 2026-11-02 (sol-y-luna v2.13): el ARCANO III de la página de Amelia
  entra al código. SOL: Amy Canon gotea 1 ring cada 7 s mientras viva
  (pausa escondida/muerta) por el camino de Cream (CLIENT_CREAM_SPAWN_
  RINGS): server acepta CH_AMY_CANON, spawnea 1 solo anillo worth 1 y
  su suelo anti-spam baja a 6 s (Cream/Vanilla siguen a 10). LUNA:
  Amelia oculta = invisible GRADO EXE (Draw_0 del puppet: alpha 0 solo
  en el cliente del EXE; el resto la sigue viendo a 0.5; nick/HP ya
  cortados por !isHiding para todos) + VELO DE GRACIA 3 s / CD 15 s
  (flanco de subida de isHiding en el Step del puppet — cada cliente
  lo deriva IGUAL: posicion + LOOKDOWN + escondite — y los 3
  indicadores del exe la saltan durante la gracia). ECLIPSE: el stun
  de la trampa arrastra CEGUERA de 4 s a la victima EXE-side
  (global.eclipseTimer en obj_level: reloj en Step, velo 480x270 con
  envelope triangular de 30 frames en Draw_64; puppets supervivientes
  sin cuerpo NI HUD en su cliente; esbirros y el propio EXE visibles).
  Cero paquetes nuevos; el Sol reusa el paquete de Cream. LECCIONES:
  (1) el isHiding del puppet NO viaja por red: cada cliente lo deriva
  de position+estado, perfecto para flancos consistentes; (2) el
  Game.c de la RAIZ del server es legacy SIN compilar — el vivo es
  states/Game.c (confirmado contra disasterserver/CMakeLists.txt);
  (3) el GUI del juego es 480x270 (spr_screenoverlay) para rectángulos
  de pantalla completa; (4) el suelo anti-spam del server debe quedar
  POR DEBAJO del ritmo legitimo del cliente (6 < 7 s) o se come
  paquetes sanos por jitter.
- 2026-11-05 (v5.0 LMS «El Show Fuerte»): Sonic último superviviente
  => el show: reloj a 282 s (LMS_TIME_SEC = duración de Undefeatable
  V2, descargada de file.garden y convertida a ogg q3), canción para
  TODOS (mus_undefeatable streamada), banner obj_lms_banner/spr_
  lms_banner (4 frames pixel-art «LAST MAN STANDING»), cura a 100,
  bloqueo 55% de TODO el daño (scr_lms_sonic_try_block tras la Torre
  en scr_player_hurt, patrón Chocola + 60f i-frames), inmunidad a la
  MARCA DE DEBILIDAD de Metal Amy (gate en scr_weak_mark_hit) y
  TODOS los stuns de Sonic +2 s (golpe X 3->5, parry 3,5->5,5 y la
  BOLA del spindash aturde por contacto SOLO en LMS — estado SPIN
  del puppet, macro LMS_SPIN_STUN). Paquete NUEVO SERVER_GAME_LMS al
  final del enum en los DOS lados (server: detección en game_state_
  tick con latch game.lms + reenvío en game_state_join; el reloj
  solo SUBE). Práctica (.sp) también dispara el show (exe=0xFFFF no
  cuenta). Gates de música: la chase del anillo y el banner de
  muerte súbita no pisan la canción (la demonización del server
  sigue). FIX EXTRA: el stun de 3,2 s del DJ de FW Amy era código
  muerto (el bloque de stun exige isAttacking y FW no lo envía);
  la puerta ahora acepta (FW && isDJ). REQUIERE RECOMPILAR SERVER.
  Validador 139/139 + server cmake limpio + smoke test OK. LEEME_
  LMS_V1.txt con macros ajustables y guion de prueba. Pendiente:
  partida real.

- 2026-11-21 (editor-v54): RONDA DEL EDITOR (Suite_TD2D.html, la
  herramienta web de la raiz del repo — NO es el juego). BUG OFF-BY-ONE
  en plaqueMapFor (v53.1): cruzaba los redirects de obj_lobby/Draw_0.gml
  (comparan sprInd, idx 0-based de chars[]) con el idx de la MACRO
  CHARACTER_* (1-based) => cada redirect caia en el personaje ANTERIOR;
  Rouge heredaba el placeholder Knux de Kris y Kris quedaba missing.
  FIX: clave sprInd real = macroIdx-1 (survivors); killers tal cual.
  Rouge ahora = "sin placa" + boton crear (el juego hoy le dibuja la
  placa de BLAZE cruda, peor que placeholder); Kris = frame 1 (su
  placeholder Knux real del juego). GENERADOR regenIconRouterBlock
  sincronizado 1:1 con el bloque ACTUAL (v39/v40: Rouge icono 13 + fila
  propia (CHARACTER_ROUGE-CHARACTER_TAILS)*7 + hit/demon/escaped propios;
  antes escribia Rouge=Knux en todo y un "Escribir" BORRABA el estado
  real). NUEVOS en el editor: nombre con tags de color {r}..{w} (igual
  que las lineas; decodePlaque emite name.tagged por runs con
  tagOfColor), 8 presets "nombre rapido", y boton "+ propio" en TODAS
  las filas de la tira = CARTEL INDEPENDIENTE para cualquier personaje
  (mismo flujo del "+ crear": placeholder editable + Escribir crea
  sprites/spr_char_info_<key> + redirect + .yyp). fw/sallycanon/
  vanilla ya eran sprites propios (v53.1, se mantiene). Version del
  Suite: v6.4. Validador scripts/check_v54.py (32/32) + E2E Node con
  archivos reales + browser vivo (agent-browser). LECCION NUEVA (8.16):
  al cruzar sprInd (chars[]) con roster (macro): restar 1 en survivors;
  y CADA generador que reescribe un bloque GML debe regenerarse 1:1 con
  el bloque ACTUAL del repo, no con la version congelada de cuando se
  escribio (regenIconRouterBlock v5.2 borraba v39/v40).

- 2026-11-21 (editor-v54.2): CRASH REAL EN EL JUEGO por el writer de
  placas v54: "Variable spr_char_info_rouge not set" en obj_lobby
  Draw_0 line 193 al pasar de Rouge a Kris. CAUSA DOBLE: (1) el writer
  escribia 'else if (sprInd == CHARACTER_ROUGE)' — macro 1-based (15)
  contra sprInd 0-based (Rouge 14): la linea se disparaba con KRIS
  seleccionado (15==15) y llamaba draw_sprite(spr_char_info_rouge);
  (2) el sprite NUNCA se registro en el .yyp porque pjYypName (fallback
  local del bloque Arte, que corre ANTES que el modulo PJ setee
  window.__pjHelpers) solo escaneaba S.files (modo files, solo lectura)
  => en modo fs devolvia null => newPlaqueRegisterYyp fallaba con un
  toast y seguia. REPARACION del juego: Draw_0.gml con 'sprInd == 14'
  (Rouge) y 'sprInd == 15' (Kris) + registro de los 2 sprites en el .yyp
  (2530->2532) + 2 entradas en .resource_order. WRITER FIXEADO (8
  parches + v54.2b + v54.2c): pjYypName robusto (fs recorre raiz),
  condicion 0-based con comentario FUERA del parentesis (v54.2c: dentro
  del parentesis la regex del mapa no la veia), reemplazo de linea
  vieja mal indexada ANTES del reDone (idempotente), registro .yyp con
  RELECTURA-VERIFICACION + resource_order, uid 100+ re-deducido (trio
  'ent.uid=' absurdo eliminado), undo con regex de digito, aviso
  "cierra GameMaker" al crear placas nuevas, parser del mapa tolera
  comentario tras la condicion, y sprite propio EXISTENTE gana al
  redirect de tira en plaqueMapFor (orden del juego: la cadena
  draw_sprite propia va antes del else de la tira; sin esto Kris
  editaria el frame 1 Knux). Validador check_v54_2.py 33/33 + E2E Node
  6/6 (malo->fixed, bueno->already sin duplicar, killers macro, parser
  ve lineas nuevas, yypName 3 modos) + browser vivo (mapa: Rouge y Kris
  = sprites propios, Jinna frame 16 intacta, click Rouge abre su placa,
  0 errores). LECCION NUEVA (8.17): un writer que emite GML debe emitir
  SOLO sintaxis que el propio parser del Suite puede releer — el
  comentario dentro del parentesis rompia el roundtrip; y CADA
  escritura de recurso (.yyp) debe re-leerse y verificarse, porque el
  paso anterior puede haber fallado en silencio (toast perdido) o
  GameMaker abierto puede pisarla al guardar.

- 2026-11-21 (editor-v54.3): DENUNCIA de la duena: "quitaste otra vez del
  editor a Rouge" (screenshot). INVESTIGACION COMPLETA: la fila de Rouge
  NUNCA fue quitada — su Suite (78e6d5fa, con la v54.2 aplicada) lista
  22/22 filas en el orden correcto (... Metal Sonic, Amelia, Blaze,
  Fleetway Amy, ROUGE, KRIS, [Killers] EXE Original... Jinna). El
  screenshot mostraba la lista SCROLLEADA: la ventana visible terminaba en
  Fleetway Amy con scrollbar; Rouge y Kris estan UNA vuelta de rueda por
  debajo. Pruebas: top bar "22 personajes", SIN seccion "Sin placa
  (aún)" (solo aparece si alguien falta), SIN boton "+ crear", botones
  "+ propio" solo en filas de tira (Amelia/Blaze) — todo consistente con
  el mapa completo. Browser en vivo: click en fila Rouge/Kris funciona,
  selecciona y abre su placa propia. FIX REAL (v54.3, UX): (U1)
  scrollSelIntoView() — al construir la lista/seleccionar/click, la fila
  elegida se lleva SIEMPRE a la vista (scrollIntoView block:'nearest');
  sin esto una seleccion por codigo quedaba bajo el fold y PARECIA que el
  personaje no existia; (U2) igual al abrir placeholder nuevo (fila al
  final de "Sin placa"); (U3) contador "22 filas · ▼" junto al header
  con tooltip "los killers van DESPUÉS de Kris, baja con la rueda". La
  duena tambien re-guardo el sprite de Rouge desde GameMaker (GUIDs
  nuevos 72756c26/f2a76dea; los viejos 7ed4d01e/46440f23 salieron
  limpios) y retoco el arte de Kris — ambos estados verificados: .yy
  parsea, PNG+layer existen, registro .yyp y resource_order intactos.
  LECCION (8.18): antes de responder a una denuncia de "X desaparecio",
  verificar si X esta bajo el fold de una lista scrolled — y arreglar el
  UX (auto-scroll + contador) para que la sospecha no pueda volver a
  nacer. Validador check_v54_3 additions en check_v54_2.py.

- 2026-11-22 (v70 SUITE CAJAS): duraciones de las cajas configurables
  desde el Suite. GML: 4 macros ITEMBOX_*_TIME al top de net_state_game.gml
  (SHIELD 5 s / INVULN 3 s / ELECTRIC 2.5 s / BOOTS 8 s, defaults de la
  casa v62) reemplazan los literales del switch(_type) — convención del
  repo verificada: las 745 macros existentes viven TODAS a nivel de
  archivo, ninguna dentro de función. SUITE_TD2D.html: módulo nuevo
  «📦 Cajas» (categoría Sistema): 4 filas con slider/número de segundos,
  edición por el motor real de macros (AnimCore.setMacro), escritura con
  T.writeEdits (backup + deshacer), panel de notas explicando cada
  recompensa y que la invulnerabilidad comparte timer con el golpe pero
  solo cambia el valor de la caja. VERIFICACIÓN (regla 6): check_v70.js
  37/37 (ejecuta el motor REAL del Suite extraído del HTML contra el GML
  real: parse de las 4 macros, setMacro 8→12 s, idempotencia, formato
  (60*N), 1 línea de diff, sintaxis de los 10 bloques JS, tags balance,
  superficie de red intacta) + E2E en navegador real (agent-browser +
  driver iframe + http.server): módulo clicable, 4 filas con valores
  reales (5/3/2.5/8 s), edición por input 12 s, reconfiguración de las 4
  (7/4.5/3.25/20 s), slider con decimales (6.25), writeEdits escribe el
  archivo COMPLETO con (60*12), backup con el original (60*8), undoLast
  restaura, 0 errores JS. Cero cambios de red/server (regla 7).
  NOTA v69: la v69 (botas snd_speedboost + duck anti-camping) fue
  entregada como zip v69 en download/ pero GitHub sigue SIN ella: este
  v70 se construyó sobre origin/main (6977f00a). Aplicar v69 y v70 es
  independiente y no chocan (v69 = audio, v70 = macros de duración).
- 2026-11-22 (itembox-investigation): FETCH found new owner commit
  9dff8484 ("up"): applies our v54.3 editor fix + ADDS 6 new item box
  sprites (ring/shield/invincibility/lightning-shield/speedboots/
  boxused) in a new folder sprites/folders Itembox + .yyp +
  resource_order — she is expanding the Kafmonitor system. Full
  investigation of the CURRENT system added as section 3.4.1: the one
  object (obj_kaf_speedboobster), break conditions in
  scr_collision_objects, the CLIENT/SERVER_KAFMONITOR_STATE protocol,
  server KafSpeedBox.c entity (11 boxes, 25-30 s respawn), the boost
  reward (isBoosting=true forced 12px/frame run, cancelled by walls/
  springs/hurt), Tails projectile interaction, the in-map hazard tip,
  and the exact recipe to extend it for the 6 new box types.

- 2026-11-22 (itembox-v2-design): owner specced the 5 reward types + asked
  how to spawn boxes randomly without walls/pits. Full investigation of
  the reusable mechanics (ring collect flow + 119 cap, Sally shield
  shieldTimer 5*60 + 60f invuln, hurttime 3*60 i-frames, Eggman electric
  shield 60*1.5 + spr_electroshield + 15 s recharge, speeds: chars run
  9-12 px/f via *_MAXSPEED macros, Kaf boost 12 forced, spindash base 8)
  and the random-spawn answer: hand-placed spawner objects + server-side
  random pick (Ring.c goto-gen pattern), server sends sx,sy IN the packet.
  Design recorded as section 3.4.2 + delivered as
  download/Diseno_Cajas_Items_Aleatorias.docx (Spanish, 10 sections,
  4 tables). NOT implemented yet — implementation order F1-F4 recorded.

- 2026-11-22 (v62 IMPLEMENTED): the item-box system of 3.4.2 landed
  end-to-end in one session (owner approved the design: "podemos
  probarla"). 18 spawners, 20 s cadence, max 4 alive, weights
  35/20/15/15/15, rewards with exact house values, electric shield stun
  via the parry signal channel, boots as controllable speed, ghost trail
  reused via effectTime, PLAYER_ELECTROSHIELD bit 7 shared. 37 files
  (3 new C, 4 new obj_itembox event files, 22 Draw overlays, LEEME_
  ITEMBOX_V62.txt, check_v62.py). Fixed owner's resource_order gap for
  spr_invincibility_box from commit 0f989734. check_v62.py = TODO OK.

- 2026-11-22 (v71 FIX crash + shield-for-all): owner reported the runtime
  crash "Variable obj_amy_canon.shieldTimer(100297, -2147483648) not set
  before reading it" at net_state_game L2519 (case 1 = shield reward of
  SERVER_BOX_STATE, the v70 itembox). Root cause: only obj_sally (Create
  L21) / obj_sally_canon (Create L30) / obj_rouge (Create L150) declare
  shieldTimer; the other 19 character objects do NOT, and v70's reward
  read it unguarded. The v70 comment claimed "works for any character"
  but scr_player_hurt only consumed it for Sally/SallyCanon (+Rouge in a
  separate identical block), and no tick/draw/net-sync existed for the
  rest. Fix = exact mirror of the battle-tested v62 electricShieldTimer
  template, 7 sites / 25 files: (1) net_state_game case 1 guarded
  read+set (same shape as cases 3/4); (2) scr_move_basic generic tick
  with SKIP-LIST — Sally/SallyCanon/Rouge excluded because their own
  scr_sally_special L275 / scr_rouge_special L912 cycles maintain
  shieldRechrage + demonized expiry (a second tick would halve their
  duration); (3) scr_player_hurt generic consume (variable_instance_
  exists guard; Sally achievement + SallyCanon SALLY_CANON_SHIELD_BREAK_
  INVULN ternary kept; Rouge's redundant twin block deleted — it was
  behavior-identical); (4) net_udpprocess writes puppet sallyShield
  UNCONDITIONALLY (electroShield L173 pattern: no stale bubble when the
  bit drops); (5) obj_netclient Step_2 sends PLAYER_SALLYSHIELD for every
  non-EXE character with shieldTimer>0 (historical Sally/Rouge send
  blocks left intact — redundant OR of the same bit is harmless); (6)
  obj_player_puppet Draw_0 generic bubble (spr_sallyshield/spr_
  sallyshield2) for every character EXCEPT Sally/SallyCanon/Rouge (their
  switch cases keep their own sprites: spr_sallyshield_canon for
  SallyCanon); (7) the 19 character Draw_0.gml files (22 minus the 3
  shield-native) draw the bubble locally right after the electric
  overlay, same lazy-var guard. Zero .yyp/.yy/.resource_order changes;
  zero net_packets/server changes (rule 7: the shield stays a
  client-local reward exactly like Sally's own — no new net surface).
  check_v71.py: 43/43 OK (old unguarded reads gone, Sally/Rouge cycles
  intact, brace+paren balance on all 25 touched files, no GameMaker
  project files touched, net surface clean, logic simulation: AmyCanon
  set -> tick 300 frames -> expire -> re-set, hit absorption hurttime=60
  shieldTimer=0, Sally single decrement per frame via skip-list).

- 2026-11-23 (WSS v72): port del mod Lua de SRB2
  "L_WackyStretchyandSquashy" (squash & stretch del cuerpo) — seccion
  3.7 nueva. 30 archivos: scr_wss.gml+scr_wss.yy NUEVOS (carpeta
  Scripts/Players), hook al final de scr_collision_basic, 21 Draw_0 de
  personajes (linea base del cuerpo + scr_wss_draw), obj_sally_canon
  Draw (compone con fase2Sq), puppet Create/Step/Draw (vars + update +
  composicion), .yyp 2541->2542 y .resource_order +1. Cero red/cero
  server/cero fisica (solo args del draw_sprite_ext del cuerpo;
  image_xscale direccion intacto). Validador check_v72.py TODO OK
  (lexer balance 27 GML, parches 1-vez, JSON de proyecto, superficie
  git exacta, simulacion: takeoff 0.315, impacto satura, sharp 12f /
  smooth 28f / jelly 51f 3 cruces overshoot -0.108, anclaje al suelo
  exacto, puppet sin squash falso en pendientes). Entregable:
  download/v72_wss_squash_stretch.zip.
- 2026-11-23 (v73 WSS retune + Exe sin buffs + fix inmunidad): feedback
  de la duena en 3 puntos, los 3 entregados. (1) "la caida se nota un
  poco pero el salto y lo demas no se nota mucho" => retune de 7 macros
  del WSS (ver 3.7): estiron del salto 0.315->0.450 (satura tope),
  aplaste normal 0.21->0.35, Smooth 28f->37f, Jelly misma proporcion
  (60f, 3 cruces, -0.138). (2) "los exes no podran obtener buff pero
  si pueden destruir las cajas negandole el buff al que esta pasando
  por hay" => exe denial a 2 capas (server ItemBoxMap.c/KindAndFair.c
  pid 0 + 2 guardas cliente en net_state_game; ver 3.4.2 v73-A y 6).
  (3) "fix a un bug de inmunidad: si el jugador obtenia otra inmunidad
  (cajas invulnerable) no se reiniciaba la duracion max" => case 2 del
  reward ahora asigna hurttime = ITEMBOX_INVULN_TIME incondicional
  (ver 3.4.2 v73-B). Validador check_v73.py (59 checks, SUSTITUYE a
  check_v72.py) TODOS OK: lexer balance 28 GML, parches v72 intactos,
  macros v73 exactos, fix + denial verificados, gcc -fsyntax-only 2 .c
  con stub enet, .yyp/.resource_order OK, superficie git nucleo v73
  (+v72 sin commitear) sin protocolo/netclient, simulacion numerica
  completa + logica de las 2 reglas portada. Entregable:
  download/v73_exe_denial_invuln_fix_wss.zip. El usuario debe
  RECOMPILAR el server. El push a GitHub lo hace la duena.

- 2026-11-23 (v74 CORRECCION DE ALCANCE + rebase sobre el commit de la
  duena): su mensaje fue "espera los de KAF no los cambies esos que
  trae eso no los cambies en si seguiran funcionando me referia a las
  cajas nuevas" => (A) KindAndFair.c y la seccion SERVER_KAFMONITOR
  STATE quedan con comportamiento ORIGINAL (quien rompe cobra, Exe
  incluido) — el exe-denial aplica SOLO a las cajas nuevas
  (ItemBoxMap.c + guarda cliente en SERVER_BOX_STATE state 2). (B) El
  fetch (regla 1) revelo SU commit ef3c5d87 ("ewe"): v72 aplicada
  byte-exact + SU restauracion de la musica de botas v69 (loop
  snd_speedboost + scr_music_duck en el case 4 y cortes
  audio_stop_sound/scr_music_unduck antes del show LMS y de resultados,
  TODO dentro de net_state_game.gml) — la v73 nunca se aplico. Rebase:
  arbol reseteado a ef3c5d87 y los 3 parches re-aplicados ENCIMA de su
  musica (verificado como invariante nuevo en el validador). El zip
  trae el net_state_game.gml MERGEADO (su musica + fix inmunidad +
  guarda Exe) — extraerlo sobre su repo al dia es todo lo que hace
  falta. Validador check_v74.py (SUSTITUYE a check_v73.py) TODOS OK:
  KindAndFair.c identico a HEAD exigido, 1 guarda (no 2), seccion KAF
  sin veto y flujo original intacto, musica de botas 1/1/2/2, resto
  superset del v73. Entregable: download/v74_kaf_original_cajas_exe.zip.
  OJO si aplico la v73 antes: git checkout -- KindAndFair.c (instruido
  en LEEME_V74.txt). Server: RECOMPILAR igual (ItemBoxMap.c cambio).

- 2026-11-23 (v75 — KAF afecta al Exe de nuevo + restauracion de la
  musica de botas): la duena reporto "el efecto de la caja Kaf no afecta
  al exe te dije que la caja de Kaf original tendria su comportamiento
  normal que le afectaria tanto al exe como al survi solo las cajas
  normales creadas rings speedboost invencibilidad escudo normal y
  electrica serian para survivors". CAUSA RAIZ: ella aplico el ZIP DE LA
  v73 (commit 8ec415a1), que llevaba el veto Kaf (mal entendido de v73,
  corregido solo en el chat como v74 — nunca aplicado). ADEMAS el zip
  v73 borro SIN QUERER su musica de botas: su net_state_game.gml quedo
  byte-identico al de la v73, que fue construido ANTES de su commit
  ef3c5d87 (boots music) — extraer el zip reemplazo el archivo completo
  y se llevo puesto el loop snd_speedboost + scr_music_duck + los 2
  cortes (verificado: 0 referencias a snd_speedboost en 8ec415a1).
  v75 (encima de 8ec415a1): (1) KindAndFair.c restaurado BYTE-A-BYTE al
  original pre-v73 (ef3c5d87) — quien rompe el monitor cobra el boost,
  Exe incluido (el bloque del boost en scr_move_basic L311 hasta maneja
  a EXE_CHAOS: diseno original para todos); (2) guard KAF del cliente
  REMOVIDA de SERVER_KAFMONITOR_STATE; (3) musica de botas RESTAURADA
  (3 hunks de ef3c5d87); (4) se conserva TODO lo demas: guarda Exe SOLO
  en SERVER_BOX_STATE (los 5 tipos de caja nueva — rings, botas,
  invencibilidad, escudo, electrico — son survivors-only, lista
  confirmada por la duena), fix de inmunidad, veto ItemBoxMap.c, retune
  WSS. ItemBoxMap.c y scr_wss.gml SIN cambios (los de la v73 aplicada
  son identicos en funcion). OBLIGATORIO: RECOMPILAR el server — el
  binario v73 lleva el pid-0 del Kaf y sin recompilar el Exe seguira
  sin cobrar el boost aunque el cliente ya no tenga la guarda (pid 0 no
  coincide con ningun nid). Validador check_v75.py (SUSTITUYE a
  check_v73.py y check_v74.py). Entregable:
  download/v75_kaf_exe_boost_boots_music.zip.

- 2026-11-23 (v76 — HAZARD RELOCATE + SPAWN VARIETY): pedido de la duena
  sobre las cajas: "si caen en lava, precipicios y eso, que la caja se
  reubique automaticamente en otro spawn ring" + "que los spawns sean
  SIEMPRE variados, no siempre en el mismo lugar" (confirmo: red ring y
  anillo normal COMPARTEN tabla de spawns — misma entidad Ring.c con
  flag red al 10%, por diseno). Entregado sobre el commit 61a5e248:
  (1) cliente obj_itembox/Step_2.gml — bloque v76 que reubica la caja
  (CLIENT_BOX_RELOCATE de siempre, one-shot) si toca obj_abyss /
  obj_vv_lavacolumn / obj_spike (place_meeting) o la lava de Marijua
  (rect manual identico al del player), en CUALQUIER estado (cayendo o
  apoyada: las columnas de VV erupcionan DESPUES sobre cajas apoyadas);
  (2) server Ring.c — memoria FIFO ult-4 slots de anillo (ring_recent[]
  en Game struct, auto-reset por ronda): con alternativa fresca los
  recientes quedan vetados (6.4% -> 0% de caidas en la ventana); (3)
  server ItemBoxMap.c — veto ult-1 -> FIFO ult-3 zonas (14% -> 0%);
  (4) Server.h — campos nuevos (struct interno, CERO protocolo);
  (5) Ring.c +<stdlib.h> explicito (rand implicito no compila en gcc
  moderno). Veto v74 exe-denial + flujo relocate + nucleo v63 INTACTOS
  (verificado por contenido). Validador check_v76.py (SUSTITUYE a
  check_v75.py) + simulador sim_v76.py. Entregable:
  download/v76_hazard_relocate_spawn_variety.zip. RECOMPILAR el server
  (Ring.c/ItemBoxMap.c/Server.h cambiaron).

### 9.x PLAN device-binding v80-next (SOLO PLAN, 2026-11-23, no implementado)
- PREGUNTA de la duena: personajes exclusivos ligados al DISPOSITIVO
  (no IP). Opinion entregada en PLAN_DEVICE_BINDING_V80.txt (espanol).
- VERIFICADO en codigo: token CLIENT_AMY_AUTH (net_packets.gml:165 =
  Packet.h:171) => Server.c:447-460 strcmp amy_canon_token
  ("SweetPassion", Config.json); amy_authed=false en cada conexion
  (Server.c:192). Solo-token: AMY_CANON/VANILLA/ROUGE/JINNA
  (CharSelect.c:180/247/269/125). Solo-op: SallyCanon/SONIC/KRIS.
- HALLAZGO tecnico clave: el "udid" que manda net_indentity.gml en
  Android es concat de 7 campos PUBLICOS de os_get_info() (MODEL etc)
  => fingerprint de MODELO (igual en 2 moviles iguales), NO identifica
  dispositivo individual. En PC si existe udid real (manual GM LTS:
  clave udid solo Windows/macOS/Ubuntu; Android NO la tiene).
- ANDROID_ID (docs oficiales + busquedas verificadas): 64 bits,
  per-app desde Android 8, sobrevive uninstall/reinstall, se regenera
  con factory reset o rotacion de firma; spoofable con root (Magisk).
  No es infalible; es "muy incomodo de cambiar" para el usuario medio.
- RECOMENDACION: 2 factores = dispositivo (ANDROID_ID via mini
  extension Java ~20 lineas; en PC udid existente) + frase secreta
  SOLO para vincular dispositivos nuevos. Server guarda SHA-256
  (android_id+MODEL+salt) en Config/Devices.json (nunca el ID crudo);
  tope de 3 dispositivos por frase; comandos op .grant/.devices/
  .revoke en server_cmd_handle (Server.c:711, junto a .kick/.ban).
  FAIL-CLOSED: cliente nunca decide; device falso => sin desbloqueo.
  Anticheat NO se toca (regla 7 OK). Alternativas descartadas y por
  que: solo-frase (se comparte), solo-IP (dinamica en movil), Play
  Integrity (Play Console+backend, overkill), cuentas user/pass
  (demasiada UI para 5-6 personajes).
- DECISIONES PENDIENTES de la duena: (1) vinculacion automatica con
  frase vs solo .grant manual; (2) tope de dispositivos (rec. 3);
  (3) hash android_id+MODEL vs android_id solo; (4) .grant por pid
  en partida vs tambien por hash crudo pre-conexion.
- MIENTRAS TANTO: cambiar "SweetPassion" por frase larga aleatoria
  (reduccion inmediata de guess rate), Operators.json solo para IPs
  fijas.

### 9.y PLAN device-binding REV2 v80b (diseno de la duena, 2026-11-23, NO implementado)
- DISENO DUELA: Rouge reservada; la ven/eligen op + token-Amy SIEMPRE;
  cualquier otra escribe ".rouge" en el chat del lobby/seleccion y el
  PRIMER dispositivo que lo usa REGISTRA el claim (Rouge le aparece
  desde entonces, sobrevive reinstalar); los demas reciben "already
  claimed" y Rouge les queda bloqueada. UN dispositivo por personaje.
- VALIDADO con scripts/check_v80b_rouge_design.py: 10/10 touch points
  en el repo (case CMD_EXE Server.c:901 = plantilla del handler;
  States.h:44 enum CMD_*; CharSelect.c:269 guarda Rouge actual
  "id == CH_ROUGE && !v->amy_authed"; net_tcpprocess.gml:188 case
  SERVER_OPERATOR_STATE = plantilla del SERVER_ROUGE_STATE;
  scr_char_locked scr_survivors.gml:1683; chat lobby KeyPress_13.gml;
  cmd_handle llega desde Lobby.c:447 Y CharSelect.c:342 => .rouge
  sirve en ambos estados).
- CMD_ROUGE = 1425644872 (Java hash 31*h+c de ".rouge", punto incluido;
  algoritmo verificado reproduciendo CMD_EXE ".exe" = 1471268; sin
  colision con los 18 CMD_* existentes).
- ARQUITECTURA REV2: device_id real al FINAL del paquete IDENTITY
  (Android: ANDROID_ID via mini extension Java ~20 lineas; PC: udid
  existente); server guarda SHA-256(device_id+MODEL+salt) hex64 en
  Config/Devices.json estilo Bans ({"rouge":{"device":hash,"claimed_by":
  nick,"claimed":fecha}}); case CMD_ROUGE: op/token ya-la-tienen,
  idempotente si ya claim, "already claimed" si es de otro, REGISTRA
  si libre + SERVER_ROUGE_STATE(1) solo a ese peer + re-envio tras
  cada reconexion (patron OPERATOR_STATE); guarda CharSelect pasa a
  !amy_authed && !op && !rouge_claimed; cliente scr_char_locked
  Rouge = token=="" && !isOperator && !rougeClaimed (nueva global,
  false en scr_globals + obj_netclient Create, seteada en el switch
  principal de net_tcpprocess).
- MUERE del v80 anterior: frase para jugadoras, tope 3 dispositivos,
  .grant/.revoke/.devices. SE MANTIENE: extension Java, SHA-256+salt,
  bytes al final del paquete, fail-closed, anticheat INTACTO (regla 7).
- Limites conocidos (aceptados): movil clonado = mismo hash (limite
  fisico sin Play Integrity, fuera de la amenaza real); factory reset
  regenera android_id => claim perdida => borrado manual de la entrada
  (o futuro .rouge_reset op, pendiente de decision).
- DECISIONES PENDIENTES: (1) confirmar claim sin aprobacion op (asi
  recomendado); (2) .rouge_reset/.rouge_who op o edicion manual;
  (3) confirmar op+token ambos ven Rouge (asi leido del texto).
- FUTURO gratis: tabla personaje->hash => ".vanilla"/".sonic" publicos
  = copiar bloque C/D con otro CMD_* y otra entrada JSON.

### 9.z IMPLEMENTADO v80c — Rouge por dispositivo con .rouge (2026-11-23, SI esta en el repo)
- ESTADO: IMPLEMENTADO y verificado (NO solo plan). Diseño final de la
  dueña: Rouge la ven op + token-Amy SIEMPRE; cualquier otra escribe
  ".rouge" y el PRIMER dispositivo registra el claim; los demás "already
  claimed"; SOLO se quita borrando la línea del Devices.txt del server
  (decisión explícita de la dueña: sin comandos de op, formato .txt no
  JSON, editable en Bloc de notas; el server RELEE el archivo antes de
  cada check/claim => borrar línea aplica SIN reiniciar).
- ARCHIVOS NUEVOS server: include/Devices.h (API init/check/claim/hash,
  DeviceClaimResult), include/SHA256.h (FIPS 180-4 header-only, +fix
  #include <string.h> que faltaba — lo cazó el unit test), disasterserver/
  Devices.c (claims en .txt "personaje|hash64|nick|fecha", # comentarios,
  tolerante a líneas corruptas, g_claims[16] en RAM, devices_reload()
  dentro de check/claim con Mutex). Cliente: scripts/scr_device_id/
  (ANDROID_ID via AndroidGetDeviceId en Android, os_get_info udid en PC,
  "" en otras plataformas, cacheado en global.deviceIdCache, trim manual
  estilo token amy porque LTS sin string_trim).
- EDITS server: Config.h +DEVICES_FILE (win "Devices.txt" y ANDROID_DIR),
  Config.c +devices_init() tras collection_init de bans/ops, CMakeLists
  +Devices.c en SOURCES, Server.h BUILD_VERSION 1101→1102 + String
  device_id + bool rouge_claimed en PeerData, Packet.h +SERVER_ROUGE_STATE
  AL FINAL del enum (typedef enum { ... } PacketType;), States.h
  +CMD_ROUGE 1425644872, states/Server.c: lee device_id en peer_identity
  ENTRE pet y los 2 u64 del anticheat (orden espejo exacto con
  net_indentity.gml), tope 200 chars, rouge_claimed via devices_check al
  conectar, SERVER_ROUGE_STATE enviado en 4 puntos (identity_process,
  case CMD_ROUGE exitoso, tras .op, tras CLIENT_AMY_AUTH — siempre
  explicito op||amy||claim), case CMD_ROUGE (op/token="you can already",
  device_id vacio="update it", 4 caminos DEVCLAIM_*), .help +".rouge
  claim Rouge for this device"; CharSelect.c guarda Rouge =
  !amy_authed && !op && !rouge_claimed; compilar_server.bat
  backup_configs/restore_configs +Devices.txt (2 lineas).
- EDITS cliente: net_indentity.gml +buffer_write scr_device_id() entre
  pet y u64s; net_packets.gml +SERVER_ROUGE_STATE al final (enum
  "enum PacketType {"); net_tcpprocess.gml case SERVER_ROUGE_STATE en el
  switch principal setea global.rougeClaimed; scr_globals.gml
  +global.rougeClaimed=false +global.deviceIdCache=""; obj_netclient
  Create_0 BUILD_VER 1102 + reset rougeClaimed por conexión;
  scr_survivors.gml scr_char_locked Rouge = amyCanonToken=="" &&
  !isOperator && !rougeClaimed; yyp +scr_device_id registrado tras
  net_packets.
- EXTENSION JAVA: DisasterServer.java +public String AndroidGetDeviceId()
  (Settings.Secure.ANDROID_ID via RunnerJNILib.ms_activity, try/catch →
  ""), disasterserver.yy +GMExtensionFunction kind 4 (java), returnType 1
  (string; 2=double — verificado contra las 8 funciones returnType:2 del
  proyecto), args [].
- VERIFICACIÓN: scripts/verify_v80c_server.sh → gcc -fsyntax-only 6/6
  (stub enet propio en /tmp, con ENetPeer.address, ENET_PACKET_FLAG_*)
  + unit test REAL de Devices.c 23/23 (SHA-256 vectores NIST incluido
  1M×'a', claim/taken/already, borrado de línea libera SIN reiniciar,
  corruptos tolerados, hash determinista). scripts/check_v80c_all.py →
  35/35 espejo integral (enum igual ambos lados, orden IDENTITY idéntico,
  BUILD 1102 ambos, 4 puntos SERVER_ROUGE_STATE, hash comando).
- IMPORTANTE para próximas versiones: BUILD_VERSION cambió => APK 1101 no
  conecta a server 1102 (version mismatch intencional). devices_claim
  con device_id vacío: hash de "" — el CMD_ROUGE ya filtra len<=0 antes.
  OJO bugs de regex en checks: el enum C abre "typedef enum {" y el GML
  "enum PacketType {" — rstrip().endswith sobre el archivo entero da
  falsos negativos (macros después del enum).

### 9.z+1 v80d (2026-11-24) — LECCION CRITICA DE EMPAQUETADO
- BUG REAL DEL ZIP v80c: scripts de cliente SUELTOS en scripts/ no
  los carga GameMaker (viven en scripts/<nombre>/<nombre>.gml). El
  cliente quedo en scripts viejos sin device_id => .rouge muerto,
  PERO compilaba y conectaba (BUILD_VER vive en obj_netclient que
  si se copio bien) => bug invisible. Fix: v80d_fix_ruta_scripts.zip
  (rutas correctas, verificado 41/41 con scripts/check_v80d_zip.py).
- REGLA PARA SIEMPRE: en cualquier zip de entrega de scripts GML,
  cada script en scripts/<nombre>/<nombre>.gml. El .yy solo si el
  script es NUEVO (y su parent debe existir en el .yyp). Los 5
  editados aqui (net_indentity, net_packets, net_tcpprocess,
  scr_globals, scr_survivors) van SIN .yy: sobrescriben el .gml
  dentro de la carpeta ya registrada en el proyecto de la duena.
- Estado del protocolo: SIN CAMBIOS vs v80c (BUILD 1102 ambos
  lados). Server v80c compilado + APK v80d = compatibles.
- Diagnostico rapido para la duena si algo no responde: (1) .info
  en el chat => debe decir v1102; (2) Devices.txt al lado del exe
  existe solo con server 1102; (3) probar .rouge en el LOBBY.
  Respuesta "this device can't claim Rouge (update the game)" =
  cliente sin device_id (exactamente el bug del zip v80c).

### 9.z+2 v80e (2026-11-24) — FIX JAVA ms_activity
- ERROR REAL del usuario (log Igor completo): "cannot find symbol
  variable ms_activity" en DisasterServer.java:29 al compilar el
  APK con runtime-2026.1.0.28. Causa: RunnerJNILib.ms_activity NO
  existe en ese runtime; la via correcta y documentada (foros GM
  2014-2023, todas las extensiones) es RunnerActivity.
  CurrentActivity (campo publico estatico de
  com.yoyogames.runner.RunnerActivity).
- FIX: import RunnerActivity + Activity act =
  RunnerActivity.CurrentActivity + catch(Throwable) (fail closed).
  Verificado compilando con ECJ 3.31 (archive.eclipse.org,
  /tmp/ecj3.jar) contra stubs fieles del runtime: nuevo OK, viejo
  reproduce el error exacto (scripts/verify_v80e_java.sh).
- ENTREGABLE: download/v80e_fix_java_runner.zip (45/45 checks,
  scripts/check_v80e_zip.py). Instalacion = reemplazar SOLO
  DisasterServer.java + recompilar APK. Server y GML intactos vs
  v80d. Estado del protocolo: SIN CAMBIOS (BUILD 1102).
- LECCIONES: Java del runner solo contra API citada de fuente
  verificable; catch Throwable siempre en extensiones; ECJ sirve
  como javac del sandbox (JRE + jar, fuente 11).

### 9.z2 v80g — FIX DEFINITIVO Java: reflection pura (2026-11-24, SI en el repo)
- ESTADO: DisasterServer.java v80g verificado contra los DOS runtimes del
  usuario. El reparador download/reparar_disaster2d.bat ahora es v80g.
- BUG v80e (MIO, causa del compileReleaseJavaWithJavac FAILED de las 22:40
  y del paste de hoy): import com.yoyogames.runner.RunnerActivity NO existe
  en runtime-2026.1.0.28. Log Igor del usuario (paste 2, linea 4319):
  RunnerActivity.java se copia de
  .../runtime-2026.1.0.28/android/runner/ProjectFiles/src/main/java/
  YYAndroidPackageDomain/YYAndroidPackageCompany/YYAndroidPackageProduct/
  RunnerActivity.java  -> a  .../src/main/java/com/teamexeempire/disaster2dm/
  RunnerActivity.java  (PAQUETE DEL JUEGO). En com/yoyogames/runner/ solo va
  RunnerJNILib.java (linea 4310). En runtime-2026.0.0.23 (paste 1) RunnerActivity
  SI iba a com.yoyogames.runner => los dos layouts existen y el usuario tiene
  los DOS runtimes instalados (log 1 usa .23, logs 2-3 usan .28).
- FIX v80g: DisasterServer.AndroidGetDeviceId SIN imports del runner:
    Class.forName("${YYAndroidPackageName}.RunnerActivity")  (primero, .28+)
    catch ClassNotFoundException -> Class.forName("com.yoyogames.runner.RunnerActivity")
    (fallback, runtimes viejos); getField("CurrentActivity").get(null);
    getContentResolver() por reflection; Settings.Secure.ANDROID_ID igual;
    catch (Throwable) -> "". Compila en cualquier runtime (no linka nada del
    runner en compile-time).
- VERIFICACION v80g (scripts/verify_v80g_java.sh + verify_v80g_run.sh, ECJ
  3.31 source 11): A) compila contra layout .23; B) compila contra layout
  .28; C) v80c/d (ms_activity) y v80e (import RunnerActivity) FALLAN contra
  .28 (reproduce el error real); D) PRUEBA FUNCIONAL EJECUTADA en JVM:
  D1 layout .28 devuelve id + fail-closed con CurrentActivity null; D2 layout
  .23 resuelve por el fallback; D3 ambas rutas rotas => '' sin crash.
- REPARADOR v80g (gen_reparador_v80f.py regenerado; bat 22090 bytes, 462
  lineas, more +13): ademas de lo de v80f, el modo A ahora captura la salida
  de Igor con Tee-Object a %TEMP%/d2d_build_<stamp>.txt, extrae lineas
  'error:', autodiagnostica (ms_activity => aplica v80g y reintento UNA vez;
  import RunnerActivity => igual; gradlew/Win32Exception => antivirus PASO 3)
  y reintento unico con limpiado de cache. Diagnostico verificado contra los
  3 logs reales del usuario (scripts/verify_v80g_bat.sh paso 4): log 22:40
  => ms_activity, log 00:21 => gradlew borrado, log 09:58 (crash del .23,
  distinto: libyoyo.so Startup, no es Java) => NO RECONOCIDO (correcto).
- OJO log 09:58: crash NATIVO (libyoyo.so RunnerJNILib_Startup) con runtime
  .23 + MultiClientExtensionTest compilado => si el usuario vuelve al .23
  puede seguir crasheando por el bug nativo del multi-client, NO por Java.
  Recomendar quedarse en .28.

### 9.z3 v80h (+v80h2 CORRECCION) — FIX GML: crash "point_in_circle argument 1 undefined" boton V (2026-11-24)
- CONTEXTO: tras v80g el BUILD ANDROID YA PASA (Java compila, APK instala y
  arranca). El error nuevo es GML RUNTIME:
    "point_in_circle argument 1 incorrect type undefined
     gml_script-scr_controls_update_touch (line 223)
     gml_object_obj_controls_step_1 (line 5)"
  Step_1.gml lin 5 = scr_controls_update_touch() (verificado contra repo).
- CAUSA (verificado contra repo teamexeempire/disaster2d-oss v110, commit
  unico 5155497b23 2024-08-06 "Upload (v110)"): el proyecto del usuario es
  repo v110 + parches propios (V v4.0: global.KeyV en scr_globals lin 72;
  V v78: bloque V de DOS circulos con UN VTouchId en update_touch + bV2*
  en obj_config vMainTouch). El point_in_circle de la zona 223 es del
  bloque V v78 y lee obj_config.bV2X/bV2Y/bV2Scale: si el Create de
  obj_config no tiene vMainTouch (parche aplicado a medias), esas vars NO
  existen -> undefined -> crash. Los 9 botones originales (dpad,A..G,W)
  usan vars que existen siempre (repo) => el juego llega al V y muere ahi.
- FIX v80h = V-DEFENSE: bloque al PRINCIPIO del cuerpo de
  scr_controls_update_touch() que garantiza las vars del V:
    if (!variable_instance_exists(obj_config.id, "bV2X") || ...bV2Y...
     || ...bV2Scale || ...bV2Opacity) { defaults v78: 378,121,1,0.6 }
    if (!variable_instance_exists(id, "VTouchId")) VTouchId = -1;
    if (!variable_instance_exists(id, "VPressed")) VPressed = funcion
      (keyboard_key_press(global.KeyV) / release);
  Corre CADA STEP antes del loop de touches; idempotente (no pisa valores
  existentes: simulado caso config completo bV2X=390 queda intacto).
- REPARADOR v80h (download/reparar_disaster2d.bat, 24381 bytes, more +13,
  sha256 08f8bf111ca30b73): PASO 5b nuevo — parchea
  scripts/scr_controls_update_touch/scr_controls_update_touch.gml del
  proyecto con [regex]::Replace sobre 'function scr_controls_update_touch
  \(\)\s*\{' insertando el V-DEFENSE tras la cabecera; backup .bak_stamp;
  idempotente (detecta 'v80h V-DEFENSE'); Set-Content -Encoding UTF8.
  Junto al PASO 5 (Java v80g) y el modo A con captura de log/autodiagnostico.
- VERIFICACION v80h: scripts/verify_v80h_snippet.py (lint GML + simulacion
  3 casos: crea defaults / no pisa / mixto + insercion en repo v110 lintada)
  y scripts/verify_v80h_bat.sh (extraccion more+13; GML del here-string ==
  snippet; parche del script USUARIO RECONSTRUIDO (repo+bloque V v78) con
  la MISMA regex del PS: llaves/parens OK, defense en lin 3 ANTES del
  point_in_circle del V en lin 239; defaults correctos; idempotencia).
- BUGS de generacion encontrados y corregidos en el camino: (1) el GML
  embebido llevaba \r\n antes del replace global PS->CRLF => \r\r\n
  (detectado por verify, corregido: el defense va en \n); (2) el chequeo
  de llaves contaba la \{ escapada del regex PS como llave PS; (3) el
  orden de here-strings es JAVA, GML(5b), JAVA2(reintento) — identificar
  por contenido, no por indice.
- NOTA: la linea exacta 223 del script del usuario no es verificable sin
  su archivo (mi reconstruccion la pone ~227-239 segun variantes); el fix
  es INDEPENDIENTE de la linea exacta porque protege las 3 unicas vars del
  V que pueden ser undefined (bV2* via obj_config, VTouchId/VPressed via
  self). _x/_y siempre son real (device_mouse_x_to_gui).

### 9.z4 v80h2 — DIAGNOSTICO DEFINITIVO contra el REPO REAL del usuario (2026-11-24)
- REPO REAL DEL USUARIO: github.com/AmyRose21/disaster2d-oss (el usuario lo
  paso en el chat). Clone completo (1.2GB, 40268 archivos): commit
  3d04c1bf "ewe" 2026-11-24 11:35 -0400. El zip v80e del proyecto y este
  repo coinciden en lo esencial; ANTES trabajaba sobre teamexeempire/
  disaster2d-oss (v110 upstream) + reconstrucciones — desde ahora usar
  SIEMPRE el repo de AmyRose21 como fuente de verdad (regla 1: fetch cada
  consulta).
- LINEA 223 REAL (verificada en el archivo, no reconstruida):
    var _inV = point_in_circle(_x, _y, obj_config.bVX, obj_config.bVY, 22 * obj_config.bVScale)
        || (jUse && point_in_circle(_x, _y, obj_config.bV2X, obj_config.bV2Y, 40 * obj_config.bV2Scale));
  Es el bloque V v78 (parry Amy Canon). El v80h ANTERIOR diagnostico
  "obj_config.bV2X undefined" — INCORRECTO (a medias): el obj_config real
  del repo SI define bVX/bV2X con try/catch + defaults; el problema es otro.
- CAUSA REAL (3 evidencias, todas citadas):
  1. Doc oficial Runner_Errors: "argument (index)... where an index of 1 is
     the FIRST argument" => argument 1 = _x (la coordenada del touch), NO
     obj_config.bVX. El v80h miro el argumento equivocado.
  2. Doc oficial device_mouse_x_to_gui: en movil "this will only be updated
     WHILE THE SCREEN IS BEING TOUCHED" => slots de touch sin dedo pueden
     devolver undefined para _x/_y.
  3. Patron de la casa en el propio repo: los 10 point_in_circle originales
     del loop van TODOS detras de "_state &&" (short-circuit sin dedo), y
     obj_game_chat/Step_0 solo lee device_mouse_*_to_gui tras
     check_button/_pressed. El bloque V v78 fue el UNICO que llamo
     point_in_circle SIN guarda _state => corre 24 veces/frame con slots
     sin tocar => _x undefined => crash al ARRANCAR en Android (ni hace
     falta tocar la pantalla).
- FIX v80h2 = V-GUARD: sustituir las 2 lineas del _inV por:
    var _inV = _state
        && !is_undefined(bVX) && !is_undefined(bVY) && !is_undefined(bVScale)
        && point_in_circle(...)
        || (_state && jUse && !is_undefined(bV2X/bV2Y/bV2Scale) && point_in_circle(...));
  _state primero (patron casa) + blindaje is_undefined por si el 1.bson
  viniera corrupto (json_parse NO lanza al faltar un campo: el try/catch
  del load() no cubre ese caso — por eso el blindaje extra).
- VERIFICACION: verify_v80h2_guard.py (contra archivo REAL: lint, bloque
  original localizado, 11 point_in_circle intactos, simulacion 6 casos:
  arranque-sin-tocar original=CRASH/fixed=False; dedo sobre V pequena y V
  principal identico al original; lobby identico; bVX undefined+dedo
  original=CRASH/fixed=False; dedo lejos=False en ambos) y
  verify_v80h2_bat.sh (bat completo: extraer PS1, GML del here-string ==
  snippet, 3 vias de parche sobre el archivo real — literal, regex
  tolerante a whitespace, upgrade desde v80h vieja — + idempotencia +
  lint de los 3 resultados).
- BAT v80h2: download/reparar_disaster2d.bat 25988 bytes, more +13, sha256
  aee4a0e7ac8d405b, 516 lineas. PASO 5b ahora SUSTITUYE el bloque _inV
  (antes insertaba el V-DEFENSE al inicio, que protegia las variables
  equivocadas); 3 vias + deteccion de v80h vieja (la quita por marcadores
  y aplica la v80h2) + backup .bak_stamp + idempotente.
- LECCION (a LEARNING.md): (a) NUNCA diagnosticar un "argument N" sin
  verificar la base del indice (doc oficial: base 1); (b) en moviles,
  device_mouse_*_to_gui solo es fiable CON dedo — todo punto/rectangulo
  tactil debe ir detras de _state/check_button; (c) pedir SIEMPRE el repo/
  archivo real antes de diagnosticar (el v80h fue un diagnostico a ciegas
  que resulto incorrecto en la causa, aunque el fix defensivo no haria
  dano); (d) json_parse no lanza excepcion por campos faltantes: struct
  .campo faltante = undefined silencioso, los try/catch NO protegen eso,
  usar is_undefined o variable_instance_exists.

### 9.z5 v81 — SONIC/KRIS/SALLY CANON por dispositivo (.sonic/.kris/.sally) (2026-11-25)
- PEDIDO de la duena: "ok puedes añadir el mismo sistema como rouge con
  sonic kris sally canon" — los 3 personajes que v78 hizo solo-operador
  pasan AL SISTEMA DE CLAIMS POR DISPOSITIVO de v80c (Rouge): los ve y
  elige el token de Amy, los operadores y el PRIMER dispositivo que
  escriba el comando en el chat; los demas "already claimed"; se
  quita SOLO borrando la linea del Devices.txt (sin reiniciar).
- COMANDOS: .sonic (hash Java 1426561726), .kris (45782527), .sally
  (1426142845) — verificados SIN colision contra los 19 CMD_* previos
  y entre si (scripts/v81/calc_hashes.py; ".sallycanon"/".sallyc"
  quedaron descartados por largos, ".sc" por cercano a .sp/.stink).
- PAQUETE: SERVER_CLAIM_STATE (u8 sonic, u8 kris, u8 sally) — los TRES
  estados en UN paquete, al FINAL del enum en ambos lados (regla de
  oro). Alternativa descartada: 3 paquetes separados = 3 enums nuevos
  para lo mismo. El cliente los lee en el MISMO orden en el switch
  principal de net_tcpprocess (case nuevo junto a SERVER_ROUGE_STATE).
- SERVER (estados/Server.c): server_cmd_claim() — helper estatico que
  factoriza el flujo completo del CMD_ROUGE (op/token="you can already
  pick X~", idempotente, device_id vacio="update the game",
  DEVCLAIM_OK/ALREADY/TAKEN/ERROR) para no triplicar 60 lineas; los 3
  cases son UNA linea: return server_cmd_claim(v,"sonic","Sonic",
  &v->sonic_claimed). En DEVCLAIM_OK re-envia SERVER_CLAIM_STATE con
  el estado real de los 3 flags (op/token ya descartados arriba).
- SERVER puntos de envio (4): identity_process (tras SERVER_ROUGE_STATE,
  siempre explicito op||amy||claim por campo), CMD_SONIC/KRIS/SALLY
  exitoso, tras .op (1,1,1), tras CLIENT_AMY_AUTH. Al conectar:
  v->sonic/kris/sally_claimed = devices_check("sonic"/"kris"/"sally",
  device_id) (Devices.c SIN CAMBIOS: la clave es el string del
  personaje, DEVICES_MAX 16 sobra para 4 claimables).
- SERVER guards: CharSelect.c CH_SONIC/CH_KRIS/CH_SALLY_CANON pasan de
  "&& !v->op" a "&& !v->amy_authed && !v->op && !v->*_claimed" (mismo
  doble seguro que CH_ROUGE; respuesta identica a "ocupada" = result 0,
  nada se registra ni difunde).
- SERVER .help: +3 lineas (.sonic/.kris/.sally claim X for this device)
  junto a la de .rouge.
- CLIENTE: net_packets.gml +SERVER_CLAIM_STATE al final (detras de
  SERVER_ROUGE_STATE con coma); net_tcpprocess.gml case nuevo lee 3 u8
  en orden -> global.sonicClaimed/krisClaimed/sallyCanonClaimed;
  scr_globals.gml declara las 3 globals (false) junto a rougeClaimed;
  obj_netclient/Create_0.gml reset de las 3 por conexion + BUILD_VER
  1102->1103; scr_survivors.gml scr_char_locked: las 3 reglas pasan de
  "!global.isOperator" a 'global.amyCanonToken == "" &&
  !global.isOperator && !global.<x>Claimed' (header del script
  actualizado: v78 -> v81).
- ESPEJO RAIZ: el repo de la duena mantiene AMBAS copias de
  net_packets/net_tcpprocess/scr_globals/scr_survivors (scripts/X.gml
  SUELTO + scripts/X/X.gml); en HEAD eran identicas => el zip incluye
  las 8 (4 carpetas + 4 raiz) para que ninguna quede vieja. GameMaker
  solo carga las de carpeta, pero git queda consistente (v80d al reves).
- BUILD: BUILD_VERSION 1102->1103 (server) y BUILD_VER 1102->1103
  (cliente): protocolo movido = version mismatch intencional con APKs
  1102. .ver del server muestra v1103 solo (STRINGIFY).
- VERIFICACION: scripts/v81/check_v81.py 67/67 OK (hashes, enum espejo
  IGUAL en ambos lados, orden sonic<kris<sally en writes y reads, 4
  puntos de envio, guards viejos FUERA, rouge intacto, gcc
  -fsyntax-only Server.c+CharSelect.c+Devices.c con enet real cloneado,
  lint llaves/parens de los 5 .gml, espejo raiz identico, BUILD 1103
  ambos) + scripts/v81/sim_claims.sh 14/14 OK (first-wins, idempotente,
  taken, borrado manual libera SIN reiniciar, corruptos tolerados,
  rouge convive) + Devices.c intacto vs git.
- ENTREGABLE: download/v81_claims_sonic_kris_sally.zip (14 archivos +
  LEEME + CACHE + LEARNING). RECOMPILAR SERVER OBLIGATORIO (5 archivos
  C/H cambiaron) + recompilar el APK (BUILD_VER).

### 9.z6 v82 - SALLY CANON CYBER FORMS (V key) + shd_amy_cyber v3 (2026-11-25, base commit e0cb2b8d = the v81 claims)
- OWNER'S REQUEST: improve the cyber shader (amy_cyber), bring it to Sally,
  and give her 3 forms (normal / semi cyber / full cyber), each stronger
  than the last, switchable with the V skill ONLY when a Sally Canon and an
  Amy Canon are both in the match. Semi = 35% damage resistance; full = 60%
  damage reduction + 70% shield effectiveness + bigger attack hitbox.
- INTERPRETATION (never confirmed by the owner -> every number is a macro):
  "Sally C" = Sally Canon, "amy canon" = Amy Canon; V cycles
  NORMAL -> SEMI -> FULL -> NORMAL with no cooldown; SEMI = damage x0.65,
  shield hold 45%, kick reach x1.45; FULL = damage x0.40, shield hold 70%,
  kick reach x1.70. "45% more effective" was read as SHIELD effectiveness;
  the default SALLY_CYBER_SHIELD_MODE 0 = chance that the bubble shield
  HOLDS the hit instead of breaking (MODE 1 = the shield lasts longer,
  MODE 2 = both). "Hitbox" = the reach of her kicks, i.e. the stun pad the
  VICTIM's client adds around the attacker (obj_player_puppet/Step_0.gml),
  not her hurtbox.
- DELIVERABLE: download/v82_sally_cyber_forms.zip = 15 code files + CACHE.md
  + LEARNING.md + worklog.md + LEEME_V82_SALLY_CYBER_FORMS.txt +
  PREVIEW_V82.png + check_v82.py + sim_v82.py + tools_v82/ (generators).
  Client only: NO server file, NO BUILD_VER bump (still 1103 from v81), no
  .yyp/.yy touched. It needs the v81 applied first (same base commit).
- CORE (scripts/scr_amy_cyber/scr_amy_cyber.gml, fully rewritten as v3):
  the cyber look has 3 LEVELS in tables [off, level 1, level 2]
  (AMY_CYBER_SCAN / SPLIT / GLITCH / FLICKER / ALPHA / TINT / GLOW / HALO /
  HALO_SC / DISSOLVE / GRID / STREAM) and AMY_CYBER_CHAR_LEVELS says which
  level each character of AMY_CYBER_CHARS uses (Amy Canon = 1 = the OLD
  look values, plus the new layers). API:
    scr_amy_cyber_is(ch)                     character carries the effect
    scr_amy_cyber_level(ch)                  0 = off, 1, 2
    scr_amy_cyber(char, palIn, palOut, spr, sub, lvl = -1, dx = 0, dy = 0,
                  xs = 1, ys = 1, rot = 0, flash = 0)    replaces scr_palette_swap
    scr_amy_cyber_halo(char, spr, sub, lvl = -1, dx, dy, xs, ys, rot, alpha = 1)
                                             outer glow (silhouette mode)
    scr_sally_cyber_form()                   local player's form (0 if N/A)
    scr_sally_cyber_resist_mul(form)         1 / 0.65 / 0.40
    scr_sally_cyber_shield_eff(form)         0 / 0.45 / 0.70
    scr_sally_cyber_hitbox_mul(form, demonized = false)    1 / 1.45 / 1.70
    scr_sally_cyber_shield_duration_mul(form)   1 / (1 + eff) per SHIELD_MODE
    scr_sally_cyber_shield_hold(form)        true = the shield holds the hit
    scr_sally_cyber_amy_present()            living, non-esbirro Amy Canon
  Every uniform handle comes from scr_amy_cyber_u() and is set only when
  >= 0; anything missing falls back to scr_palette_swap (the v2
  anti-crash armor is kept).
- SHADER v3 (shaders/shd_amy_cyber/): the .fsh keeps the palette swap +
  glitch bands + RGB split + scanlines + sweep + sparks + flicker and adds
  a rim light on the body edge (mix + an additive boost so it reads as
  neon), a feet dissolve in 2x2 px blocks (anchored to the lower 45% of
  the sprite BBOX: these sprites carry a transparent margin under the
  feet), a holographic grid, rising data lines, and a SILHOUETTE mode
  (uSolid = 1) used by scr_amy_cyber_halo. The .vsh passes v_vLocal (0..1
  inside the sprite box, un-rotated around uPivot with uRot), valid only
  when uRectOK = 1. uRectOK is declared in BOTH stages on purpose (each
  stage is compiled alone, and the .fsh reads it).
- HOOKS. The logic hooks (special, hurt, HUD) are gated with
  global.character == CHARACTER_SALLY_CANON because scr_sally_special is ALSO
  the specialFunc of vanilla Sally (she has no cyberForm). The puppet and
  draw hooks are gated by the value itself: cyberForm = 0 and level 0 mean
  "multiply by 1 / plain palette swap".
  objects/obj_sally_canon/Create_0.gml    cyberForm = 0; cyberFlash = 0;
  scripts/scr_sally_special/scr_sally_special.gml
        V block: allowed when (Amy present, or _NEED_AMY_CANON false) and
        revivalTimes < 2, alive and fase2State == SALLY_CANON_F2_OFF;
        blocked while shocked, hurt, attacking, sliding, hiding, charging
        the spindash, red ring or zip-line; auto-drop to NORMAL when the
        condition breaks; the shield activation uses the duration multiplier.
  scripts/scr_player_hurt/scr_player_hurt.gml
        (1) at the TOP of the victim pipeline: damage = max(1, round(damage
        * resist_mul)) -> rings, stats, knockback and i-frames all see the
        reduced damage; (2) inside the bubble-shield branch: when
        shield_hold(form) the hit does nothing, hurttime >= 48 frames,
        shieldTimer >= 30 frames, plays snd_parry and returns.
  objects/obj_player_puppet/Create_0.gml + Step_0.gml
        cyberForm = 0 for every puppet; _scKickPad and _f2pad (the phase-2
        TP) are multiplied by hitbox_mul(cyberForm, revivalTimes >= 2).
  objects/obj_netclient/Step_2.gml (sender) and
  scripts/net_udpprocess/net_udpprocess.gml (reader): see NETWORK.
  objects/obj_player_puppet/Draw_0.gml, objects/obj_sally_canon/Draw_0.gml,
  objects/obj_amy_canon/Draw_0.gml: scr_amy_cyber_halo BEFORE the body,
  then scr_amy_cyber in place of scr_palette_swap (still falls back to
  scr_palette_swap when the script does not exist).
  objects/obj_sally_canon/Draw_64.gml     form label (SEMI CYBER / CYBER).
  objects/obj_playerui/Draw_64.gml        V icon in the HUD row under the
        others: drawKeyIcon(spr_gui_sallyshield, ..., 19, global.KeyV, 10,
        276 - _ico, ...); grey = not available, white = NORMAL, cyan = SEMI,
        light cyan = FULL, full white during the switch flash.
- NETWORK (zero server changes): the form travels as the LAST 3 bytes of
  CLIENT_PLAYER_DATA (UDP) and only for Sally Canon: [201, 171, form 0..2]
  (SALLY_CYBER_NET_TAG_A / _B). The server relays everything after the
  bitflags without looking (states/Game.c: while packet->pos < packet->len,
  not touched by v81). The reader does these 3 reads LAST in the packet
  case and accepts the form only when both tags match: the receive buffer
  is FIXED (256 bytes) and is filled by the disnet extension, so a shorter
  (old client) packet leaves stale bytes there, not -1. Old clients never
  read the tail. BUILD_VER stays 1103: an APK with and one without v82 can
  share a server.
- TUNING: every #macro of scr_amy_cyber.gml (SALLY_CYBER_* and the
  AMY_CYBER_* level tables) is copied verbatim into the LEEME. The six
  requested numbers are SALLY_CYBER_SEMI_RESIST / _SEMI_SHIELD_EFF /
  _SEMI_HITBOX_MUL / _FULL_RESIST / _FULL_SHIELD_EFF / _FULL_HITBOX_MUL.
  AMY_CYBER_ENABLED false turns the shader off for everyone.
- ANTI-CHEAT (rule 7): the server interprets no new attack, state or packet
  type -> NO new whitelist exception. Known hole: the form is client state,
  so an edited client could claim form 2 with no Amy Canon around and get
  the reduction. It rides on the SAME trust level the whole damage system
  already has (the victim's client computes its own damage). Proper fix
  (NOT done: the server cannot be compiled here): validate the form byte in
  states/Game.c while relaying, or compute the resistance server side.
- VERIFICATION: check_v82.py = RESULTADO: 124 OK / 0 BAD; sim_v82.py = RESULTADO: 55 OK / 0 BAD (the numbers come
  from the REAL macros: damage 10 -> 6/4, 20 -> 13/8, 50 -> 32/20; kick pad
  for a 42 px bbox 11 -> 16 -> 19; the REAL .vsh/.fsh compiled in WebGL1
  with the GameMaker preamble on 2 real idle frames x 11 renders: dissolve
  only in the lower 45% of the body at 0/37/90 degrees and mirrored, rim
  brighter, glow = scaled silhouette that sticks out of the body, nothing
  drawn outside the sprite + glitch margin); the generators rebuild all 15
  files from the HEAD blobs byte-for-byte (RESULTADO E2E: TODO OK (34 comprobaciones)). NOT verified: the
  GameMaker compile and a real match (no GameMaker, no server here).
- KNOWN LIMITS: (1) an APK without v82 never sends a form (its Sally Canon
  is NORMAL for everyone, which is the truth); (2) the glitch bands shift
  the UV inside the whole texture page, so a band near a sprite edge can
  show bits of the neighbouring sprite (pre-existing behaviour of the
  original shader; level 2 shifts more); (3) no cooldown on V; (4) the
  esbirro (2+ falls) never uses the forms; (5) the look was judged only
  through a WebGL harness + a vision model, never in game.


## v83 - Vanilla robustness + Amy Canon skill/GUI fixes + server anti-cheat (2026-11-26, base commit 2db92702)

Scope: 9 client GML files + 1 server C file. No `.yy` / `.yyp` touched, no new asset, no new
script, no new packet, BUILD_VER unchanged (1103): a v83 client and a v82 client can play together.
Tools of this version: `check_v83.py` (repo root, re-runnable: `python check_v83.py .`),
and in the agent toolbox `patch_v83.py` (byte-exact patcher with anchor assertions),
`net_snd_index.py` (REAL net-sound indices), `count_anims.py` (animation table lengths).

### Scanner - every file touched in v83: what it does, what it connects to, what changed

| File | What it does | Connects to | v83 change |
|---|---|---|---|
| `scripts/net_udpprocess/net_udpprocess.gml` | Reads every UDP packet and applies it to the puppet (`CLIENT_PLAYER_DATA`: position, bitflags, per-character extras) | sender `objects/obj_netclient/Step_2.gml` L98-118 (sets `PLAYER_POWERBOOST` for Sonic / Vanilla / Metal / Blaze); consumer `objects/obj_player_puppet/Step_0.gml` L124-146 (`if(powerBoost)` ghost trail) | the `powerBoost` bit is now applied for `CHARACTER_VANILLA` too (it was Sonic only, so a remote Vanilla's float-run trail never drew) |
| `scripts/scr_chocola/scr_chocola.gml` | Vanilla's pet Chocola: macros, `scr_chocola_get()`, V2 (V key + automatic close attack), net events, stun signal | `objects/obj_chocola/*`, `scripts/scr_player_hurt/scr_player_hurt.gml` (block), `scripts/net_state_game/net_state_game.gml` L3138-3211 | new macro `CHOCOLA_TARGET_LOST_FRAMES 60`; new function `scr_chocola_target_lost()` appended at the end |
| `objects/obj_chocola/Create_0.gml` | Chocola instance variables (`mode`, `homeInst`, `targetInst`, timers) | `objects/obj_chocola/Step_0.gml` | new variable `targetLostTimer` |
| `objects/obj_chocola/Step_0.gml` | Chocola behaviour per mode: FOLLOW / HUNT / RETURN / GO_CREAM / GUARD / ATTACK_PAUSE | `scr_chocola.gml` | GO_CREAM and GUARD now also abort when `scr_chocola_target_lost()` (target puppet inactive for 60 frames) |
| `scripts/scr_player_hurt/scr_player_hurt.gml` | Damage pipeline, instakill, weak mark (`scr_weak_mark_hit`: puts every recharge on cooldown) | all survivor objects | weak mark: Amy Canon also extends `hammerThrowTimer`; Vanilla also extends `chocolaCd` |
| `scripts/scr_amy_canon_bubble/scr_amy_canon_bubble.gml` | Amy Canon kidnap bubble: capture progress and liberation by contact | `objects/obj_amy_canon/Step_0.gml`, `scr_player_instakill` | the liberator check skips `isInactive` puppets |
| `objects/obj_amy_canon/Draw_76.gml` | Amy Canon sprite selection by `state` | `scripts/scr_survivors/scr_survivors.gml` tables (26 entries per table), `objects/obj_player_puppet/Draw_72.gml` | bounds guard before `arr[? CHARACTER_AMY_CANON][state]` |
| `objects/obj_playerui/Draw_64.gml` | The HUD: one key icon per ability per character (rows 222 / 240 / 258, `_ico = 216`), `drawKeyIcon` L76-119 | `scr_esbirro_hud`, `scr_chocola_get`, `scr_text_spr`, `scr_controls_keycode_to_key` | Amy Canon icon 3 (C) shows the hammer-throw recharge and goes white in the air; Vanilla gets icon 4 (V / Chocola) |
| `scripts/scr_parry/scr_parry.gml` | Parry of Sonic / Amy Canon / Kris: negate, late signal, ally cover | receiver branch `snd_parry` of `scripts/net_state_game/net_state_game.gml` | the two `net_sound_emit_at(Perfect_Parry, ...)` send `snd_parry` instead |
| `betterserver-oss/disasterserver/states/Game.c` | Server game state: every `CLIENT_*` handler (real file; `disasterserver/*.c` at the root of `betterserver-oss/` are stale duplicates that do not compile) | `include/Player.h` flags, `include/Server.h` cooldowns, client `scripts/net_sounds/net_sounds.gml` | `CLIENT_SOUND_EMIT`: targeted stun signals validated (`game_is_stun_signal` + `game_stun_signal_ok`, defined right above the TCP handler); `CLIENT_CREAM_SPAWN_RINGS`: ring type byte validated against the player's real state |

### Quick index (verified in v83) - where things are

- HUD icon rows: `objects/obj_playerui/Draw_64.gml`; art column starts at x = 370, the key letter is
  drawn by `scr_text_spr` right after the art. The C row (y = 258) is shared: second icon at +44.
- Net sound signals: list in `scripts/net_sounds/net_sounds.gml` (126 entries), emitters
  `net_sound_emit` (broadcast) / `net_sound_emit_at` (targeted), receiver
  `scripts/net_state_game/net_state_game.gml` L3061-3234. REAL index of a signal = its position in
  the array (`net_snd_index.py`); the inline `// N` comments there are off by one.
- Puppets: never destroyed on disconnect; `isInactive` = no data for 1 s (`Alarm_1`). Any read of a
  puppet-only variable through another instance needs `variable_instance_exists` first.
- Server flags: `PLAYER_DEMONIZED` (esbirro), `PLAYER_NEGATIZED` (nega conversion of Jinna, always
  together with demonized), `PLAYER_DEAD`, `PLAYER_ESCAPED`; cleared by Vanilla's rescue and by
  `CLIENT_JINNA_MINION_DOWN`.
- Ring type byte (`CLIENT_CREAM_SPAWN_RINGS`): Vanilla 0 normal / 1 esbirro / 2 nega; Cream 1 when
  `revivalTimes >= 2`; Rouge and Amy Canon 0.

### Known gaps reported in v83 but NOT fixed (out of scope - candidates for a next version)

- Metal (`metalDashing`) and Blaze (`burning`) send `PLAYER_POWERBOOST` and have the same dead receiver
  path Vanilla had (the receiver now applies the bit to Sonic and Vanilla only).
- `net_state_game.gml` L3200-3211: the Chocola event branches do not check the `character` of the
  puppet that emitted them.
- Cosmetic: stale `// N` comments in `net_sounds.gml`; Amy Canon comment/macro mismatches (bubble HP
  100 vs "40", dash recharge 10 s vs "15"); duplicate `deadTimer` in `obj_amy_canon/Create_0.gml`.
- No server rate limit on Amy Canon's two stun signals (the server cannot see the throw).


## v84 - Chocola from frame 0 (Vanilla) + Amelia auras QoL/shields + server anti-cheat (2026-11-26, base commit b3ab984d)

Owner's request (verbatim intent): "me gusta como pusiste de icono animado a chocola...
Quiero que hagas que ya vanilla posea a chocola desde el principio (aun podra usar su modo
paciencia pero claro ya con chocola suelta solo hara lo del gesto de paciencia unicamente.
Y Qol y mejoras al sistema de deteccion de auras de Amelia y mejora general Y blindaje de
seguridad para evitar crasheos."  The v83 animated Chocola HUD icon is untouched and keeps working.
Scope: 12 client GML files + 1 server header + 1 server state file. No `.yy` / `.yyp` touched,
no new asset/script/packet; BUILD_VERSION unchanged (1102): a v84 client and a v83 client can
play on the same server (the server must be RECOMPILED, see below — memory layout only).
Tools: `patch_v84.py` (byte-exact atomic patcher), `check_v84.py` (repo root, re-runnable:
`python check_v84.py .` — 141 checks + real gcc of Game.c vs the git HEAD baseline).

### Scanner - every file touched in v84: what it does, what it connects to, what changed

| File | What it does | Connects to | v84 change |
|---|---|---|---|
| `scripts/scr_chocola/scr_chocola.gml` | Vanilla's pet Chocola: macros, helpers, V2 step (V key, auto close attack), net events, stun signal | `objects/obj_chocola/*`, `scr_player_hurt` (block), `net_state_game` L3200+ | PACIENCIA IS NOW THE GESTURE ONLY: the `pacienciaState == 1` block no longer launches the big hunt (no `snd_mermer` emit, no clock freeze, no exe stun); it just ticks its 5 s and hands over to the exhausted phase as before. Headers updated. Macros `VANILLA_PACIENCIA_CHOCOLA_AT` etc. kept for docs/compat |
| `objects/obj_vanilla/Create_0.gml` | Vanilla instance variables + sensors/indicators creation | `obj_spawnpoint/Create_0` (creates the player), `scr_chocola` | CHOCOLA IS BORN WITH VANILLA: `if(!instance_exists(obj_chocola)) instance_create_depth(x, y - 10, 0, obj_chocola);` at the end of Create (guarded/idempotent) |
| `objects/obj_chocola/Create_0.gml` | Chocola instance variables | `obj_chocola/Step_0` | header comment rewritten (born from the start, self-heal contract); fixed the stale `huntSmall` comment (stun is 2.5 s exe / 3.5 s minion, not 1.5 s) |
| `scripts/net_udpprocess/net_udpprocess.gml` | Applies every UDP `CLIENT_PLAYER_DATA` to the matching puppet | `obj_netclient` (sender), `obj_player_puppet` | (1) REMOTE BIRTH OF CHOCOLA: inside the puppet-data handler, after position is applied, `if(character == CHARACTER_VANILLA && !instance_exists(obj_chocola)) instance_create_depth(x, y - 10, 0, obj_chocola);` — first data packet of the Vanilla puppet creates her at the live position, and RE-creates her after a silence (self-heal). (2) powerBoost bit now applied for `CHARACTER_METAL` and `CHARACTER_BLAZE` too (their remote ghost trail was dead code — the gap v83 reported) |
| `scripts/net_state_game/net_state_game.gml` | TCP game-state packets; the `CLIENT_SOUND_EMIT` receiver branch (sound + Chocola events) | `net_sounds`, `scr_chocola_net_event` | the 5 Chocola event branches now gate on the EMITTER puppet's `character`: mermer/ready/npteleport = Vanilla, achivement = Cream, dive = Vanilla or Cream (the creamring SUPPORT gate was already there). A same sound emitted by another character no longer fires Chocola events (the sound itself still plays) |
| `scripts/scr_amelia_special/scr_amelia_special.gml` | Amelia's kit macros + `scr_amelia_special()` (banana/trampoline/trap/spindash) | `obj_amelia*` | 8 new aura macros: `AMELIA_AURA_MAX 16`, `AMELIA_AURA_FLASH (60*0.45)`, `AMELIA_AURA_EDGE 16`, `AMELIA_AURA_EDGE_FADE 0.12`, `AMELIA_AURA_POINTER 11`, `AMELIA_AURA_POINTER_W 3.5`, `AMELIA_AURA_COLD_COLOR`, `AMELIA_AURA_COLD_CORE` |
| `objects/obj_amelia/Create_0.gml` | Amelia instance vars + sensor/indicator creation | `obj_amelia_auras`, `obj_amelia_indicators` | passes `auraOwner = id` to the auras object (lifecycle shield) |
| `objects/obj_amelia_auras/Create_0.gml` | Aura state arrays (FULL REWRITE) | `obj_amelia/Create_0` | `auraOwner`, `auraCold`, `auraId`, `auraFlash`; all 9 arrays sized by `AMELIA_AURA_MAX` |
| `objects/obj_amelia_auras/Step_0.gml` | Per-frame heat sensor: EXE-side entities inside 350 px (FULL REWRITE) | `obj_player_puppet`, `obj_exeller_clone`, `global.player` | owner lifecycle guard; guarded `revivalTimes` read; TWO PASSES over the puppets (the real EXE first, so the 16-slot cap can never evict it); `variable_instance_exists` guards on every puppet read; cold detection (`EXE_SHOCKED`/`EXE_LOST` for the exe, `DEAD` for demonized minions); entry-flash bookkeeping; stale-slot cleanup |
| `objects/obj_amelia_auras/Draw_64.gml` | Draw GUI of the auras, additive blend (FULL REWRITE) | `obj_camera`, `global.player`, macros | camera guard; GUI bounds via `display_get_gui_width/height` (resolution-safe); smoothstep fade at the reach edge (no more pop in/out); cold auras (blue, no pulse); entry flash; OFF-SCREEN auras get a small triangle marker clamped to the screen edge pointing at them (they were simply invisible before); alpha/colour/blend always restored |
| `objects/obj_amelia_indicators/Draw_64.gml` | Draw GUI of Amelia's exit arrow | `obj_camera` | camera guard (same shield as the auras) |
| `betterserver-oss/include/Server.h` | Server types, peer cooldown slots | `states/Game.c` | `PLAYER_COOLCOUNT` 15 -> 17 (memory layout only, NO protocol change) + `CHOCOLA_HUNT_STUN 15` / `CHOCOLA_DIVE_STUN 16` |
| `betterserver-oss/disasterserver/states/Game.c` | Server game state, every `CLIENT_*` handler | `include/Server.h`, client `net_sounds.gml` | `game_stun_signal_ok`: 109 (Chocola big hunt) only from `CH_VANILLA`; 110 (mini-embestida) only from `CH_VANILLA` or `CH_CREAM`. `CLIENT_SOUND_EMIT`: rate limit for Vanilla's 109/110 (10 s / 2 s via `plr_cooldowns`) — a healthy v84 client shares `chocolaCd = 2.5 s` so 2 s never clips it; Cream (guard duty) has no client cooldown so no cap for her. Comment updated (Amy Canon / parry keep NO rate limit) |

### Quick index (verified in v84) - where things are

- CHOCOLA BIRTH (the v84 map): local Vanilla -> end of `objects/obj_vanilla/Create_0.gml`;
  remote Vanilla -> `net_udpprocess.gml` `CLIENT_PLAYER_DATA` (after position is applied);
  legacy paths that can still create her: `scr_chocola_net_event` HUNT / HUNT_SMALL (v83 clients).
  Death: `obj_chocola/Step_0` self-destructs when `scr_chocola_find_home()` is noone;
  the net_udpprocess guard re-creates her when data returns -> the passive self-heals.
- Paciencia (1st knockdown): 300 frames gesture (immune, still) -> 60 frames exhausted -> heal.
  No hunt, no clock freeze. `pacienciaUsed` (once per round) and the hurt-entry in
  `scr_player_hurt` are unchanged.
- Auras (Amelia, `obj_amelia_auras`): sensor in Step (2 passes + clones), draw in Draw_64;
  cold = exe `EXE_SHOCKED`(16)/`EXE_LOST`(18) or minion `DEAD`(6) — numerically EXE_LOST
  equals VANILLA_PACIENCIA(18) but the branch is chosen by `auraExe`, never by the number.
- Server cooldown slots 15/16: `CHOCOLA_HUNT_STUN` / `CHOCOLA_DIVE_STUN` in `include/Server.h`,
  ticked by the generic loop in `game_player_tick`, zeroed by game_init's memset (all automatic).
- Net sound indices (REAL, counted): mermer 108, nono 109, vasebreak 110, ready 111,
  npteleport 112, achivement 113, chocola_dive 114. Emitters of the Chocola signals:
  only `scr_chocola.gml` + `obj_chocola/Step_0.gml` (verified again in v84).

### v83 gaps CLOSED by v84

- `net_state_game.gml` Chocola event branches without an emitter-character check -> gated.
- METAL / BLAZE dead `powerBoost` receiver path (remote ghost trail) -> applied.

### Known gaps reported in v84 but NOT fixed (out of scope)

- Cream's GUARD attack (chocola_dive + targeted vasebreak) still has no client-side cooldown;
  the server has no cap for her either (documented in Game.c: any fixed cap could clip a
  legit double-block window).
- Amy Canon's two stun signals (0/1) keep no server rate limit (by design, see v83).
- Pre-existing, untouched: `BUILD_VERSION` is 1102 while its own comment says "v81: 1102 -> 1103"
  (do NOT "fix" it: the server rejects clients with a different build); the stale `// N`
  comments in `net_sounds.gml`; `obj_netclient` still sends `PLAYER_POWERBOOST` for
  Sally Canon's duelist phase (intentional, read as `duelista`).


## v85 - Sally Canon ground kick available from PHASE 1 (2026-11-26, base commit b3ab984d)

Owner's request (verbatim intent): "ahora la patada de sally ahora (la de la face 2) podra
usarse en la 1 face usea la patada en el suelo."  The PHASE-2 (duelista) GROUND KICK — state
22, `spr_sally_fase2_attack_canon`, 2 kicks -> 2 hitboxes with the exe TP — is now usable in
PHASE 1 too (tecla X on the ground from the start of the round). Sally VANILLA keeps the
air-only kick; the duelista phase still unlocks spindash / rolling / group shield / evade
passive / bigger AIR kick pad (+50% vs +25%).
Scope: 5 client GML files, ONE functional line (drop `duelista` from the launch gate) plus
comment updates so this cache stays truthful. No `.yy` / `.yyp` touched, no new asset,
script, packet, state, sound or macro; no server file touched (no recompile needed beyond
whatever v84 required). BUILD_VERSION untouched (1102). A v85 client and older clients are
protocol-identical: the only change is WHEN Sally may use an ability that already existed.
Tools: `patch_v85.py` (byte-exact atomic patcher), `check_v85.py` (repo root, re-runnable:
`python check_v85.py . [--allow-v84]` — 59 checks).

### Scanner - every file touched in v85: what it does, what it connects to, what changed

| File | What it does | Connects to | v85 change |
|---|---|---|---|
| `scripts/scr_sally_special/scr_sally_special.gml` | Sally kit input (both Sallys): X kick, C shield, slide, spindash (duelist), cyber forms | `obj_sally` / `obj_sally_canon` Step, `scr_player_hurt`, `obj_player_puppet` (victim side) | THE functional change: the ground-kick branch of the X key no longer requires `duelista` — only `CHARACTER_SALLY_CANON` + the usual safety conditions (not sliding / spin-charging / hiding / hurt / dead / shocked / zipline / red ring / `attackTimer <= 0`). Header + block comments updated |
| `scripts/scr_sally_canon_fase2/scr_sally_canon_fase2.gml` | Sally Canon 4-part knockdown mode + all its macros + the duelista unlock at pt4 | `scr_player_instakill` (entry), `obj_sally_canon/Step_0`, puppet state sync | comments only: the duelista unlock list no longer counts the ground kick; hitbox macro comment says the +30% ground pad applies in ANY phase since v85; `duelista = true / canSpin / canSpinDash` at pt4 end untouched |
| `objects/obj_player_puppet/Step_0.gml` | Per-frame puppet logic incl. the VICTIM side of the ground kick (trust model: the exe's client applies the 2 hits, the TP and the 3 s stun to itself when it sees Sally's puppet in state 22) | `net_udpprocess` (state byte + image_index), `CLIENT_PLAYER_HURT` / `CLIENT_STATS_REPORT` | comments only: the kick effect block was ALREADY phase-blind (keyed on `state == SALLY_CANON_F2_ATTACK` alone) — comments now say so explicitly |
| `objects/obj_sally_canon/Draw_76.gml` | State -> sprite / image_speed selection for Sally Canon | `scr_survivors` anim tables | comment only: the state-22 case clears `groundKick` at anim end (unchanged) and is no longer described as duelista-only |
| `objects/obj_sally_canon/Step_2.gml` | State machine priorities (fase 2 > dead > hurt > spindash charge > slide > ATTACK...) | `obj_sally_canon/Step_0`, Draw_76 | comment only: `state = groundKick ? 22 : 14` is chosen by the `groundKick` flag, which phase 1 can now set |

### Quick index (verified in v85) - the ground kick, end to end

- LAUNCH (only gate that existed): `scr_sally_special` X-key `else if` branch — was
  `CHARACTER_SALLY_CANON && duelista && [safety]`, now `CHARACTER_SALLY_CANON && [safety]`.
  Sets `isAttacking = true; groundKick = true; attackTimer = 15 s (4 s esbirro)` and
  broadcasts `snd_dash` (same as the air kick, same as always).
- LOCAL state: `obj_sally_canon/Step_2` `state = groundKick ? SALLY_CANON_F2_ATTACK(22) :
  SALLY_ATTACK(14)`; anim `spr_sally_fase2_attack_canon` (11 frames) in BOTH anim tables
  (`scr_survivors` L292 player + L812 puppet). Draw_76 ends it at the last frame.
- REMOTE/victim: state 22 + image_index travel in `CLIENT_PLAYER_DATA`; the exe's client
  runs the 2 windows (`f2atkHit1` frames 0-6, `f2atkHit2` frames 7+), the TP of the exe to
  the front of Sally, the 3 s self-stun, `CLIENT_PLAYER_HURT` + `CLIENT_STATS_REPORT`,
  mercoin bonus + `scr_exe_stunsound` — ALL of it keyed on the state only, so phase 1
  worked on the victim side without a single change there.
- HUD: `obj_playerui/Draw_64` X icon = `attackTimer` recharge (`spr_gui_sallyattack`,
  15 s / 7.5 s debilitada) — phase-agnostic, nothing to change.
- Anti-cheat (rule 7): NO new packets, states, sounds or server rules. The `duelista` flag
  was always client-claimed (the PLAYER_POWERBOOST bit), so a hacked Sally could already
  send state 22 whenever it wanted — the gate was progression, not protection. Nothing to
  add as an exception; the v84 server rules are unaffected.

### Packaging note (important for future versions)

origin/main was still b3ab984d when v85 was built (the v84 zip had not been pushed yet),
so v85 was built ON TOP of the locally re-applied v84: the zip carries only the 5 v85 code
files (zero overlap with v84's 13), but CACHE.md / LEARNING.md / worklog.md carry BOTH the
v84 and v85 entries. Apply order: v84 first, then v85 (see LEEME). The code files apply in
either order (verified by roundtrip B: clean b3ab984d + v85 zip only).


## v86 - Sally Canon: unified kick hitbox (any phase) + the EXIT arrow (2026-11-26, base commit b3ab984d)

Owner's request (verbatim intent): "la hitbox aumentada tambien aplica para la fase 1. ella poseera la flecha
que tiene amy canon para saber donde esta la salida."  Two changes:
1. The ENLARGED kick hitbox now applies in PHASE 1 as well: the AIR kick pad goes from +25% (phase 1) /
   +50% (duelista) to +50% in ANY phase; the GROUND kick keeps its +30% in any phase (that part was
   phase-blind since v85). Macros renamed to not lie: `SALLY_CANON_KICK_PCT_GROUND` (0.30) and
   `SALLY_CANON_KICK_PCT_AIR` (0.50); `SALLY_CANON_KICK_PCT_F1` deleted (zero references left). The v82
   cyber-form multiplier still applies on top (and the esbirro still gets no cyber bonus).
2. EXIT RADAR for Sally Canon: the GREEN arrow Amy Canon has (`spr_sindicator2` pointing to the nearest
   `obj_bigring`), implemented INLINE in her Draw GUI event exactly like Rouge's v25 "RADAR DE LA SALIDA"
   — no new object, no .yy, no packets, no server: pure local client info, only her screen. The RED exe
   arrow is NOT included (stays Amy Canon / vanilla exclusive, like Rouge's request back then).
Scope: 3 client GML files. No `.yy`/`.yyp`, no new asset/script/packet/state/sound; no server file; no
recompile. Protocol-identical for old clients. Tools: `patch_v86.py` (byte-exact, atomic, per-file
idempotent), `check_v86.py` (repo root, re-runnable: `python check_v86.py . [--allow-prev]` — 45 checks).
APPLY ORDER: v84 -> v85 -> v86 (two of the three v86 files already carry v85 edits; they are NOT
independent this time).

### Scanner - every file touched in v86: what it does, what it connects to, what changed

| File | What it does | Connects to | v86 change |
|---|---|---|---|
| `objects/obj_sally_canon/Draw_64.gml` | Her Draw GUI event: HP bar + (v82) cyber-form name | `obj_camera`, HP/rings HUD | APPENDED the v86 exit radar: guard `hp > 0 && revivalTimes < 2 && instance_exists(obj_bigring)`, `instance_nearest` ring, `spr_sindicator2` drawn at her body rotated with `point_direction` — 1:1 with Rouge's radar block (tabs, banner comment, same anchor formula). File ends `}` without trailing newline (owner's convention kept) |
| `scripts/scr_sally_canon_fase2/scr_sally_canon_fase2.gml` | Sally Canon knockdown mode + ALL her macros (states 18-23, kick windows, pads) | `obj_sally_canon`, `obj_player_puppet` | macros renamed + `SALLY_CANON_KICK_PCT_F1` deleted; comments now say both pads apply in ANY phase since v86; everything else (windows 0-6/7+, TP factor, duelista unlock) untouched |
| `objects/obj_player_puppet/Step_0.gml` | Victim-side trust model: applies the kick pads/effects, squash, shield poses | `net_udpprocess` (state byte), `scr_sally_cyber_hitbox_mul` | the `_scKickPad` computation lost its `duelista ? :` ternary: state 22 -> GROUND 0.30, state 14 -> AIR 0.50, any phase; the `_f2pad` (TP) line uses the renamed GROUND macro; comments updated |

### Quick index (verified in v86)

- Pads: `% of bbox width` pattern (like `_sonicPad`/`_amyFuerzaPad`); ground 0.30 / air 0.50 in both
  phases (44-px bbox -> 14 px / 22 px); cyber semi x1.45 / full x1.70 on top; esbirro: plain pad.
- Radar: same sprite + anchoring + rotation as Rouge's v25 radar (verified line-by-line parity);
  green only; hidden while hp <= 0 (fase 2 pt1-3 with 0 hp) or dead; `revivalTimes < 2` is red-of-network
  safety (Sally Canon never demonizes — server patch like Amy Canon's).
- Anti-cheat (rule 7): zero network surface (no new packets/states/sounds; the radar is Draw-GUI-only
  local info, the pads run on the victim's client keyed on state). Nothing to add server-side.
- PRECEDENTS untouched: `obj_amycanon_indicators`, Rouge's radar, `obj_vanilla_indicators` (all read-only
  in the validator).

### Pending

None for v86. Possible future asks seen in the code: the RED exe arrow for Sally Canon (trivial: copy the
`exeVisible` half of `obj_amycanon_indicators` into the same Draw_64 block), group-shield HUD icons, etc.


## v87 - Amelia auras VISUAL rework: the layered heat signature (2026-11-26, base commit 752f5bd2)

Owner's request (verbatim intent): "QoL amelia rediseño de su sistema de auras.. (esto es solo
visual) . es decir rework visual."  A pure VISUAL redesign of the Auravision passive: the
sensing (Step_0) is BYTE-IDENTICAL, the arrays, the radius (350 px), the canon colours and
every v84 shield are untouched; only HOW the already-detected signature is painted changed.
New look, layer by layer (all names = macros AMELIA_AURA_* in scr_amelia_special):

  A. HEAT DOME     - 2 concentric filled circles (outer 0.05k at r + inner at 0.62r,
                     0.10k + 0.05*beat*k for the exe): a gradient without sprites/shaders.
  B. SONAR WAVES   - expanding outline rings born at 0.55r that die at r+RIPPLE_SPREAD:
                     3 for the real EXE (at 2x speed, like its heartbeat), 2 for minions and
                     clones; every signature is DESYNCHRONIZED with a stable per-entity
                     phase (auraId mod AMELIA_AURA_SEED 59) so nearby signatures never pulse
                     in unison; the COLD signature draws none (frozen).
  C. RETICLE       - main ring + tick marks via draw_line_width (1.5 px): 8 turning FORWARD
                     for the real EXE, 4 turning BACKWARDS for minions (who is who readable
                     at a glance, no counting), 6 FROZEN (static, base -45°) for the cold
                     signature (the ice does not turn).
  D. CORE          - only the real EXE keeps the hot center dot (8 px + beat, blue when cold).
  E. SILHOUETTE    - the through-walls heat ghost: the EXE now draws in 2 layers (halo
                     0.22k + hot core 0.38k), minions/clones keep the single faint layer.
  F. ENTRY PING    - the v84 entry flash now also draws ONE expanding ring (4 -> 4+PING_R
                     px) fading as it grows: a contact is born small and bright.
  G. EDGE MARKER   - off-screen signatures: DOUBLE CHEVRON (back one dim in halo colour,
                     front one solid in core colour) pointing outwards from Amelia's own
                     screen position + the anchor ring + 1-3 PROXIMITY PIPS (22/27/32 px
                     back towards Amelia: more pips = closer; PIP_0 starts BEYOND the
                     chevron tail so pips and chevron never overlap); the EXE chevron is
                     scaled POINTER_EXE 1.4x (the fat one reads from across the screen).

Scope: 3 files. `Draw_64.gml` = full rewrite; `scr_amelia_special.gml` = +19 visual macros
(block right after the v84 one); `obj_amelia_auras/Create_0.gml` = comments only (no new
state: the 9 arrays + auraPulse still feed everything; auraId doubles as the wave seed).
No `.yy` / `.yyp`, no new asset / script / packet / state / sound; no server file; no
recompile. Protocol-identical (the passive was always client-local, zero packets).
Tools: `check_v87.py` (repo root, re-runnable: `python check_v87.py . [--roundtrip <zip>]`
— lexer + Step_0 byte-identical to HEAD + Create_0 code-identical (comments only) + a full
symbol table of every Draw_64 identifier + every v84 guard + numeric simulations of every
layer) and `sim_v87_mock.py` (renders `PREVIEW_V87_AURAS_MOCK.png`: a PIL mock that mirrors
the Draw_64 formulas 1:1 — NOT a game capture; it caught the pips/chevron overlap before
delivery, PIP_0 8 -> 22).

### Scanner - every file touched in v87: what it does, what it connects to, what changed

| File | What it does | Connects to | v87 change |
|---|---|---|---|
| `objects/obj_amelia_auras/Draw_64.gml` | Draw GUI of the auras, additive blend (bm_add), above the world = sees through walls | `obj_camera`, `global.player`, `obj_player_puppet` sprites, AMELIA_AURA_* macros | FULL VISUAL REWRITE: the 7 layers A-G above replace the v84 flat halo + ring + triangle marker. All v84 guards kept (camera, GUI bounds via display_get_gui_*, smoothstep reach fade, cold = blue/no pulse, entry flash, clamped alphas); deterministic (no random()); alpha/colour/blend always restored |
| `scripts/scr_amelia_special/scr_amelia_special.gml` | Amelia's kit macros + `scr_amelia_special()` | `obj_amelia*` | +19 visual macros for the layers (SEED / RIPPLES_* / RIPPLE_SPREAD / RIPPLE_A_* / TICKS_* / TICK_LEN* / RETICLE_SPD_* / PING_* / PIP_* / POINTER_EXE) with their tuning doc; the v84 + v2.12 macro blocks untouched |
| `objects/obj_amelia_auras/Create_0.gml` | Aura state arrays (9) + auraPulse + auraOwner | `obj_amelia/Create_0` (creator), Step_0 (writer), Draw_64 (reader) | comments only: v87 header notes that the layer drawing lives 100% in Draw_64 and auraId doubles as the stable wave seed; code byte-identical |

### Quick index (verified in v87) - the new layers

- Draw order per signature: dome (2 fills) -> sonar waves (2-3 rings) -> reticle ring ->
  ticks (4/6/8 rotating or frozen) -> exe core -> silhouette (1-2 layers, floor coords) ->
  entry ping. Off-screen: chevron back -> chevron front -> anchor ring -> pips.
- Wave clock: `wspd = AMELIA_AURA_PULSE_SPD / (pi*2)` (exe *= 2); phase = frac(auraPulse*wspd
  + w/_waves + (auraId mod 59)/59); radius = 0.55r + t*(r+12-0.55r); alpha = A*(1-t)^2.
- Reticle clock: base angle = auraPulse * SPD (exe +5.5, minion -3.5, cold fixed -45); tick i
  at base + 360/ticks*i, from r+2 to r+2+len along the radius (never inside the aro).
- Anti-cheat (rule 7): ZERO network surface (Draw-GUI-only, no net_/buffer_/socket strings,
  no new packets/states/sounds) — nothing to add as an exception; the v84 server rules are
  unaffected. Old/new clients are protocol-identical.
- PRECEDENTS untouched: Step_0 sensing (byte-identical), `obj_amelia_indicators` (exit
  arrow), the v84 macro values, powerBoost aura, Rouge's radar.

### Pending

None for v87. Tuning knobs if the owner wants a different feel are ALL macros: wave count
and spread (RIPPLES_*, RIPPLE_SPREAD), rotation speed and direction (RETICLE_SPD_*),
tick counts/length (TICKS_*, TICK_LEN*), ping size (PING_R), pips position (PIP_0/_STEP/_R)
and the exe chevron size (POINTER_EXE).


## v88 — HOTFIX: auras crash «DoMod :2: Malformed variable» (2026-11-27)

### What happened (user report, exact)

```
ERROR in action number 1
of Draw Event for object obj_amelia_auras:
DoMod :2: Malformed variable
 at gml_Object_obj_amelia_auras_Draw_64 (line 84) -         var _seed = (_eid mod AMELIA_AURA_SEED) / AMELIA_AURA_SEED;
```

The v87 line did the FIRST instance-id arithmetic of the whole project (`id mod 59`).
`AMELIA_AURA_SEED` is a `#macro ... 59` literal (compile-time), so the malformed operand
could only be `_eid` = `auraId[i]` = a stored `inst.id` / `cl.id`.

### Root cause (documented + empirical)

- Runtime 2023.8.0 release notes, "Assets And Data Structures Now Use Typed References":
  instances (and objects/sprites/ds/etc.) use **type-specific handles instead of integer
  indices**, `is_handle()` was added, and `..._exists()` functions tolerate any reference.
- This project is saved with `IDEVersion 2026.1.0.27` (see `.yyp` MetaData) -> the user's
  runtime is long past 2023.8, so `.id` is NOT a plain VM real.
- The VM's arithmetic ops (`DoAdd/DoMul/DoMod/...`) accept reals (strings only for
  concatenation); anything else falls to the default error branch -> «DoX :N: Malformed
  variable». Comparisons and dot-access are permissive (proven: the user's crash fired at
  line 84, meaning line 81's `_eid < 0` on a handle passed fine, and the whole Step_0
  sensor — which stores ids and calls `variable_instance_exists(inst.id, ...)` — completed
  that same frame).
- Therefore v87 worked in the sandbox's static analysis but crashed on the first signature
  drawn in the user's runtime. Nothing else in the system ever does arithmetic on an id,
  which is why nothing else broke.

### The v88 fix (1 file: `objects/obj_amelia_auras/Draw_64.gml`)

The per-signature phase is now computed WITHOUT arithmetic on the raw id, in tiers
(all produce a real in [0,1), same domain v87 used):

1. real id (old runtimes)  -> `_eid mod AMELIA_AURA_SEED` directly (v87 behavior).
2. int64 id                -> `real(_eid)` first, then mod.
3. handle (2023.8+)       -> the LEADING DIGITS of `string(_eid)` folded digit-by-digit
   mod 59 (same value as `id mod 59` for the runner's numeric printing; the loop BREAKS
   at the first non-digit so a variable dump like `{ x: ... }` can never leak changing
   values into the phase). If no leading digits -> tier 4.
4. anything else (undefined/string/noone/negative guard to 0; exotic types) -> phase by
   SLOT: `((i * 37) mod 59) / 59` — distinct for all 16 slots, so the v87 promise
   ("two signatures together never pulse in unison") survives every runtime with zero
   crash paths.

Guards use `is_undefined/is_string/is_real/is_int64/is_handle` (all present in the user's
runtime; `is_handle` needs 2023.8+, which the 2026.1 IDE guarantees). Look, macros, and
sensing are untouched: Step_0 and Create_0 are byte-identical to origin/main.

### NEW CODEBASE RULE (learned the hard way)

**Never use an instance id / object index / asset reference in ARITHMETIC (`+ - * / mod`)**.
They are typed handles since runtime 2023.8+ and the VM's Do* ops throw
«DoX :N: Malformed variable». SAFE patterns (all already used and proven in this repo):
comparisons (`==`, `!=`, `<`, `>`) against handles; dot access (`inst.x`);
passing ids as function arguments (`instance_exists`, `variable_instance_exists`,
`instance_find`); storing ids in variables/arrays; `with(...)`. If you need a numeric
seed from an id, fold the leading digits of `string(id)` (see the v88 `_seed` block) —
never the raw value.

### Scanner - v88 touched exactly one code file

| File | What it does | Connects to | v88 change |
|---|---|---|---|
| `objects/obj_amelia_auras/Draw_64.gml` | Draw GUI of the auras (v87 layered signature) | `obj_camera`, `global.player`, AMELIA_AURA_* macros | HOTFIX: the `_seed` block (old lines 76-84) is replaced by the tiered phase computation (real / int64 / handle-digits / slot fallback); header gets a v88 note. NOTHING else moved: all 7 layers, guards, restores and the rest of the event are byte-identical to v87. |

Tools: `check_v88.py` (repo root, re-runnable: `python check_v88.py .`) — 745 checks:
S1 structure of the patched Draw (balance, UTF-8 house chars, v88 block present, no TABs,
indent multiples of 8 inside the new block), S2 a VM model where every arithmetic op throws
on non-real operands (exactly like DoMod) run against 13 value classes (real ids, ids = 0
mod 59, int64, 5 handle string models, undefined, string, noone, negatives) + stability +
desync assertions, S3 equivalence with v87's intended `(id mod 59)/59` for reals/int64/
numeric handles and 16 distinct slot-fallback phases, S4 static safety (no unguarded `_eid`
arithmetic, every AMELIA_AURA_* macro used is defined and unique, IDEVersion >= 2023 in the
.yyp so `is_handle` compiles), S5 patch scope via git (only Draw_64.gml modified, no
.yyp/.yy, Step_0 diff vs origin/main empty).

### Pending

None for v88. If the owner ever reports all signatures pulsing in unison (fallback tier
active on their runtime), the leading-digits tier is not extracting digits from
`string(id)` — ask for the exact text of `show_debug_message(string(auraId[0]))` and adjust
the digit filter.

## v89 — FIX: Jinna + las lianas de Angel Island (HideAndSeek) — pose de agarre eterna y re-agarre bloqueado (2026-11-27)

### What happened (user report, verbatim)

«cuando se agarra de las lianas esas que te ayudan a pasar de lado a lado ella se queda en la
pose de agarre y no puede usar otra vez ese agarre otra vez» — con Jina, modo HideAndSeek
(`group: "HideAndSeek"` en scr_globals = `room_angelisland`, el mapa de las lianas AIZ).

### Root cause (verified against all 23 characters' Step_2)

- The "lianas" ARE the Angel Island ziplines: `obj_aiz_zipline` (draws `spr_aiz_liana`),
  with `zstart`/`zend` (`obj_aiz_zipline_start/end`) and `gid` pairing.
- Flag lifecycle: `_holdPlayer()` (Create_0.gml of the zipline, called from its Step_2,
  Step_0, Draw_72 AND Draw_76 while `hasPlayer`) sets `global.player.isZipline = true`.
  The zipline ONLY clears it itself when the player releases with JUMP (KeyA) or dies.
  When the ride ends NATURALLY (`progress -> 1`), the flag stays ON.
- Every character self-clears it on landing in their own Step_2:
  `if(isZipline) { if(isGrounded) isZipline = false; ... state = XXX_ZIPLINE; return; }`
  — automated sweep of the 23 `objects/obj_*/Step_2.gml`: 22 characters have it, Jinna was
  the ONLY one missing it. Her only handling was `else if(isZipline) state = JINNA_ZIPLINE;`
  at the very END of the else-if chain — reachable ONLY standing still ON THE GROUND.
- Symptom 1 («se queda en la pose de agarre»): after landing, whenever idle her machine
  fell into JINNA_ZIPLINE (slot 19 = `spr_jinna_zipline` — the vine-grab pose).
- Symptom 2 («no puede usar otra vez ese agarre»): the zipline re-grab guard
  `if(global.player.isZipline) return;` (added with CARRY v2 so a liana doesn't grab
  someone already traveling) refused her FOREVER.
- Half-implemented feature proof: slot 19 existed in `scr_exe.gml` (`spr_jinna_zipline`)
  AND `Draw_76` already had `case JINNA_ZIPLINE:` (image_speed=0, frame 0) — only the
  Step_2 block was missing.

### The v89 fix (1 file: `objects/obj_jinna/Step_2.gml`)

Standard family block inserted after `isAttacking` (same spot as template obj_metalamy),
Sonic's exact shape (`else return` — cleaner landing than metalamy's unconditional state):

```
if(isZipline)
{
        if(isGrounded)
                isZipline = false;
        else
        {
                state = JINNA_ZIPLINE;
                return;
        }
}
```

The old dead `else if(isZipline)` at the tail was REMOVED (unreachable after the fix;
a note marks its old spot). Bonus fixes that come free: while RIDING she now shows the
vine pose (before: FALL sprite), and the CARRY sees her hanging from the carrier like
every other character (`scr_carry` sets isZipline=true too — its `scr_carry_end` already
cleared it, so carry was never affected by the bug).

### Connections (who sets / who clears `isZipline` — the full map)

| File | Role | isZipline |
|---|---|---|
| `objects/obj_aiz_zipline/Create_0.gml` (`_holdPlayer`) | liana engine | SETS true while holding (from Step_2, Step_0, Draw_72, Draw_76) |
| `objects/obj_aiz_zipline/Step_2.gml` | liana logic | re-grab guard reads it; release-by-jump CLEARS it; natural end does NOT |
| `objects/obj_jinna/Step_2.gml` | Jinna's End Step state machine | v89: CLEARS on landing, sets JINNA_ZIPLINE in the air |
| other 22 `objects/obj_*/Step_2.gml` | each character | already clear it on landing (family invariant) |
| `scripts/scr_carry/scr_carry.gml` | hanging from flying Tails/Cream | SETS true on grab, CLEARS in scr_carry_end |
| `objects/obj_jinna/Draw_76.gml` | sprite resolution (`player_exesanims[? EXE_JINNA][state]`) | case JINNA_ZIPLINE: image_speed=0 |
| `objects/obj_player_puppet/Draw_72.gml` | other clients render her | `arr[? exeCharacter][state]` — slot 19 = spr_jinna_zipline, in bounds (22 slots) |

Jinna's zipline switch case: none needed — `global.character == CHARACTER_EXE` (0) when
playing her, and the liana's switch already has `case CHARACTER_EXE` (y+22). State travels
as `buffer_u8` (19 fits). Anti-cheat: zero new surface (no packets/speed/teleport changes;
state 19 is the same slot Metalamy has always used).

Tools: `check_v89.py` (repo root, re-runnable: `python check_v89.py .`) — 391 checks in
5 suites: S1 structure of the patched Step_2 (balance, block present/ordered/exact-shape,
no TABs, x8 indent, `;\n` ending, dead else-if gone); S2 EXECUTION of the real file with
a mini-GML interpreter of Step_2's exact subset (natural-end ride -> [19,19,19,(IDLE,flag
off),IDLE], guard allows re-grab, second liana completes; jump-release unchanged (no
regression); carry shows 19; all 15 template priorities override the liana like in
obj_metalamy — spin in the AIR loses to 19 exactly like Sonic); S3 regression: the OLD
file (git show origin/main) reproduces BOTH reported symptoms under the same interpreter;
S4 cross-file wiring (guard/release/hold, Draw_76 case, slot 19 sprite, bounds, CHARACTER_EXE
case, carry lifecycle, macros unique, u8); S5 git scope (only Step_2.gml of code + house
docs, ZERO .yy/.yyp). Extra: 2000x30-frame random fuzz = 0 crash paths; flag+grounded
invariant 500/500; state-sequence parity vs the REAL obj_metalamy Step_2.

### Pending

None for v89. If the owner ever adds a new playable character: copy the zipline block
(and the whole template's standard blocks) into its Step_2 — the sweep showed it is the
one block everyone forgets (Jinna proof). `check_v89.py`'s family sweep can be re-run
after any character addition.

## v90 — QoL SONIC: parry fixes + stability + strength buffs (2026-11-27)

Owner request: «QoL sonic Arreglos a su parry Y mejora de estabilidad y
fortalezas». Full-system investigation: scr_parry.gml (1193 lines), the
negation pipeline in scr_player_hurt.gml, the 3 parry characters'
Step_0/Create_0/Draw_0, obj_player_puppet Step_0/Draw_0/Draw_72,
obj_playerui HUD and the net_state_game receivers.

### Real bugs found and fixed (all stability)

1. **Laser-vs-ALLY detection read the laser by OBJECT INDEX**
   (`scr_parry_bbox_overlap(self, obj_tails_projectile)` inside the nested
   `with`): GameMaker resolves `obj.bbox_*` with ONE instance of the object
   (the first it finds), not the laser the outer `with` is iterating. With
   2+ lasers in flight it could read the one NOT touching the ally → the
   deflect packet (CLIENT_TPROJECTILE_DEFLECT) was never sent and the laser
   kept flying into the ally. Also violates the v88 house rule (never depend
   on object-index semantics). FIX: `other` (the exact laser instance).
2. **`audio_play_sound(Perfect_Parry, false, 0)`** in `scr_parry_ting_play`:
   priority/loop arguments swapped (worked by accident: false→0, 0→false).
   Now `(Perfect_Parry, 0, false)` like everywhere else.
3. **Demonized gate missing**: the parry input gate never checked
   `revivalTimes`, and esbirros/nega subditos DO keep player control → a
   demonized Sonic/Amy Canon could open the "window": state 61 traveled and
   every other client drew the aura circle around the esbirro (the protection
   checks filter `isDemonized`, so it covered NOBODY) = a fake aura baiting
   allies. FIX: `revivalTimes < 2` in the gate + `revivalTimes >= 2` in the
   phase cancel (mid-window conversion now closes it instantly) + defensive
   `!isDemonized` filter on the puppet aura draw in Draw_0 (stale-state
   insurance; Draw_72's pose block intentionally NOT filtered: falling
   through to the anim array with a 60+ state would index out of bounds).
4. **Spin-bounce killed the parry**: the survivors' ball-contact block calls
   `scr_player_hurt(0, ..., snd_buble, ..., ignore=true, exeSource=true)`
   when a demonized ball lands on them. The parry negation required
   `damage > 0` AND lived AFTER the hurttime guard (which DOES apply the
   ignore-knockback: `isGrounded = false`), so with the window OPEN the
   bounce still knocked Sonic airborne → next frame scr_parry_step canceled
   the parry with the FULL fail cooldown (14 s), even though
   scr_parry_detect already treats EXE-side JUMP/SPIN as attacks. FIX: the
   negation block MOVED UP in scr_player_hurt (before the hurttime guard
   and the block passives — an open window is hard protection and is
   evaluated first) and its condition now covers the bounce:
   `exeSource && (damage > 0 || sndid == snd_buble)`. Covered by the
   window: no damage AND no knockback; the bouncing attacker gets the stun
   signal the negation already emits (melee/spin search). i-frame coverage
   is now consistent too (the ting/stun already existed via the attacker
   side, v3.4; both sides deduplicate with `shockedTimer`/200 ms throttles).
5. **Amy Canon's tarot-float bounce was missing `exeSource=true`** (the only
   survivor bounce call without it): with a Sonic's aura covering her, that
   contact was never negated. Fixed to `..., true, true)`.

### QoL: landing input buffer

`SONIC_PARRY_LAND_BUFFER 8`: tapping C (Sonic/Kris) or V (Amy Canon) in the
air with everything else in order is remembered for 8 frames; on landing the
parry starts with the FULL gate re-evaluated (including Amy Canon's V+Up
super-toggle guard). Purely local input QoL: zero packets. `parryLandBuffer`
declared in the 3 Create_0s; Amy Canon's kidnap bubble resets it.

### Strength buffs (documented on each macro)

| Macro | Old | New | Why |
| --- | --- | --- | --- |
| SONIC_PARRY_GRACE | 4 | 6 frames | more lag tolerance for ally ting + late-resolved hits |
| SONIC_PARRY_AURA | 58 | 64 px | more ally coverage (HUD/puppet circles draw the same macro) |
| SONIC_PARRY_STUN_TIME | 3.5 s | 4 s | successful parry punishes harder (LMS: 4+2 = 6 s) |
| SONIC_PARRY_CD_FAIL | 14 s | 12 s | the fail punish still hurts but no longer despairs |

### Scanner - v90 touched exactly 7 code files

| File | What it does | Connects to | v90 change |
| --- | --- | --- | --- |
| `scripts/scr_parry/scr_parry.gml` | parry state machine, detection, negation, stun signals | `scr_player_hurt` (negation call), 3 characters' Step_0, net_state_game receivers, HUD | fixes 1-3, buffer, all 4 buff macros, LMS comment |
| `scripts/scr_player_hurt/scr_player_hurt.gml` | damage pipeline of the local victim | all survivor objects, `scr_parry_negate_hit` | fix 4: negation block moved above the hurttime guard + snd_buble condition |
| `objects/obj_amy_canon/Step_0.gml` | Amy Canon step | `scr_player_hurt` | fix 5: exeSource on the tarot-float bounce; bubble resets the buffer |
| `objects/obj_sonic/Create_0.gml` | Sonic vars/macros | `scr_parry_step` | `parryLandBuffer = 0` + CD comment (14→12) |
| `objects/obj_amy_canon/Create_0.gml` | Amy Canon vars | `scr_parry_step` | `parryLandBuffer = 0` |
| `objects/obj_kris/Create_0.gml` | Kris vars | `scr_parry_step` | `parryLandBuffer = 0` |
| `objects/obj_player_puppet/Draw_0.gml` | other clients' puppet draw | state byte, `SONIC_PARRY_AURA` | defensive `!isDemonized` filter on the aura circle |

Anti-cheat: zero new surface — no new packets, no protocol change, no
speed/teleport changes. The stun still travels via the same
CLIENT_PLAYER_HURT/CLIENT_STATS_REPORT pattern and the deflect via the same
CLIENT_TPROJECTILE_DEFLECT (server-validated). The bounce-negation only
changes WHEN the existing signals fire (they already fired for dmg>0).

Tools: `check_v90.py` (repo root, re-runnable: `python3 check_v90.py .`) —
135 checks in 6 suites: S1 structure of the 7 patched files (balance,
UTF-8, no TABs, negation exactly once and BEFORE the hurttime guard with
the snd_buble condition, zero non-GML preprocessor leftovers, buffer
declared everywhere, laser uses `other`, no swapped audio args); S2 EXECUTION
of the real patched scr_parry_step with a mini-GML interpreter (air tap →
buffer → landing → windup → window; 10-airborne-frames → buffer expires;
demonized tap does nothing + mid-window conversion cancels; airborne cancel
= fail CD 720; empty-window close ≈ 720 + late signal; success phase ends
without touching the success CD; PB fail = 600; Amy Canon V+Up never starts
parry even via buffer, V alone does; cooldown blocks the buffer);
S3 regression with the OLD files from git: the old gate DID open the parry
for a demonized Sonic (bug 3 reproduced), the old laser read misses when
the touching laser is the 2nd one (bug 1 reproduced, GM semantics simulated),
the old negation order lets the bounce through (bug 4 reproduced) and the
new one denies it before anything touches the body, while WITHOUT a window
the bounce still bounces (no regression) and normal damage still enters;
S4 cross-wiring (aura drawn from the macro in all 3 Draw_0s, parry step
called by the 3 characters, parryLandBuffer lives only where it should,
every SONIC_PARRY_* macro defined exactly once in scr_parry.gml with the
new values, LASER_MAXDMG intact at 4 for net_state_game, stun seconds fit
u16, signals intact, HUD /0 guard); S5 git scope (only the 7 v90 code
files + the already-delivered v89 obj_jinna + house docs, ZERO .yy/.yyp);
S6 differential fuzz: 2000 random sequences up to 30 frames — 0 interpreter
crashes, parryState always in {0,1,2,4}, a demonized player NEVER ends with
the window open, the buffer never leaves [0,8], and on benign sequences
(no demonize, no air taps) the old AST run with the NEW macros produces the
IDENTICAL final state (zero regressions of existing behavior).

### Pass 2 — independent re-verification (owner request «2 pasada para verificar errores»)

Fresh clone + re-extracted ZIP, zero knowledge reuse. New tools shipped in
the ZIP root: `check_v90_pass2.py` (6 phases: ZIP integrity incl. zero
.yy/.yyp, comment/string-aware brace balance, macro+enum-member/function/
asset/variable cross-refs, the 19 v90 semantic invariants, code-only leftover
scan, git-pristine + JSON5-tolerant .yyp sanity) and
`sim_v90_parry_machine.py` + `sim_v90_parry_buffer.py` (9-scenario state
machine simulation of the new input block: ground tap, air tap + land at
3f/8f/20f, cooldown block, single start, demonize-before-land, double-tap
refresh, bounce-with-open-window no longer cancels). Result: **PASS, zero
code changes**. First checker run had 5 FAILs — all false alarms, all triaged
and hardened into the checker: `PacketType.CLIENT_*` are enum members not
macros; `obj_tails_projectile.bbox_*` appears only inside fix comments;
upstream `.yyp` legitimately has trailing commas (GameMaker format). Also
re-derived the network architecture from scratch (victim-client bounce calls
carry exeSource=true from the 11 survivor contact blocks; the EXE's own
self-bounce calls don't, so the negation correctly ignores them) — the v90
asymmetry fix (Amy Canon tarot) was the only missing 7-arg call and it is in.
The pass DID catch one real bug — in the pass-1 TOOL, not the game:
check_v90.py's S5 parsed `git status --porcelain` with a global
`.strip().split("\n")` that ate the leading space of the first line, so an
unstaged-modified first file (alphabetically obj_amy_canon/Create_0.gml)
vanished from the parse → false "falta por modificar" (masked in pass 1
because the files were staged). Fixed in the shipped check_v90.py; re-run:
131 checks, all OK.

### Pending

None for v90. If the owner reports the parry feeling too strong/weak, the
four buff macros are the tuning knobs (all commented). If a 5th parry
character ever exists, remember: declare parryLandBuffer in its Create.

## v91 — ROUGE: mode-name visibility rework + the passive glide now respects coyote time (2026-11-27)

Owner request: «Rouge rework a su modo cambio de habilidades ahora las palabras
que salen seran mas visibles para que sea mas facil de entender en que modalidad
esta. y el glide ahora respetara al tiempo de coyote ya que cuando salta se
activa el glide durante ese tiempo de gracia».

### Files (code scope: exactly 2 — base: origin/main 387cb916, v90 zip coexists)

| File | What it does | Connects to | v91 change |
|---|---|---|---|
| `objects/obj_rouge/Draw_64.gml` | Her local HUD: HP bar, ring count, exit radar (v25) and the v32 MODE NAME under the HP bar | `obj_camera`, `rougeMode`/`modeFlash` (declared in Create_0 L121-122), `fnt_big`, ROUGE_MODE_* macros | The v32 mode-name block (banner → EOF) fully replaced by the v91 block: scale 0.4 → 0.6, BLACK OUTLINE (8 passes, 1px: 4 cardinal + 4 diagonal, `c_black`×4) with the colored name drawn LAST on top, resting alpha 0.55 → 0.9, and during `modeFlash` a 0.6 + 0.1·min(modeFlash/12, 1) scale pop (0.7 → 0.6 smooth 12-frame ramp) at alpha 1. Lines 1-54 (HP bar + radar) byte-identical; same anchor (`- offset + 12`), same 4 names/colors, still 100% local (no packets) |
| `scripts/scr_rouge_special/scr_rouge_special.gml` | All her abilities (V mode cycle, fly, glide, spindash, tornado/drill, kick, shields, rings, invis, genius) | `scr_move_basic` (calls it at L786, BEFORE the jump block at L835), `scr_collision_basic`, ROUGE_* macros in Create_0 | +17 lines ONLY (16-line v91 banner comment inserted after the v24 anchor `«// caer ya NO lo gasta…»` + 1 guard line). The passive-glide activation (v14, hold-Z + yspd > 0) gains the EXACT v4.9 family coyote guard: `&& !(variable_instance_exists(id, "coyoteTimer") && coyoteTimer > 0 && yspd >= 0))` — identical string to her own fly activation (L~468) and Knuckles' glide (scr_knux_special L38). Nothing else in the 1349-line script moves (glide ACTIVE block, wall-grab, state 23 unchanged) |

### Root cause of the glide bug (why the guard was missing only here)

Rouge's glide is the ONLY glide in the family activated by `keyboard_check`
(Z HELD, v14 design) instead of `keyboard_check_pressed` (Knuckles v4.9) — so
when v4.9 added the coyote guard to Knuckles, Rouge's glide never got it (it
didn't exist yet as a press-activated path). Sequence of the bug: walk off a
ledge → coyote window open (10f, yspd ≥ 0) → late Z press → (1) specialFunc
(L786) sees Z held + yspd > 0 → glide ON in the same press; (2) the jump block
(L835) still fires (it never checks isGliding) → yspd = -6.5; (3) NEXT frame the
glide-ACTIVE block overwrites yspd with ROUGE_GLIDE_FALL - yAccel → the jump
lasts exactly 1 frame ("mini-salto"). With the guard: during the window Z is
read as JUMP intent (the coyote jump wins cleanly); the glide only starts when
the window expires (hold-Z off a ledge → glide at frame 10), or after the apex
of a real jump (the jump itself zeroes coyoteTimer, so the classic
jump → apex → glide chain is IDENTICAL — verified by simulation).

### Key invariants kept (verified by both passes)

- `specialFunc()` runs BEFORE the jump block in scr_move_basic (critical order,
  re-checked); the jump consumes the coyote window (`coyoteTimer = 0`).
- The family guard string now appears exactly 2× in scr_rouge_special (her fly
  + her glide) and 1× in scr_knux_special (untouched file, byte-identical).
- rougeMode/modeFlash exist ONLY in obj_rouge (Create: declaration / Draw_64:
  HUD) + scr_rouge_special (cycle + tick) + obj_playerui/Draw_64 (HUD icons,
  READ-ONLY): the mode cycle remains 100% local — zero packets, zero server,
  zero anti-cheat surface (rule 7).
- Draw_64 uses TABS in the block (file convention), scr_rouge_special uses
  8-space indent (its convention): both verified per-file. Zero .yyp/.yy/
  .resource_order changes.

### Tools (shipped in the zip)

`check_v91.py` (PASS 1 — 64 checks: structure of both files, family parity,
coyote engine intact, brace balance, UTF-8/LF, git scope with v90-uncommitted
whitelist, zero net tokens in added lines, 12-assertion frame simulation OLD
vs NEW incl. 3000-step fuzz) and `check_v91_pass2.py` (PASS 2 — 43 checks:
BYTE-A-BYTE reconstruction from origin/main of BOTH files, independent GML
tokenizer of the v91 block, flash math (0.7→0.6 ramp), manual reference traces,
256 exhaustive input sequences proving every OLD-vs-NEW difference lives in
frames 0-9 only, rougeMode/modeFlash leak sweep, optional zip-vs-project
comparison as 2nd arg). Both take the project root as ARGUMENT (v90 lesson) and
pass green in 3 scenarios: clean repo, owner project (v90 applied uncommitted
+ v91) and no-git. Both checkers had real bugs during development caught by
re-running (vacuous 3-arg checks in pass 2 after a section-prefix refactor —
fixed by normalizing every call to (name, cond, detail)).

### Pending

None for v91. Tuning knobs if the owner wants them later: outline thickness
(1px × 8 passes — make it 2px by offsetting ±2), resting scale (0.6) and
resting alpha (0.9) in `objects/obj_rouge/Draw_64.gml`; glide start delay is
the coyote window itself (PLAYER_COYOTE_FRAMES 10 in scr_move_basic). Sally
Canon's cyber-form label (obj_sally_canon/Draw_64, same style as the old v32
text) was NOT touched — if the owner wants the same readability treatment
there, it is a copy-paste of the v91 block.

## v92 — JINA: agarre V con mas alcance e hitbox circular visible + escudo electrico que aturde "tipo ataque" a quien lo rompe (2026-11-27)

Pedido de la duena: «Mejora de la habilidad V de Jina. (mas alcance y ahora
la hitbox es circular. arreglo de la escudo electrico. que ahora podra
stunear. tipo ataque jina.. Es decir si se parte el stun le stuneara. sin
importar la distancia si detecta quien la rompio.»

### Files (code scope: exactly 4 — base: origin/main 113783a9 = "ewe" con v89; v90/v91 no tocan ninguno de los 4, coexisten)

| File | What it does | Connects to | v92 change |
|---|---|---|---|
| `scripts/scr_jinna_special/scr_jinna_special.gml` | Todas sus habilidades: teletransporte+clon (C), agarre (V), portal trampa (V+Abajo), dummy | `obj_player_puppet` (busqueda), `obj_fart_dummy`, SERVER_JINNA_* (via scr_net), obj_jinna (jinnaGrabVisual/jinnaGrabCd/jinnaTele*) | `#macro JINNA_GRAB_RANGE` 50 → 110 (radio del circulo: ~4,8x el area de captura) + nuevo `#macro JINNA_GRAB_POSE 24` (la pose del agarre, antes literal 24 enterrado; ahora es tambien la vida del anillo visual). La busqueda YA era point_distance centro-a-centro sin filtro de direccion (igual al frente/atras/arriba/abajo); v92 la documenta como CONTRATO en el macro y el mismo circulo rige el dummy (modo practica). Unico cambio de flujo: `jinnaGrabVisual = JINNA_GRAB_POSE` (antes `= 24`). Recarga 8,5 s, bloqueo 1,6 s, dano 25, portal, paquetes: SIN TOCAR |
| `objects/obj_jinna/Draw_0.gml` | Su dibujo local: clon, flechas, senales de atrapadas en la otra dimension | `jinnaGrabVisual` (Create_0), JINNA_GRAB_RANGE/POSE | NUEVO bloque (24 lineas): durante la pose del agarre se dibuja el circulo EXACTO de la hitbox — anillo EXTERIOR (draw_circle radio JINNA_GRAB_RANGE, borde literal del alcance) + anillo INTERIOR cerrandose (radio * _gT, la garra atrapando), c_fuchsia, alpha 0.15+0.5*_gT desvaneciendo con la pose. Solo su cliente, solo viva (!isDead). Restaura alpha(1) + color(c_white) SIEMPRE |
| `scripts/scr_player_hurt/scr_player_hurt.gml` | El dano a TODO jugador: knockback, sangre, i-frames, escudos de caja (electrico/burbuja/botas), muerte | `obj_player_puppet` (deteccion del rompedor), `net_sound_emit_at`, global.player | Rama del escudo ELECTRICO roto (v62): deteccion del rompedor reescrita. Paso 1 (prioridad absoluta): puppet con bbox EN CONTACTO con el portador (quien toca, rompio; break al primero). Paso 2 (si nadie toca — lag/proyectil retirado): el puppet con ataque ACTIVO (isAttacking \|\| isJumping \|\| isSpinning) MAS CERCANO A CUALQUIER DISTANCIA (fuera el `_zd = 64` y el filtro solo-isAttacking). Filtros: isDead, isHiding, isInactive (congelado). Senal dirigida al nid del rompedor: `net_sound_emit_at(snd_metal_stun, _zapNid)` (sin cambios de canal) |
| `scripts/net_state_game/net_state_game.gml` | El decodificador de todo el estado de red de partida (posiciones, sonidos posicionados, efectos) | `global.net_snds[sid] == snd_metal_stun` (rama shouldPlay a MI nid), snd_exe_stun del parry (patron) | Nuevo `#macro ITEMBOX_ELECTRIC_STUN (60 * 3)` junto a los ITEMBOX_* (nivel de archivo). La rama del receptor: stun 60f → 3 s TIPO ATAQUE (= stunTime base 3 del golpe X del exe en obj_player_puppet/Step_0 L927), mismo empujon (xspd = -image_xscale*3, yspd = -2, isGrounded = false), chispa + snd_exe_stun. RETIRADO el gate `isAttacking \|\| isJumping \|\| isSpinning` al LLEGAR la senal (con lag el golpe ya termino en el cliente del atacante y el stun se perdia; la autoridad es la victima al momento del rompimiento). Gates que QUEDAN: bando EXE (character == CHARACTER_EXE \|\| revivalTimes >= 2), !isDead, dedup shockedTimer <= 0 |

### Por que el escudo casi nunca aturdia (raiz, 3 gates apilados)

(a) tope de 64 px en el emisor: cualquier hitbox que llegue mas lejos (pad de
Jinna post-teletransporte +35%/+75%, martillo, saltos, spindash) rompia el
escudo SIN stun, siempre; (b) filtro solo-isAttacking: un rompedor con salto
o spindash era invisible para el detector aunque estuviera pegado; (c) el
receptor re-exigia el ataque TODAVIA activo al llegar la senal: con lag el
ataque ya habia terminado en el propio cliente del atacante y el stun se
perdia. El pedido de la duena fija la autoridad en la VICTIMA al momento del
rompimiento (el unico sitio donde el contacto exacto existe) — el receptor
ya no re-deriva la prueba. Mismo patron que el stun del parry de Sonic
(v3.4/v3.5): la victima detecta, senal dirigida, el atacante se lo aplica a
si mismo.

### Invariantes clave (verificados por ambas pasadas)

- JINNA_GRAB_RANGE en CODIGO en todo el repo compilado: exactamente 5 (1
  #macro + busqueda puppets + dummy + anillo ext + anillo int); JINNA_GRAB_POSE:
  3; ITEMBOX_ELECTRIC_STUN: 2. Cero usos fuera de los 4 archivos.
- El circulo no tiene frente: agarra al frente, detras, arriba y abajo; la
  unica condicion es estar dentro del radio. Borde exacto 110.0 px: fuera
  (puppets, `<` estricto preexistente; dummy `<=` preexistente — asimetria de
  1 px pre-v92 conservada a proposito: cambiarla romperia el patron estatico
  del check_jinna_dummy.py trackeado sin valor de juego).
- Superficie anti-cheat SIN CAMBIOS (regla 7): mismo canal net_sound_emit_at
  de la v62, mismas senales, receptor solo bando EXE/vivo/dedup. El gate
  retirado era UX, no barrera (un tramposo solo tenia que mantener el ataque).
- `_backups_animeditor/**` (respaldos de la SUITE_TD2D.html, 200 archivos
  trackeados, 0 referencias en el .yyp, sin .yy): NO se compilan — siguen
  con JINNA_GRAB_RANGE 50 y es CORRECTO que sigan asi (son snapshots).
- check_jinna_dummy.py (trackeado, commiteado en "ewe"): su modelo Python
  quedo viejo (rango 50, path de sandbox roto) — el .gml que cuenta sigue
  valido; NO confiar en su modelo tras cambiar rangos.

### Tools (shipped in the zip)

`check_v92.py` (PASS 1 — 66 checks: brace balance de los 4, los 3 macros,
bloques nuevos completos, variables inicializadas antes de leerse, 22
simulaciones: circulo dentro/fuera en diagonal/detras/arriba, rompedor a
300/520 px, salto/spindash detectados, contacto gana a distancia, muerto/
desconectado filtrados, receptor 3 s sin importar fin del ataque, dedup,
regresiones v88-v91, git scope, cero placeholders) y `check_v92_pass2.py`
(PASS 2 — 27 checks: auditoria byte a byte del diff, las 13 lineas viejas
exactas fuera, codigo nuevo 100% ASCII, macros contados SOLO en codigo en
todo el repo compilado con exclusion de _backups*, funciones llamadas
existen, re-simulacion del anillo frame a frame, fixes v87-v91 presentes).
RE-VERIFICACION REAL: la pasada 2 dio primero 4 FALLOS que eran del propio
verificador (comentarios de final de linea tragados como codigo — «el agarre
(tecla V)» parseado como llamada de funcion; macros contados dentro de
comentarios; respaldos no compilados incluidos en el barrido). Se corrigio
el VERIFICADOR (no el juego), re-verificando antes a mano con grep que el
codigo era 5/3/2 exactos. Resultado final: 66 + 28 OK, 0 FAIL (tambien
verificado en el escenario duena: zip extraido sobre un clon limpio de HEAD,
ambas pasadas 66 + 28 OK / 0 FAIL).

### Pending

Nada para v92. Perillas de calibracion si la duena pide: radio del agarre
(JINNA_GRAB_RANGE 110 en scr_jinna_special), duracion de la pose/anillo
(JINNA_GRAB_POSE 24), stun del escudo (ITEMBOX_ELECTRIC_STUN 60*3 en
net_state_game — para igualarlo a otro ataque, cambiar el 3 por los segundos
del stunTime de ese personaje en obj_player_puppet/Step_0). El anillo visual
solo lo ve la Jinna; si la duena quiere verlo tambien como victima (el circulo
enemigo avisando el alcance), es un bloque Draw_64 en obj_player_puppet con
el mismo patron — pedirselo.
