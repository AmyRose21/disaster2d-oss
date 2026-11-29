/// @description Insert description here
// You can write your code in this editor
global.cameraMode = 0; //Follow player

target = noone;
prevMode = -1;
dist = 32;
look_timer = 0;
shake = false;
shakeTime = 0;
shakeMagnitude = 0;
shakeFade = 0.25;
spectatingInd = 0;
spectatingObj = noone;
locked = false;

// v1 OPTIONS MORE: estado del look-ahead horizontal (Options > More).
// laOffset es el desplazamiento actual; se suaviza hacia el objetivo con
// la TURN SPEED del jugador y se aplica solo en el modo follow (0).
laOffset = 0;

//setup viewport
view_camera[0] = camera_create_view(0, 0, 480, 270);
view_enabled[0] = true;
view_visible[0] = true;

// v103 (CAJAS SHRINK/GROW) — ZOOM DE LA CAJA: mientras el jugador local
// esta ENCOGIDO/AGRANDADO, la vista se escala AL MISMO FACTOR que su
// personaje ("lla camara see ajustara tambien... osea en si qquue quede
// a corde" — pedido de la duena): el personaje se ve igual de grande en
// pantalla y es el MUNDO el que crece/encoge a su alrededor. Los valores
// viven en vw/vh (el tamaño ACTUAL de la vista, actualizado por Draw_76
// cada frame) porque TODO el resto del juego lee el centro de la camara
// como obj_camera.x + vw/2 (los 7 emitters de audio con falloff 700px
// usaban +240/+135 fijos — ahora siguen el zoom).
// zoomCur: factor actual (lerp suave hacia el objetivo para que el zoom
// no pegue el salto de golpe); la meta la calcula Draw_76 desde los
// timers del jugador (shrink 0.5 / grow 1.5 / normal 1).
vw = 480;
vh = 270;
zoomCur = 1;
// v104 (FIX DEL ZOOM v103): banderas de la presentacion manual de la
// superficie (Draw_77) y del ultimo write del trio vista/puerto/
// superficie. REPOSO = cero writes por frame: el susto de la darktower
// vuelve a ser el dueno del tamaño de la vista, como en el original
// (el v103 lo machacaba cada frame y su flicker de 480±60 murio).
zoomPresentOwned = false;
zoomWasZooming = false;

x = floor(global.player.x) - 240;
y = floor(global.player.y) - 135;