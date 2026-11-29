playerCnt = 0;
countdown = -1;
isCounting = false;
isReady = false;
state = 0;
nextMap = -1;
fade = 0;
countScale = 1;
chat = [ ];
chatMsg = "";
chatMode = false;
charIndex = 0;

chars = 
[
        spr_menu_tails,
        spr_menu_knux,
        spr_menu_egg,
        spr_menu_amy,
        spr_menu_cream,
        spr_menu_sally,
        spr_menu_amy_canon,
        spr_menu_sonic_canon,
        spr_menu_sallycanon, // 8: Sally Canon — retrato PROPIO (v5.1, copia de Sally)
        spr_menu_vanilla, // 9: Vanilla — retrato PROPIO (v5.1, copia de Cream)
        // v2.2 (TTB): los 3 rescatados
        spr_menu_metal, // 10: Metal Sonic
        spr_menu_amelia, // 11: Amelia
        spr_menu_blaze, // 12: Blaze
        spr_menu_amy_fw, // 13: Fleetway Amy (v2.14)
        spr_menu_rouge, // 14: Rouge (v4.4)
        spr_menu_kris, // 15: Kris (v5; v105) — retrato PROPIO spr_menu_kris
                       // (PLACEHOLDER de 214x205, mismo tamaño que el
                       // Knuckles que prestaba el slot: el menu no se
                       // mueve un pixel; la duena le pone su imagen
                       // final desde el IDE importando sobre el frame 0)
        // killers (offset CHARACTER_KRIS = 16)
        spr_menu_exe,
        spr_menu_chaos,
        spr_menu_exetior,
        spr_menu_exeller,
        spr_menu_metalamy, // 18: Metal Amy (v2.2)
        spr_menu_jinna, // 19: Jinna (v1, D.I.B.)
];

// Vote
map1 = 0;
map2 = 0;
map3 = 0;
mapOff = 4;
map1Votes = 0;
map2Votes = 0;
map3Votes = 0;
mapChose = false;
mapFade = 0;
mapChosen = 0;
voteTimer = 20;
canUse = false;

charTimer = 30;

voteKick = false;

if(obj_netclient.isConnected && obj_netclient.isReady && obj_netclient.nid != -1)
        instance_create_depth(0, 0, -100, obj_blackfadeout);

// Seguro de slots (ver scr_characters): revisa UNA sola vez que
// chars[], palettes, player_anims y player_get cubran a todos los
// personajes hasta CHARACTER_SURV_MAX. Solo loguea por consola.
scr_characters_sanity();