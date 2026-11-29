// ============================================================
// v104 (FIX DEL ZOOM v103) — LA PANTALLA DESCOLOCADA DEL GROW/SHRINK.
// El v103 escribia camera_set_view_size con una vista DISTINTA del
// puerto (480x270) EN VIVO y confiaba en el auto-draw del motor: en
// el runner de Windows re-basar la vista activa desincroniza la
// presentacion (la base de la ventana) y el mundo se dibujaba 1:1
// en una esquina dejando estatica/basura en el resto — "se ve todo
// descolocado" (captura de la duena: el mundo en ~672x378 arriba a
// la izquierda y el fondo de la sala anterior en lo demas).
// FIX (todo dentro de obj_camera, cero cambios de motor):
//  (1) AQUI (Pre-Draw): mientras dura el zoom se escribe el TRIO
//     COMPLETO vista+puerto+superficie del MISMO tamaño (nunca vista
//     != puerto: la vista jamas se escala contra el puerto y el
//     runner no puede re-basar nada — la application_surface entera
//     es SIEMPRE todo mundo). En REPOSO cero writes por frame: el
//     darktower_jumpscare vuelve a ser el dueno del tamaño de la
//     vista como en el juego original.
//  (2) Draw_77 (Post-Draw, NUEVO): mientras dura el zoom la camara
//     presenta la superficie ELLA MISMA (auto-draw off al arrancar
//     el zoom, on al terminar; Destroy/CleanUp por si cambia la sala
//     en medio): draw_surface_stretched al rect de
//     application_get_position = la MISMA presentacion del motor
//     (mismo aspect/letterbox). Patron del marijuna crystal-
//     controller, el unico que ya presentaba a mano en este juego.
//  El mapa marijua NO se toca (su crystalcontroller presenta con su
//  shader): ni se le apaga el auto ni se presenta aqui (skip total).
//  Limitacion conocida (heredada del diseno v103): los overlays de
//  GUI alineados al mundo (auras de Amelia, "lv" de Kris, nicknames
//  de majong) asumen vista == GUI 480x270 — durante los 8-10 s del
//  zoom quedan levemente desplazados. Detalle en LEEME_V104.
// Transicion suave (lerp 0.12: ~medio segundo de viaje del zoom).
// ============================================================
var _zoomTgt = 1;
if(instance_exists(global.player))
{
        if(variable_instance_exists(global.player, "shrinkTimer") && global.player.shrinkTimer > 0)
                _zoomTgt = ITEMBOX_SHRINK_SIZE;
        else if(variable_instance_exists(global.player, "growTimer") && global.player.growTimer > 0)
                _zoomTgt = ITEMBOX_GROW_SIZE;
}

zoomCur += (_zoomTgt - zoomCur) * 0.12;
if(abs(zoomCur - _zoomTgt) < 0.01)
        zoomCur = _zoomTgt;

vw = max(1, round(480 * zoomCur));
vh = max(1, round(270 * zoomCur));
// nunca mas grande que el propio room (rooms de menu: 480x270 — sin zoom out ahi)
vw = min(vw, room_width);
vh = min(vh, room_height);

// v104: el trio vista/puerto/superficie SOLO mientras dura el zoom
// (o el frame final que restaura 480x270 exactos). zoomCur == 1 en
// reposo = ni un write: nada que desincronizar y el susto de la
// darktower recupera su flicker original.
var _zooming = (zoomCur != 1);
if(_zooming && !zoomPresentOwned)
{
        zoomPresentOwned = true;
        if(!instance_exists(obj_marijuna_crystalcontroller))
                application_surface_draw_enable(false);
}
else if(!_zooming && zoomPresentOwned)
{
        zoomPresentOwned = false;
        if(!instance_exists(obj_marijuna_crystalcontroller))
                application_surface_draw_enable(true);
}
if(_zooming || zoomWasZooming)
{
        if(view_wport[0] != vw || view_hport[0] != vh)
        {
                view_wport[0] = vw;
                view_hport[0] = vh;
        }
        if(surface_get_width(application_surface) != vw || surface_get_height(application_surface) != vh)
                surface_resize(application_surface, vw, vh);
        camera_set_view_size(view_camera[0], vw, vh);
}
zoomWasZooming = _zooming;

switch(global.cameraMode)
{
        case 0: //follow
        {       
                if(instance_exists(global.player))
                {
                        // ============================================================
                        // v1 OPTIONS MORE - look-ahead + camera lag (Options > More)
                        // ============================================================
                        // LOOK AHEAD: desplaza la vista hacia delante en la direccion
                        // del movimiento. Cada escalon (5%) son 12px = 5% de 240
                        // (la mitad del ancho de la vista), igual que en el port.
                        // LOOK AHEAD BY facing = siempre el offset completo hacia
                        // donde miras; speed = proporcional a la velocidad actual.
                        var _laMax = obj_config.lookAhead * (vw / 40); // v103: 12 = 480/40 con la vista fija; con zoom, el 5% de la MEDIA vista
                        var _laTgt = 0;
                        
                        if(_laMax > 0)
                        {
                                if(obj_config.lookAheadBy == 0)
                                        _laTgt = _laMax * sign(global.player.image_xscale);
                                else
                                {
                                        var _ms = max(1, abs(global.player.maxHSpeed));
                                        _laTgt = _laMax * clamp(global.player.xspd / _ms, -1, 1);
                                }
                        }
                        
                        // TURN SPEED 1-5: lo rapido que bascula el offset al girar
                        // (0.04 por nivel: 1 = lento, 5 = casi instantaneo)
                        laOffset += (_laTgt - laOffset) * (0.04 * obj_config.turnSpeed);
                        
                        // CAMERA LAG (camara clasica): persigue la x objetivo con
                        // velocidad limitada por frame, asi a alta velocidad se
                        // queda un poco atras y luego te alcanza.
                        var _lagV = 0;
                        
                        switch(obj_config.cameraLag)
                        {
                                case 1: _lagV = 14; break; // low
                                case 2: _lagV = 10; break; // medium
                                case 3: _lagV = 7;  break; // high
                        }
                        
                        var _tx = floor(global.player.x) - vw * 0.5 + laOffset;
                        
                        if(_lagV > 0)
                        {
                                var _dx = _tx - x;
                                x = (abs(_dx) <= _lagV) ? _tx : x + _lagV * sign(_dx);
                        }
                        else
                                x = _tx;
                        
                        if(!global.player.isGrounded)
                        {
                                var yy = floor(global.player.y) - vh * 0.5;
                                
                                dist = y - yy;
                        
                                if(abs(dist) > 32)
                                {
                                        dist = 32 * sign(dist);
                                        y = floor(global.player.y) - vh * 0.5 + dist;
                                }
                        }
                        else
                        {
                                if(global.player.isLookingDown)
                                {
                                        look_timer++;
                                
                                        if(look_timer > 60 * 1.5 && dist < 100)
                                                dist += 2;
                                }
                                else if(global.player.isLookingUp)
                                {
                                        look_timer++;
                                
                                        if(look_timer > 60 * 1.5 && dist > -100)
                                                dist -= 2;
                                } 
                                else look_timer = 0;
                        
                                y = floor(global.player.y) - vh * 0.5 + dist;
                        }
                }
                break;
        }
        
        case 2: //spectate
        {
                if(spectatingObj == noone)
                {
                        var ind = 0;
                        for (var k = ds_map_find_first(obj_netclient.players); !is_undefined(k); k = ds_map_find_next(obj_netclient.players, k))
                        {
                                if(ind == spectatingInd)
                                {
                                        with(obj_player_puppet)
                                        {
                                                if(master_id == k)
                                                {
                                                        if(obj_netclient.exeId == k)
                                                                break;
                                                                
                                                        if(isDemonized || state == DEAD)
                                                                break;
                                                        
                                                        obj_camera.spectatingObj = self;
                                                }
                                        }
                                        
                                        if(spectatingObj == noone)
                                        {
                                                spectatingInd++;
                                                if(spectatingInd > ds_map_size(obj_netclient.players)-1)
                                                        spectatingInd = 0;
                                        }
                                }
                                
                                ind++;
                        }
                }
                
                if(spectatingObj != noone)
                {
                        if(distance_to_object(spectatingObj) > 10)
                        {
                                x = lerp(x, floor(spectatingObj.x) - vw * 0.5, 0.5);
                                y = lerp(y, floor(spectatingObj.y) - vh * 0.5, 0.5);
                        }
                        else
                        {
                                x = floor(spectatingObj.x) - vw * 0.5;
                                y = floor(spectatingObj.y) - vh * 0.5;
                        }
                }
                
                if(!locked && keyboard_check_pressed(vk_anykey))
                {
                        spectatingObj = noone;
                        spectatingInd++;
                        
                        if(spectatingInd > ds_map_size(obj_netclient.players)-1)
                                spectatingInd = 0;
                }
                break;
        }
        
        case 3: //fade
        {
                if(prevMode != 3)
                        alarm[1] = 60 * 3;
                break;
        }
        
        case 4:
        {
                if(target == noone)
                        break;
                        
                x = floor(target.x) - vw * 0.5;
                y = floor(target.y) - vh * 0.5;
                break;
        }
}

if(global.cameraMode != prevMode)
        prevMode = global.cameraMode;

// Slowly move camera back
if(look_timer == 0)
        repeat(2)
        {
                dist -= sign(dist);
                if(dist == 0)
                        break;
        }

//Screen shake
if(shake) 
{ 
   shakeTime -= 1; 
   x += choose(-shakeMagnitude, shakeMagnitude); 
   y += choose(-shakeMagnitude, shakeMagnitude); 

   if(shakeTime <= 0) 
   { 
      shakeMagnitude -= shakeFade; 

      if(shakeMagnitude <= 0) 
      { 
         shake = false; 
      } 
   } 
}


x = clamp(x, 0, room_width - vw);
y = clamp(y, 0, room_height - vh);

camera_set_view_pos(view_camera[0], x, y);
audio_listener_orientation(0, 0, 1, 0, -1, 0);
audio_listener_position(x + vw * 0.5, y + vh * 0.5, 0);