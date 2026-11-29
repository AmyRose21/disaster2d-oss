enum PacketType
{
        IDENTITY,
        SERVER_IDENTITY_RESPONSE,

        SERVER_PLAYER_JOINED,
        SERVER_PLAYER_LEFT,
        SERVER_PLAYER_FORCE_DISCONNECT,

        SERVER_WAITING_PLAYER_INFO,

        SERVER_LOBBY_READY_STATE,
        SERVER_LOBBY_EXE,
        SERVER_LOBBY_COUNTDOWN,
        SERVER_LOBBY_EXE_CHANGE,
        SERVER_LOBBY_CHARACTER_CHANGE,
        SERVER_LOBBY_CHARACTER_RESPONSE,
        SERVER_LOBBY_EXECHARACTER_RESPONSE,
        SERVER_LOBBY_GAME_START,
        SERVER_LOBBY_PLAYER,
        SERVER_LOBBY_EXE_CHANCE,
        SERVER_LOBBY_CORRECT,
        SERVER_LOBBY_CHOOSEVOTEKICK,
        SERVER_LOBBY_CHOOSEBAN,
        SERVER_LOBBY_CHOOSEKICK,
        SERVER_LOBBY_CHOOSEOP,
        SERVER_LOBBY_CHANGELOBBY,
        SERVER_CHAR_TIME_SYNC,

        SERVER_VOTE_MAPS,
        SERVER_VOTE_SET,
        SERVER_VOTE_TIME_SYNC,

        SERVER_GAME_PLAYERS_READY,
        SERVER_GAME_EXE_WINS,
        SERVER_GAME_SURVIVOR_WIN,
        SERVER_GAME_SPAWN_RING,
        SERVER_GAME_PLAYER_ESCAPED,
        SERVER_GAME_BACK_TO_LOBBY,
        SERVER_GAME_TIME_SYNC,
        SERVER_GAME_TIME_OVER,
        SERVER_GAME_PING,
        SERVER_PLAYER_DEATH_STATE,
        SERVER_GAME_DEATHTIMER_TICK,
        SERVER_GAME_DEATHTIMER_END,

        SERVER_REQUEST_INFO,
        SERVER_HEARTBEAT,
        SERVER_PONG,

        SERVER_FORCE_DAMAGE,
        SERVER_GAME_RING_READY,
        SERVER_PLAYER_BACKTRACK,

        // Entities
        SERVER_TPROJECTILE_STATE,
        SERVER_ETRACKER_STATE,
        SERVER_ERECTOR_BRING_SPAWN,
        SERVER_RMZSLIME_STATE,
        SERVER_RMZSLIME_RINGBONUS,
        SERVER_RMZSHARD_STATE,
        SERVER_LCEYE_STATE,
        SERVER_LCCHAIN_STATE,
        SERVER_NPCONTROLLER_STATE,
        SERVER_KAFMONITOR_STATE,
        SERVER_YCRSMOKE_STATE,
        SERVER_YCRSMOKE_READY,
        SERVER_MOVINGSPIKE_STATE,
        SERVER_RING_STATE,
        SERVER_RING_COLLECTED,
        SERVER_ACT9WALL_STATE,
        SERVER_NAPBALL_STATE,
        SERVER_NAPICE_STATE,
        SERVER_PFLIFT_STATE,
        SERVER_BRING_STATE,
        SERVER_BRING_COLLECTED,
        SERVER_VVLCOLUMN_STATE,
        SERVER_VVVASE_STATE,
        SERVER_GHZTHUNDER_STATE,
        SERVER_TCGOM_STATE,
        SERVER_EXELLERCLONE_STATE,
        SERVER_DTTAILSDOLL_STATE,
        SERVER_DTBALL_STATE,
        SERVER_DTASS_STATE,
        SERVER_HDDOOR_STATE,
        SERVER_WDLATERN_ACTIVATE,
        SERVER_FART_STATE,
        SERVER_MJLAVA_STATE,
        SERVER_MJJUDGER_STATE,
        SERVER_MJCRYSTAL_STATE,

        // Entity actions
        CLIENT_ETRACKER,
        CLIENT_ETRACKER_ACTIVATED,
        CLIENT_TPROJECTILE,
        CLIENT_TPROJECTILE_HIT,
        CLIENT_TPROJECTILE_STARTCHARGE,
        CLIENT_ERECTOR_BALLS,
        CLIENT_ERECTOR_BRING_SPAWN,
        CLIENT_EXELLER_SPAWN_CLONE,
        CLIENT_EXELLER_TELEPORT_CLONE,
        CLIENT_MERCOIN_BONUS,

        CLIENT_RMZSLIME_HIT,
        CLIENT_LCEYE_REQUEST_ACTIVATE,
        CLIENT_KAFMONITOR_ACTIVATE,
        CLIENT_RING_COLLECTED,
        CLIENT_RING_BROKE,
        CLIENT_BRING_COLLECTED,
        CLIENT_NAPICE_ACTIVATE,
        CLIENT_SPRING_USE,
        CLIENT_PFLIT_ACTIVATE,
        CLIENT_VVVASE_BREAK,
        CLIENT_RMZSHARD_COLLECT,
        CLIENT_RMZSHARD_LAND,
        CLIENT_DTASS_ACTIVATE,
        CLIENT_HDDOOR_TOGGLE,
        CLIENT_FART_PUSH,

        CLIENT_LOBBY_READY_STATE,
        CLIENT_REQUESTED_INFO,
        CLIENT_PLAYER_DATA,
        CLIENT_PLAYER_HURT,
        CLIENT_SOUND_EMIT,
        CLIENT_PING,

        CLIENT_REVIVAL_PROGRESS,
        CLIENT_PLAYER_HEAL,
        CLIENT_PLAYER_HEAL_PART,
        SERVER_REVIVAL_PROGRESS,
        SERVER_REVIVAL_STATUS,
        SERVER_REVIVAL_RINGSUB,
        SERVER_REVIVAL_REVIVED,

        CLIENT_REQUEST_CHARACTER,
        CLIENT_REQUEST_EXECHARACTER,
        CLIENT_VOTE_REQUEST,

        CLIENT_PLAYER_DEATH_STATE,
        CLIENT_PLAYER_ESCAPED,
        SERVER_PLAYER_ESCAPED,
        CLIENT_LOBBY_PLAYERS_REQUEST,
        CLIENT_CREAM_SPAWN_RINGS,
        CLIENT_SPAWN_EFFECT,
        CLIENT_CHAT_MESSAGE,
        CLIENT_LOBBY_CHOOSEVOTEKICK,
        CLIENT_LOBBY_CHOOSEBAN,
        CLIENT_LOBBY_CHOOSEKICK,
        CLIENT_LOBBY_CHOOSEOP,
        CLIENT_PLAYER_PALETTE,
        CLIENT_PET_PALETTE,

        SERVER_RESULTS,
        SERVER_RESULTS_DATA,
        CLIENT_RESULTS_REQUEST,
        CLIENT_STATS_REPORT,
        SERVER_PREIDENTITY,
        SERVER_FELLA,

        CLIENT_PLAYER_POTATER,

        /* Amy Canon: token de desbloqueo del personaje reservado
           (se envia justo despues de IDENTITY; el server lo compara con
           "amy_canon_token" de su Config.json) */
        CLIENT_AMY_AUTH,

        /* Sonic parry: desvio del laser de Tails (el server lo invierte y
           lo rebroadcastea como _state 3) y conversion del anillo negro de
           Exetior en anillo dorado recogible. AL FINAL del enum a proposito:
           mismo orden en el Packet.h del server, y un cliente viejo que no
           los conozca simplemente los ignora. */
        CLIENT_TPROJECTILE_DEFLECT,
        CLIENT_BRING_DEFLECT,

        /* Sistema de operadores (.op) del server: el server envia el
           estado de operador de este cliente (1 = es operador:
           desbloquea a Sally Canon en la seleccion, ver net_tcpprocess
           y scr_char_locked). Lo mandan Server.c y ui/Main.c. Mismo
           orden en el Packet.h del server. */
        SERVER_OPERATOR_STATE,
        
        /* Vanilla v2 (Chocola): des-demonizacion de un esbirro pagada
           con 15 anillos por Vanilla (esbirro ATURDIDO al alcance). El
           server valida estado y distancia, limpia su flag
           PLAYER_DEMONIZED y avisa a todos. Mismo orden que el Packet.h
           del server (betterserver-oss). */
        CLIENT_VANILLA_DEDEMONIZE,
        SERVER_VANILLA_DEDEMONIZE,

        /* v2.2 — personajes de TD2D Through the Blood (rescatados del
           mod abandonado). Mismo orden en el Packet.h del server.
           Amelia: banana (trampolin resorte) y trampa (dura hasta
           60 s o hasta que la pise el lado del EXE: stun 3 s +
           slow -40% 3.5 s tras el stun). Blaze: bola de fuego
           (proyectil que aturde al killer 2 s). Metal Amy (killer):
           bala (proyectil que dana a los sobrevivientes). */
        CLIENT_AMELIA_BANANA,
        CLIENT_AMELIA_TRAP,
        CLIENT_AMELIA_TRAP_TRIGGER,
        SERVER_AMELIA_BANANA_STATE,
        SERVER_AMELIA_TRAP_STATE,
        CLIENT_BLAZE_FIREBALL,
        CLIENT_BLAZE_FIREBALL_HIT,
        SERVER_BLAZE_FIREBALL_STATE,
        CLIENT_METALAMY_BULLET,
        CLIENT_METALAMY_BULLET_HIT,
        SERVER_METALAMY_BULLET_STATE,

        /* v2.9 — Blaze: la bola de fuego REBOTA en suelo/pared/techo.
           El server no tiene colision de mapa: el cliente que ve el
           choque reporta nid + que componentes de velocidad invertir
           + la posicion del primer solape. Mismo orden que el
           Packet.h del server. */
        CLIENT_BLAZE_FIREBALL_BOUNCE,

        /* v2.11 — Vanilla: el RESCATE DE ESBIRROS usa el mismo sistema
           del revive de los caidos. Progreso del rescate (Vanilla
           encima del esbirro ATURDIDO manteniendo ABAJO, 15+ anillos);
           el server acumula el progreso (plr.dedemon_progress),
           reenvia la MISMA barra (SERVER_REVIVAL_PROGRESS) y al
           llenarla dispara el SERVER_VANILLA_DEDEMONIZE de siempre.
           Mismo orden que el Packet.h del server (anadido AL FINAL en
           los DOS lados, como el BOUNCE de la v2.9). */
        CLIENT_VANILLA_DEDEMONIZE_PROGRESS,

        /* v3.0 — «Genio Malvado» (Eggman) + balance de trampas:
           CLIENT_EGG_TRAP_UPGRADE pedia mejorar una entidad al instante
           (tecla V). v3.1: DEPRECATED — sustituido por el estilo RESCATE
           (CLIENT_EGG_TRAP_UPGRADE_PROGRESS de abajo); el ID se conserva
           para no mover el enum. SERVER_TRACKER_PING lo emite el server
           cuando cae una TRAMPA MEJORADA pisada por el bando EXE: ejecuta
           el RASTREADOR y revela la posicion de la victima a todos los
           supervivientes (mismo obj_surv_indicator que los sensores).
           Mismo orden que el Packet.h del server. */
        CLIENT_EGG_TRAP_UPGRADE,
        SERVER_TRACKER_PING,

        /* v3.1 — «Genio Malvado» al estilo del RESCATE de Vanilla
           (v2.11), pero para MEJORAR TRAMPAS: Eggman encima de la
           trampa manteniendo ABAJO con anillos de sobra (3 sensor /
           5 trampa de Amelia). CLIENT_EGG_TRAP_UPGRADE_PROGRESS
           (u8 type: 0 sensor / 1 trampa; u16 nid; u8 anillos actuales)
           — el server acumula el progreso en la ENTIDAD (upg_progress),
           reenvia la barra con SERVER_EGG_UPGRADE_PROGRESS (u8 type,
           u16 nid, double prog) y al llenarla cobra los anillos y dora
           la trampa (SERVER_ETRACKER_STATE 2 / SERVER_AMELIA_TRAP_STATE
           3 de siempre). SERVER_EGG_UPGRADE_STATUS (u8 show, u8 type,
           u16 nid) abre/cierra la barra. El contorno dorado y la barra
           SOLO los dibuja el bando superviviente (v3.1). Mismo orden
           que el Packet.h del server (AL FINAL en los DOS lados). */
        CLIENT_EGG_TRAP_UPGRADE_PROGRESS,
        SERVER_EGG_UPGRADE_PROGRESS,
        SERVER_EGG_UPGRADE_STATUS,

        /* v2.14 — Fleetway Amy: flecha de la BALLESTA (tecla C).
           CLIENT_FWBOLT (u16 x, u16 y, s8 dir, u8 dmg): el server
           valida (Fleetway + CD anti-spam) y spawnea la entidad
           FwBolt (recta, patron laser de Tails). SERVER_FWBOLT_STATE
           0 spawn (id, x, y, owner, dir, dmg) / 1 tick (id, x, y) /
           2 destroy (id) / 3 clavada-plataforma (id, x, y).
           v2.15 («La Torre»): TODOS los estados llevan el id de la
           entidad (hasta 3 flechas a la vez) y la flecha se CLAVA en
           los solidos (CLIENT_FWBOLT_HIT: u16 id, u8 tipo (0 rompe /
           1 clava), u16 x, u16 y) quedando 5 s como plataforma.
           Mismo orden que el Packet.h del server (AL FINAL en los
           DOS lados). */
        CLIENT_FWBOLT,
        CLIENT_FWBOLT_HIT,
        SERVER_FWBOLT_STATE,

        /* v5.3 — LMS «El Show Fuerte» POR PERSONAJE: SERVER_GAME_LMS
           (payload u8 char + u8 song = personaje del show + indice de
           SU cancion): lo emite el server UNA VEZ al detectar que el
           unico superviviente vivo tiene show en LMS_SHOWS — sube el
           reloj a la duracion de la cancion elegida y todos los
           clientes entran en el show (su cancion + banner + vida al
           personaje del show; las pasivas de bloqueo/stuns son
           personales de Sonic). Anadido AL FINAL en los DOS lados
           (mismo orden que include/Packet.h). */
        SERVER_GAME_LMS,

        /* v1 JINNA (killer de D.I.B.): teletransporte y agarre.
           CLIENT_JINNA_TELEPORT (u16 x, u16 y): la jugadora de Jinna ya
           se movio en su cliente (killers = cliente-autoritativos, como
           el tele de Exeller a su clon); el server valida cooldown,
           abre el grace del anticheat (ex_teleport) y replica LOS DOS
           portales (salida = ultima pos conocida del server, llegada =
           la del paquete) a todos.
           CLIENT_JINNA_GRAB (u16 pid, s8 dir): agarre al superviviente
           pid mirando hacia dir (-1/1; v4.1 FIX: sin este byte el
           server rechazaba el paquete y el agarre no calaba); el
           server valida (exe + cooldown + victima viva) y reenvia
           SERVER_JINNA_GRAB_STATE (u16 pid, s8 dir): la victima se
           congela (JINNA_GRAB_LOCK) y sufre el dano + HITSPARK EN SU
           CLIENTE (autoridad de su propio jugador) y al soltarla sale
           empujada en dir (v4.1); el resto crea el efecto visual.
           Anadido AL FINAL en los DOS lados (mismo orden que
           include/Packet.h). */
        CLIENT_JINNA_TELEPORT,
        CLIENT_JINNA_GRAB,
        SERVER_JINNA_PORTAL_STATE,
        SERVER_JINNA_GRAB_STATE,

        /* v3 JINNA (D.I.B.) — teleport potenciado + PORTAL TRAMPA.
           CLIENT_JINNA_TRAP (u16 x, u16 y): la V+ABAJO planta la trampa
           en sus pies; el server valida (exe + Jinna + cooldown PROPIO
           de la trampa — v4: ya no lo comparte con el agarre) y spawnea
           la entidad JinnaTrap, que replica SERVER_JINNA_TRAP_STATE 0
           spawn (id, x, y) / 1 remove (id) / 2 pisada (id, x, y) a todos.
           CLIENT_JINNA_TRAP_HIT (u16 id, u16 pid): el cliente de la
           victima avisa de la pisada; el server valida (trampa viva +
           victima superviviente viva) y reenvia SERVER_JINNA_TRAP_HIT
           (u16 pid, u8 kind, u16 jx, u16 jy): kind 0 = daño + TP hasta
           Jinna (jx/jy = posicion actual de ella segun el server) SIN
           i-frames para la victima (si los tenia, se le remueven); kind
           1 = VANILLA, kind 2 = AMY CANON (v4) y kind 3 = SALLY CANON
           (v4.1): absorbidas a la otra dimension (animacion local de
           la victima con su sprite canon + fuera de juego +
           potenciacion del kit de Jinna en todos los clientes — fuerte
           con Vanilla, "ardua"/la mitad con Amy o Sally Canon).
           SERVER_JINNA_TELE_AOE (u16 pid): la rafaga del teleport — el
           server, al validar el CLIENT_JINNA_TELEPORT, ralentiza a
           todos los supervivientes vivos en radio de la llegada; la
           victima aplica el slow sobre su propio jugador.
           Anadido AL FINAL en los DOS lados (mismo orden que
           include/Packet.h). */
        CLIENT_JINNA_TRAP,
        CLIENT_JINNA_TRAP_HIT,
        SERVER_JINNA_TRAP_STATE,
        SERVER_JINNA_TRAP_HIT,
        SERVER_JINNA_TELE_AOE,

        /* v6 JINNA (D.I.B.) — CAPTURA UNIVERSAL + MINIONS DEL PORTAL.
           CLIENT_JINNA_MINION: la Jinna local presiono ↓+C; el server
           valida (exe + Jinna + cooldown JINNA_MINION de 25 s) y
           reenvia SERVER_JINNA_MINION_STATE (u16 jx, u16 jy, u8 count,
           u8[16] pids): TODOS los atrapados en el portal se invocan a
           los pies de Jinna (jx/jy) como MINIONS — el cliente de CADA
           minion reusa el flujo de demonizacion (reviven con 100 hp,
           look NEGATIVO — v9: marca isNegatouch + shd_negative, sin
           paleta demon — y pelean para el EXE con VIDA REAL: su hp viaja
           en el UDP y los golpes de los supervivientes les hacen 20 de
           dano en su propio cliente, la autoridad de siempre).
           CLIENT_JINNA_MINION_DOWN: un minion llego a 0 hp — su propio
           cliente lo reporta; el server valida (demonizado + es minion)
           y reenvia SERVER_JINNA_MINION_DOWN (u16 pid): el cliente del
           minion lo manda de vuelta AL PORTAL (fuera de juego otra
           vez, a la espera de una nueva invocacion) y el resto deja de
           verlo. Anadido AL FINAL en los DOS lados (mismo orden que
           include/Packet.h). */
        CLIENT_JINNA_MINION,
        CLIENT_JINNA_MINION_DOWN,
        SERVER_JINNA_MINION_STATE,
        SERVER_JINNA_MINION_DOWN,

        /* v7 JINNA — TOQUE NEGATIVO (modo súbditos alternativo de
           NEGAGEN, extraido del build YYC del NU Project y adaptado a
           Jina). CLIENT_JINNA_NEGATOUCH: el cliente de un superviviente
           cuya CARGA NEGATIVA (jinnaNegaCharge, el "negatimer" de
           Negagen) llego a 100 pide la conversion; el server valida
           (exe + Jinna + victima viva sin demonizar — la carga la lleva
           el propio cliente de la victima, la autoridad de siempre) y
           reenvia SERVER_JINNA_NEGATOUCH_STATE (u16 pid): TODOS los
           clientes aplican la conversion INSTANTANEA (el negativo
           revive donde estaba con la paleta demon, 60 hp y golpe de 15:
           "negative characters are weaker than usual, but the number
           of such servants is unlimited compared to regular
           demonization" — NO pasa por la agonia de 30 s NI respeta el
           tope de mitad del lobby). Anadido AL FINAL en los DOS lados
           (mismo orden que include/Packet.h). */
        CLIENT_JINNA_NEGATOUCH,
        SERVER_JINNA_NEGATOUCH_STATE,

        /* v62 ITEM BOX v2 (cajas de recompensa aleatorias). Mismo
           protocolo que KAFMONITOR extendido con byte de TIPO y
           posiciones explicitas: el server sortea el spawner y difunde
           sx,sy EN el paquete (unica verdad de posicion: ningun cliente
           adivina con instance_find). SERVER_BOX_STATE (state u8):
           3=spawn (nid,type,pid_dummy,sx,sy) / 2=rota+reward a pid /
           4=despawn al expirar / 1=ready. CLIENT_BOX_ACTIVATE (nid,
           proj, owner u16): romper la caja nid — recompensa difundida
           por el server al pid validado, nunca pedida por el cliente.
           v98d: owner = nid del DUENO del laser cuando proj=true (0 si
           melee): el server le COBRA el reward a el (antes proj=true
           => pid 0 = nadie). Botas rotas por proyectil y dueno=Exe:
           nadie (regla de la duena + v74).
           CLIENT_BOX_RELOCATE (nid): v63 — esta caja cayo sobre un
           trampolin o al abismo; el server la re-spawnea en otro punto.
           Mismo orden que include/Packet.h; anadido AL FINAL en los
           DOS lados. */
        CLIENT_BOX_ACTIVATE,
        SERVER_BOX_STATE,
        CLIENT_BOX_RELOCATE,

        /* v80c (Rouge por dispositivo): SERVER_ROUGE_STATE (u8 state) —
           1 = este dispositivo puede ver y elegir a Rouge (operador,
           token de Amy o claim de .rouge en el server). Setea
           global.rougeClaimed; llega tras conectar, tras .rouge
           exitoso, tras .op y tras el token de Amy. Mismo orden que
           include/Packet.h; anadido AL FINAL en los DOS lados. */
        SERVER_ROUGE_STATE,

        /* v81 (Sonic/Kris/Sally Canon por dispositivo):
           SERVER_CLAIM_STATE (u8 sonic, u8 kris, u8 sally) — tres
           estados en UN paquete, uno por personaje reclamable con
           .sonic/.kris/.sally (mismo sistema que .rouge). Setea
           global.sonicClaimed / krisClaimed / sallyCanonClaimed; llega
           tras conectar, tras un claim exitoso, tras .op y tras el
           token de Amy. Mismo orden que include/Packet.h; anadido AL
           FINAL en los DOS lados. */
        SERVER_CLAIM_STATE,

        /* v98 (KRIS LV 20 — EL DUELO FINAL). CLIENT_EXE_DEFEATED: lo
           manda el CLIENTE DEL EXE (la autoridad de su propia vida,
           patron victima-autoridad de todo el juego) cuando el pool del
           asesino (global.exeHpPool) llega a 0 con el golpe real de la
           espada o del parry de un Kris a LV 20. El server valida que
           el emisor sea EL exe de la ronda, marca a cada superviviente
           vivo y NO corrompido (los negas de Jinna pelean para el exe:
           no ganan) como PLAYER_ESCAPED — el juego los cuenta como si
           hubieran pasado por el anillo (reenvia los DOS paquetes del
           escape) — y cierra la partida con la victoria de los
           supervivientes (SERVER_GAME_SURVIVOR_WIN de siempre). Ya NO
           hay refill del pool: la pelea a muerte termina la ronda.
           SERVER_GAME_RING_OFF: lo difunde el server cuando el Kris
           de la ronda llega a LV 20 y queda como UNICO superviviente
           vivo con su show activo (venga del disparo automatico del
           LV 20 o de la regla del ultimo — chequeo vivo en cada tick):
           el anillo verde de escape NO aparece o, si ya estaba en
           pantalla, vuelve a su estado "recien aparecido" (los 10 s
           de espera: visible en su sitio pero nadie puede salir por
           el) — pelea a muerte 1 vs 1 SIN LIMITE DE TIEMPO hasta que
           Kris o el exe caigan. Los clientes ponen su obj_bigring en
           el sprite NO listo (spr_bigring, el de los 10 s), marcan
           global.ringOff (el reloj del HUD pasa a INFINITO), quitan
           el banner "Escape!!!" (obj_level state 0) y esconden el
           npring de Not Perfect. Anadido AL FINAL en los DOS lados
           (mismo orden que include/Packet.h). */
        CLIENT_EXE_DEFEATED,
        SERVER_GAME_RING_OFF,

        /* v99 (PARRY QUE DEVUELVE TODOS LOS PROYECTILES — duena: «el
           parry... 1 que no devuelve algunos proyectiles (si devuelve
           el tails pero no con amy fleet ni con los misiles de metal
           amy etc)»). Mismo patron que CLIENT_TPROJECTILE_DEFLECT:
           CLIENT_METALAMY_BULLET_DEFLECT (sin cuerpo) /
           CLIENT_FWBOLT_DEFLECT (u16 fwid — SOLO la flecha demonizada:
           la dmg 0 es anti-exe y no se devuelve) /
           CLIENT_BLAZE_FIREBALL_DEFLECT (u16 nid). v99: los spawns de
           la bala de Metal Amy y de la bola de Blaze ganan el u16 del
           DUENO al final (ownerNid, patron laser de Tails: zap del
           escudo electrico). Mismo orden que include/Packet.h; anadido
           AL FINAL en los DOS lados. */
        CLIENT_METALAMY_BULLET_DEFLECT,
        CLIENT_FWBOLT_DEFLECT,
        CLIENT_BLAZE_FIREBALL_DEFLECT,

        /* v102 (AUDITORIA DE ESCUDOS — el laser fantasma): el server
           permite hasta 3 tproj a la vez (cooldowns POR JUGADOR desde
           v2.1.3: hay partidas con 2+ Tails) pero el cliente solo
           aceptaba UNA instancia (el guard del spawn) — el 2.o laser
           de otro Tails era un FANTASMA: invisible, sin dano y sin
           parry posible. Mismo patron del fwid de la flecha de
           Fleetway: TODOS los paquetes del tproj ganan el u16 del id
           de la entidad ANADIDO AL FINAL (spawn 0 / destroy 2 /
           deflect 3). Los pedidos de los clientes v102+ viajan como
           CLIENT_TPROJECTILE_DEFLECT_ID (u16 id) y
           CLIENT_TPROJECTILE_HIT_ID (u16 id — despawn de la instancia
           exacta que se rompio); los sin cuerpo quedan para los
           clientes v101-. Mismo orden que include/Packet.h; anadido
           AL FINAL en los DOS lados. */
        CLIENT_TPROJECTILE_DEFLECT_ID,
        CLIENT_TPROJECTILE_HIT_ID
}

#macro STATE_PENDING -1
#macro STATE_LOBBY 0
#macro STATE_VOTE 1
#macro STATE_CHARSELECT 2
#macro STATE_GAME 3
#macro STATE_RESULTS 4

#macro PLAYER_EFFECT 1 << 1
#macro PLAYER_HURT 1 << 2
#macro PLAYER_REDRING 1 << 3
#macro PLAYER_ATTACKING 1 << 4
#macro PLAYER_SALLYSHIELD 1 << 5
#macro PLAYER_INVIS 1 << 6
#macro PLAYER_SLIME 1 << 7
// v4.10 FIX: PLAYER_DJ era 1 << 8 = 256 y el bitflag viaja en un
// buffer_u8 (0..255): el bit SE PERDIA (256 & 0xFF = 0) y el stun del
// DJ de FW Amy nunca llego a funcionar. Ahora comparte el bit 7 con
// PLAYER_SLIME: es seguro porque SLIME solo lo usa Chaos (un EXE) y
// DJ solo lo usa Fleetway Amy (superviviente) — jamas colisionan. El
// server solo interpreta PLAYER_ATTACKING y retransmite el byte tal
// cual (states/Game.c), asi que llega intacto a los puppets.
#macro PLAYER_DJ 1 << 7        // v2.15/v4.10 «La Torre»: FW Amy volando con el DJ (stun 3,2 s al exe)
// SONIC: powerboost de Nervios de Acero (estela de fantasmas en el puppet)
#macro PLAYER_POWERBOOST 1 << 0
// v62 ITEM BOX v2 — escudo electrico de la caja de reward. COMPARTIR el bit 7
// con PLAYER_SLIME es seguro por el mismo argumento de PLAYER_DJ: SLIME solo
// lo usa Chaos (un EXE) y el electroshield solo lo llevan supervivientes con
// la recompensa activa — jamas colisionan. El byte viaja tal cual (el server
// solo interpreta PLAYER_ATTACKING).
#macro PLAYER_ELECTROSHIELD 1 << 7

// v103 — bitflags2 del CLIENT_PLAYER_DATA: 3 bytes al FINAL del paquete
// [PLAYER2_NET_TAG_A, PLAYER2_NET_TAG_B, flags], patron EXACTO del
// SALLY_CYBER_NET_TAG de v82 (el buffer de recepcion UDP es FIJO: un
// emisor viejo NO manda estos bytes y el lector releyeria bytes VIEJOS,
// no -1 — por eso la doble etiqueta). POR QUE: el bit 7 esta compartido
// por SLIME (Chaos EXE) / DJ (FW Amy volando) / ELECTROSHIELD (cualquier
// superviviente con la caja) y el lector lo interpreta como
// electroShield para TODOS los personajes: un Chaos en slime o una FW
// Amy volando dibujaban un ESCUDO ELECTRICO FALSO en su puppet en las
// pantallas ajenas (v103 lo encontro auditando la familia de escudos).
// El bit 7 SIGUE llevando el electroshield (compatibilidad con clientes
// viejos); un cliente v103+ con etiqueta valida lee SOLO este byte.
#macro PLAYER2_NET_TAG_A 173
#macro PLAYER2_NET_TAG_B 211
#macro PLAYER2_ELECTROSHIELD 1 << 0