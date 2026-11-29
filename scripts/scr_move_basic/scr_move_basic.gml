// v4.9 — COYOTE TIME: frames de gracia para saltar despues de dejar
// el suelo (borde, plataforma atravesable, pendiente que despega al
// correr). v5.3: ampliado de 6 (100 ms) a 10 frames (~167 ms) a
// peticion del usuario — un pelin mas de posibilidad para cazar el
// borde sin llegar a la ventana "generosa" (12+ frames) que ya se
// siente flotante. En los clasicos de Genesis NO existia: ahi viene
// la sensacion de "salto comido". La variable coyoteTimer se declara
// lazy al inicio de scr_move_basic (mismo patron que weakMarkCd /
// gsAbsorbDone: sin tocar el Create de los ~20 personajes).
#macro PLAYER_COYOTE_FRAMES 10

function scr_move_basic()
{
        if(!obj_netclient.isServerReady || obj_netclient.sendTimeout > 0)
        {
                scr_collision_basic();
                return;
        }
        
        if(room == room_act9)
                image_blend = c_black;
                
        // fucking hack
        if(room != room_fartzone && !obj_achivements.achivements[21] && rings >= 25)
        {
                obj_achivements.mercoins += 25;
                obj_achivements.save();
                
                obj_achivements.achivements[21] = true;
                obj_achivements.save();
                obj_achivements.show();
        }
        
        // unset just jumped flag
        justJumped = false;
        isLookingDown = false;
        isLookingUp = false;
        
        // v4.9 — COYOTE TIME: contador de gracia de salto (se rellena en
        // el suelo, se gasta 1/frame en el aire; el salto lo acepta en
        // el aire mientras quede). Declaracion lazy: la crea el 1er frame
        // de este script, sin tocar el Create de ningun personaje.
        if(!variable_instance_exists(id, "coyoteTimer"))
                coyoteTimer = 0;

        // v4.8 — MARCA DE DEBILIDAD (pasiva 2 de Metal Amy): tick del CD
        // propio de 16 s por superviviente. La variable solo existe en
        // quien ya fue marcado una vez (la crea scr_weak_mark_hit), de
        // ahi el guard; corre para cualquier personaje sin tocar los
        // Create de los 13 supervivientes.
        if(variable_instance_exists(id, "weakMarkCd") && weakMarkCd > 0)
                weakMarkCd--;

        // v7 (toque negativo) — ENERGIA NEGATIVA DE JINNA (el "negatimer"
        // de Negagen): tick de la GRACIA post-conversion (jinnaNegaGrace,
        // su Antinegatemper) y DECAIMIENTO lento de la carga sin recibir
        // golpes (-1 cada 500 ms: media carga se evapora en ~25 s de fuga
        // limpia). Variables lazy (las crea scr_jinna_negatouch_hit): sin
        // tocar el Create de ningun personaje. current_time en ms, mismo
        // patron de cadencia que scr_parry.
        if(variable_instance_exists(id, "jinnaNegaGrace") && jinnaNegaGrace > 0)
                jinnaNegaGrace--;

        if(variable_instance_exists(id, "jinnaNegaCharge")
        && jinnaNegaCharge > 0 && jinnaNegaCharge < 100)
        {
                if(!variable_instance_exists(id, "jinnaNegaDecayAt") || current_time >= jinnaNegaDecayAt)
                {
                        jinnaNegaCharge--;
                        jinnaNegaDecayAt = current_time + 500;
                }
        }

        // v4.3 (fix exe): fin del stun SIN I-FRAMES (trampa de una Amelia
        // demonizada). El flag lo pone amelia_trap_trigger cuando la pisa
        // un superviviente; los Step de personaje dejan de rellenar
        // hurttime mientras valga. Aqui se limpia cuando el stun termina
        // (o si ya no hay jugador: salida del nivel, muerte, etc.).
        if(global.noStunIframes && (shockedTimer <= 0 || isDead || !instance_exists(global.player) || global.player.id != id))
                global.noStunIframes = false;
        
        // SALLY CANON v5.4 — ESCUDO GRUPAL (fase duelista): observacion
        // por frame del bit del escudo de ella para re-armar la
        // absorcion de ESTE jugador cuando su escudo se apaga (la
        // absorcion es 1 golpe por ACTIVACION; sin esto, si ella
        // recasteaba el escudo antes de que este jugador recibiera un
        // golpe, el flag quedaba rancio y la nueva activacion no
        // protegia). La variable solo existe en quien ya absorbio una
        // vez (la crea scr_player_hurt): para el resto es gratis.
        if(variable_instance_exists(id, "gsAbsorbDone") && gsAbsorbDone)
        {
                var _gsOn = false;
                
                with(obj_player_puppet)
                {
                        if(character == CHARACTER_SALLY_CANON && sallyShield)
                        {
                                _gsOn = true;
                                break;
                        }
                }
                
                if(!_gsOn)
                        gsAbsorbDone = false;
        }
        
        // If is dead, play dead animation
        if(isDead)
        {
                obj_level.hideFade = 0;
                
                if(redRingTimer > 0)
                {
                        audio_stop_sound(mus_mindfuck);
                        instance_destroy(obj_redring_screen);
                        redRingTimer = 0;
                }
                
                emotion = false;
                isZipline = false;
                isAttacking = false;
                isBoosting = false;
                isHiding = false;
                
                if(global.character == CHARACTER_SALLY || global.character == CHARACTER_SALLY_CANON)
                {
                        isAttacking = false;
                        isSliding = false;
                        
                        if(shieldTimer > 0)
                                shieldTimer = 0;
                }
                
                if(global.character == CHARACTER_CREAM || global.character == CHARACTER_VANILLA)
                {
                        dashing = 0;
                        ringsSpawn = 0;
                }
                
                if(global.character == CHARACTER_AMY_CANON)
                {
                        isDashing = false; // ATAQUE 3: la muerte cancela la acometida
                        isTarotDashing = false; // la muerte cancela el impulso aereo
                        isTarotFloat = false;   // ... y la pasiva del tarot
                        isLightDashing = false; // v5.9: la muerte cancela el light dash
                }
                
                gspd -= min(abs(gspd), acc) * sign(gspd); 
                xspd -= min(abs(xspd), acc) * sign(xspd);
                xspd -= 0.225 * sin(angle);
                return;
        }
        
        // v5.9 — LIGHT DASH (Amy Canon): Z en el aire junto a una linea
        // de anillos. Si scr_light_dash_step() devuelve true, este frame
        // lo controla el dash: se corre el collision igual (sensores y
        // suelo honestos, mismo patron que el early-return de arriba) y
        // scr_light_dash_pose() reaplica posicion + pose rotada DESPUES,
        // porque el collision resetea angle=0 en el aire. En el frame de
        // salida step() devuelve false dejando el impulso en xspd/yspd y
        // la fisica normal sigue su curso en ese mismo frame.
        if(scr_light_dash_step())
        {
                scr_collision_basic();
                scr_light_dash_pose();
                return;
        }
        
        bounceTimer--;
        if(bounceTimer > 0)
        {
                if(isGrounded)
                        bounceTimer = -1;
        }
        
        if(bounceTimer == 0)
        {
                if(global.character != CHARACTER_EXE)
                { 
                        isJumping = false;
                        isSpinning = false;
                }
                
                if(isGrounded)
                {
                        bounceTimer = -1;
                }
        }
        
        // If hurt, play animation
        if(isHurt)
        {
                switch(global.character)
                {
                        case CHARACTER_EXE:
                                switch(global.exeCharacter)
                                {
                                        case EXE_ORIGINAL:
                                                isAttacking = false;
                                                break;
                                                
                                        case EXE_CHAOS:
                                                isAttacking = false;
                                                if(slimeTimer > 0)
                                                        slimeTimer = 0;
                
                                                if(stuckTimer > 0)
                                                {
                                                        canMove = true;
                                                        stuckTimer = 0;
                                                }
                        
                                                stuckDashTimer = 0;
                                                break;
                                                
                                        case EXE_EXETIOR:
                                                isAttacking = false;
                                                isStomping = false;
                                                break;
                                                
                                        case EXE_EXELLER:
                                                isAttacking = false;
                                                break;
                                }
                                break;
                                
                        case CHARACTER_TAILS:
                                attackAfter = 0;
                                break;
                                
                        case CHARACTER_CREAM:

                        case CHARACTER_VANILLA: // igual que Cream
                                dashing = 0;
                                ringsSpawn = 0;
                                break;
                        
                        case CHARACTER_SALLY:
                        
                        case CHARACTER_SALLY_CANON:
                                isAttacking = false;
                                isSliding = false;
                                break;
                        
                        case CHARACTER_AMY_CANON:
                                isDashing = false; // ATAQUE 3: recibir dano cancela la acometida
                                isLightDashing = false; // v5.9: el dano cancela el light dash
                                break;
                }
                
                gspd = 0;
                
                if(xspd > -1 && xspd < 1 && isGrounded)
                        isHurt = false;
                
                if(xspd > 0)
                        xspd -= 0.06;
                else
                        xspd += 0.06;
                        
                yspd += 0.08;
                isBoosting = false;
                emotion = false;
                return;
        }
        
        // v62 ITEM BOX v2 — ticks de las dos rewards con duracion. Van ANTES
        // del isBoosting (independientes: las botas NO son el boost Kaf).
        // electricShieldTimer: el escudo electrico de la caja (2.5 s, 1 s
        // mas que el 60*1.5 de Eggman — pedido de la duena). Se apaga solo:
        // sin break visual. bootsTimer: Power Sneakers clasico de Sonic:
        // TOPE de carrera +3 y aceleracion x1.5 con CONTROL TOTAL (el
        // jugador frena cuando quiere — NO la carrera forzada del Kaf).
        // La estela de fantasmas reusa el effectTime existente (el mismo
        // mecanismo de ghosts que ya usan los 22 personajes en sus Draw).
        if(variable_instance_exists(id, "electricShieldTimer") && electricShieldTimer > 0)
                electricShieldTimer--;
        
        if(variable_instance_exists(id, "bootsTimer") && bootsTimer > 0)
        {
                bootsTimer--;
                
                if(effectTime <= 0)
                        effectTime = 16;
                
                // v69 (BOTAS): fin del Power Sneakers — apagar el loop
                // snd_speedboost y devolverle el volumen a la musica del
                // nivel (metodo anti-camping: CleanUp gain restore). Corre
                // SOLO en el frame exacto de la expiracion (bootsTimer
                // acaba de llegar a 0): ni antes ni despues.
                if(bootsTimer <= 0)
                {
                        audio_stop_sound(snd_speedboost);
                        scr_music_unduck();
                }
        }

        // v103 (CAJAS SHRINK/GROW) — ticks de los dos tamaños. La caja los
        // fija (net_state_game, equipo contrario / rompedor) y AQUI duran:
        // el 50% de escala, +50% de dano y el bloqueo del grow se leen en
        // vivo desde scr_wss_draw / scr_player_hurt / obj_camera. FIN por
        // MORIBUNDO ("si muere o queda moribundo el efecto acaba" — regla
        // de la duena): la muerte real la cubre scr_player_instakill (el
        // muerto no corre este tick), la moribunda de Rouge/Kris/Vanilla
        // si pasa por aqui tirada — guard con variable_instance_exists
        // (leccion v71: solo esos personajes declaran moribundaState).
        // Sin sonido de fin: la vuelta de tamano se ve sola (escala + camara).
        if(variable_instance_exists(id, "shrinkTimer") && shrinkTimer > 0)
        {
                if(variable_instance_exists(id, "moribundaState") && moribundaState > 0)
                        shrinkTimer = 0;
                else
                        shrinkTimer--;
        }

        if(variable_instance_exists(id, "growTimer") && growTimer > 0)
        {
                if(variable_instance_exists(id, "moribundaState") && moribundaState > 0)
                        growTimer = 0;
                else
                        growTimer--;
        }

        // v71 ITEM BOX v3 — tick del ESCUDO DE BURBUJA (shieldTimer) para el
        // RESTO de personajes: Sally/SallyCanon/Rouge NO pasan por aquí (sus
        // specials scr_sally_special L275 / scr_rouge_special L912 ya llevan
        // el ciclo completo con matices propios — demonizado, recarga
        // shieldRechrage — y un segundo tick los agotaría al DOBLE de
        // velocidad). El de la CAJA solo dura y expira (patrón exacto del
        // eléctrico de arriba).
        if(variable_instance_exists(id, "shieldTimer") && shieldTimer > 0
        && global.character != CHARACTER_SALLY
        && global.character != CHARACTER_SALLY_CANON
        && global.character != CHARACTER_ROUGE)
                shieldTimer--;
        
        if(isBoosting)
        {
                if(effectTime <= 0)
                        effectTime = 16;
                        
                if(global.character == CHARACTER_KNUX || global.character == CHARACTER_ROUGE)
                {
                        isGliding = false;

                        if(isStuck)
                        {
                                canMove = true;
                                isStuck = false;
                        }
                }
                else if(global.character == CHARACTER_SALLY || global.character == CHARACTER_SALLY_CANON)
                {
                        if(shieldTimer > 0)
                                shieldTimer = 0;
                }
                else if(global.character == CHARACTER_EGGMAN)
                {
                        if(shieldRechrage < 0)
                                shieldRechrage = -(60 * 1.5);
                                
                        isAttacking = false;
                }
                else if(global.character == CHARACTER_AMY_CANON)
                {
                        isDashing = false; // ATAQUE 3: un booster cancela la acometida
                }
                
                if(global.character == CHARACTER_EXE && global.exeCharacter == EXE_CHAOS)
                {
                        stuckTimer = 0;
                        stuckDashTimer = 0;
                }
                
                if(isGrounded)
                {
                        gspd = 12 * image_xscale;
                        gspd -= 0.125 * sin(angle);
                        xspd = gspd * cos(angle);
                        yspd = gspd * -sin(angle);
                }
                return;
        }
        
        if(global.character > CHARACTER_EXE)
        {
                // v98 (item 5, pedido de la duena: «el LMS si esta activa ya
                // no se activara el anti Camp para los supervivientes (la que
                // aparece esa cosa hay que los ralentiza ya que no tiene
                // logica si solo queda 1)»): con el Show Fuerte (LMS) activo
                // el anti-camp NO corre — ni cuenta el tiempo parado (con
                // uno solo el "camping" es simplemente jugar la final: la
                // cosa que lo ralentiza no tiene sentido ahi). El aviso que
                // ya este en pantalla se apaga solo (obj_player_warning/
                // Draw_75 mira global.lmsActive).
                if(obj_netclient.lvlId != 8 && !isDead && revivalTimes < 2 && global.timeMinutes >= 1 && !global.lmsActive)
                {
                        if(++chunkTimer % 60 == 0)
                        {
                                var _newX = x-480/2;
                                var _newY = y-270/2;
                        
                                if(rectangle_in_rectangle(_newX, _newY, _newX + 480, _newY + 270, chunkX, chunkY, chunkX + 480, chunkY + 270) == 0)
                                {
                                        if(instance_exists(obj_player_warning))
                                                obj_player_warning.moved = true;
                                
                                        chunkX = _newX;
                                        chunkY = _newY;
                                        chunkTimer = 0;
                                }
                        }
                
                        if(chunkTimer == 20 * 60)
                                instance_create_depth(0, 0, 0, obj_player_warning);
                }
        }
        
        // Balancing
        if(isGrounded && abs(xspd) <= 0 && !(obj_player_sensorBL.coll && obj_player_sensorBR.coll))
        {
                var sensor = obj_player_sensorBL.coll ? obj_player_sensorBL : (obj_player_sensorBR.coll ? obj_player_sensorBR : undefined);
                if(sensor != undefined)
                {
                        var _result = false;
                        var _dir = 1;
                        
                        with(sensor)
                        {
                                if(sensor == obj_player_sensorBR)
                                {
                                        for(var i = -8; i < 8; i++)
                                        {
                                                var _met = false;
                                                for(var j = 0; j < 16; j++)
                                                {
                                                        if(place_meeting(x + i, y + j, obj_floor_parent))
                                                        {
                                                                _met = true;
                                                                break;
                                                        }
                                                }
                                        
                                                if(_met)
                                                        continue;
                                        
                                                _result = true;
                                                _dir = sign(i);
                                                break;
                                        }
                                }
                                else
                                {
                                        for(var i = 8; i > -8; i--)
                                        {
                                                var _met = false;
                                                for(var j = 0; j < 16; j++)
                                                {
                                                        if(place_meeting(x + i, y + j, obj_floor_parent))
                                                        {
                                                                _met = true;
                                                                break;
                                                        }
                                                }
                                        
                                                if(_met)
                                                        continue;
                                        
                                                _result = true;
                                                _dir = sign(i);
                                                break;
                                        }
                                }
                        }
                        
                        isOnEdge = _result;
                        edgeDir = _dir >= 0 ? 1 : -1;
                }
        }
        else
                isOnEdge = false;
        
        // Emotions
        // (v abrazo: los estados del ABRAZO COMBINADO (AMY_CANON_HUG y
        // SONIC_HUGGED, ver scr_amy_hug.gml) tambien mantienen emotion a
        // true; sin esto este reset lo mataba cada frame y el abrazo se
        // rompia solo a la frame siguiente)
        if((state != IDLE && state != EMOTION1 && state != EMOTION2 && state != EMOTION3 && state != AMY_CANON_HUG && state != SONIC_HUGGED && (((global.character != CHARACTER_AMY && global.character != CHARACTER_AMY_CANON) && global.character != CHARACTER_SALLY && global.character != CHARACTER_SALLY_CANON) || state != 15)) && emotion)
                emotion = false;
                
        if(state == IDLE && keyboard_check_pressed(global.KeyIdle))
        {
                if((global.character == CHARACTER_AMY || global.character == CHARACTER_AMY_CANON))
                        image_index = 53;
                else
                        image_index = 48;
        }
        
        if(global.playerControls && !emotion && !isOnEdge)
        {
                if(keyboard_check_pressed(global.KeyEm1))
                {
                        if(state == IDLE)
                        {
                                if(global.character != CHARACTER_EXE || taunt1)
                                {
                                        image_index = 0;
                                        state = EMOTION1;
                                        emotion = true;
                                }
                        }
                        
                        var play = true;
                        for(var i = 46; i < array_length(global.net_snds); i++)
                        {
                                if(audio_is_playing(global.net_snds[i]))
                                {
                                        play = false;
                                        break;
                                }
                        }
                        
                        if(global.character == CHARACTER_EXE && play && taunt1)
                        {
                                switch(global.exeCharacter)
                                {
                                        case EXE_ORIGINAL:
                                                emotionSnd = audio_play_sound(snd_exe_taunt, 0, false);
                                                net_sound_emit(snd_exe_taunt);
                                                break;
                                                
                                        case EXE_CHAOS:
                                                var snd = choose(snd_chaos_pizza, snd_chaos_vineboom);
                                                emotionSnd = audio_play_sound(snd, 0, false);
                                                net_sound_emit(snd);
                                                break;
                                                
                                        case EXE_EXETIOR:
                                                snd = choose(snd_exetior_taunt1, snd_exetior_taunt2, snd_exetior_taunt3);
                                                emotionSnd = audio_play_sound(snd, 0, false);
                                                net_sound_emit(snd);
                                                break;
                                                
                                        case EXE_EXELLER:
                                                emotionSnd = audio_play_sound(snd_exeller_taunt3, 0, false);
                                                net_sound_emit(snd_exeller_taunt3);
                                                break;

                                        // v1 (D.I.B.): "You really thought you could
                                        // leave me behind? How foolish!"
                                        case EXE_JINNA:
                                                emotionSnd = audio_play_sound(snd_jina_taunt1, 0, false);
                                                net_sound_emit(snd_jina_taunt1);
                                                break;
                                }
                        }
                }
                else if(keyboard_check_pressed(global.KeyEm2))
                {
                        if(state == IDLE)
                        {
                                if(global.character != CHARACTER_EXE || taunt2)
                                {
                                        image_index = 0;
                                        state = EMOTION2;
                                        emotion = true;
                                }
                        }
                        
                        var play = true;
                        for(var i = 46; i < array_length(global.net_snds); i++)
                        {
                                if(audio_is_playing(global.net_snds[i]))
                                {
                                        play = false;
                                        break;
                                }
                        }
                        
                        if(global.character == CHARACTER_EXE && play && taunt2)
                        {
                                switch(global.exeCharacter)
                                {
                                        case EXE_ORIGINAL:
                                                var snd = choose(snd_exe_taunt, snd_exe_taunt1);
                                                emotionSnd = audio_play_sound(snd, 0, false);
                                                net_sound_emit(snd_exe_taunt);
                                                break;
                                                
                                        case EXE_CHAOS:
                                                snd = choose(snd_chaos_taunt, snd_chaos_taunt2);
                                                emotionSnd = audio_play_sound(snd, 0, false);
                                                net_sound_emit(snd);
                                                break;
                                                
                                        case EXE_EXETIOR:
                                                snd = choose(snd_exetior_taunt1, snd_exetior_taunt2, snd_exetior_taunt3);
                                                emotionSnd = audio_play_sound(snd, 0, false);
                                                net_sound_emit(snd);
                                                break;
                                                
                                        case EXE_EXELLER:
                                                snd = choose(snd_exeller_taunt1, snd_exeller_taunt2);
                                                emotionSnd = audio_play_sound(snd, 0, false);
                                                net_sound_emit(snd);
                                                break;

                                        // v1 (D.I.B.): "You thought you escaped the
                                        // nightmare, but the nightmare followed you."
                                        case EXE_JINNA:
                                                emotionSnd = audio_play_sound(snd_jina_taunt2, 0, false);
                                                net_sound_emit(snd_jina_taunt2);
                                                break;
                                }
                        }
                }
                else if(keyboard_check_pressed(global.KeyEm3))
                {
                        if(state == IDLE)
                        {
                                // ABRAZO COMBINADO (interaccion especial): si esta
                                // jugando Amy Canon y hay un Sonic abrazable cerca
                                // (ni caminando ni en plena accion), el EMOTE 3 se
                                // convierte en EL ABRAZO con el sprite combinado.
                                // scr_amy_hug_try_start devuelve false si no hay
                                // nada que abrazar y entonces sale el emote normal.
                                if(global.character == CHARACTER_AMY_CANON && scr_amy_hug_try_start())
                                {
                                        // el abrazo ya empezo (estado AMY_CANON_HUG,
                                        // emotion = true, snap a su lado)
                                }
                                else
                                {
                                        image_index = 0;
                                        state = EMOTION3;
                                        emotion = true;
                                }
                        }
                        
                        var play = true;
                        for(var i = 46; i < array_length(global.net_snds); i++)
                        {
                                if(audio_is_playing(global.net_snds[i]))
                                {
                                        play = false;
                                        break;
                                }
                        }
                        
                        if(global.character == CHARACTER_EXE && play)
                        {               
                                switch(global.exeCharacter)
                                {
                                        case EXE_ORIGINAL:
                                                emotionSnd = audio_play_sound(snd_exe_laugh, 0, false);
                                                net_sound_emit(snd_exe_laugh);
                                                break;
                                                                                                
                                        case EXE_EXETIOR:
                                                emotionSnd = audio_play_sound(snd_exetior_laugh, 0, false);
                                                net_sound_emit(snd_exetior_laugh);
                                                break;
                                                
                                        case EXE_CHAOS:
                                                var snd = choose(snd_chaos_taunt, snd_chaos_taunt2);
                                                emotionSnd = audio_play_sound(snd, 0, false);
                                                net_sound_emit(snd);
                                                break;
                                                
                                        case EXE_EXELLER:
                                                emotionSnd = audio_play_sound(snd_exeller_laugh, 0, false);
                                                net_sound_emit(snd_exeller_laugh);
                                                break;

                                        // v4.6: la emocion/taunt de Metal Amy ya tiene
                                        // risa (antes quedaba muda: su case no existia)
                                        case EXE_METALAMY:
                                                emotionSnd = audio_play_sound(snd_metal_laugh, 0, false);
                                                net_sound_emit(snd_metal_laugh);
                                                break;

                                        // v21: el emoticono 3 de Jinna queda MUDO a
                                        // peticion de la duena (la linea snd_jina_taunt3
                                        // — su dialogo — molestaba). La animacion
                                        // (spr_jinna_emotion3) sale igual; los
                                        // emoticonos 1 (A) y 2 (S) conservan su voz.
                                        case EXE_JINNA:
                                                break;
                                }
                        }
                }
        }
        
        // Move on ground
        if(isGrounded)
    {                   
                isJumping = false //Disable jumping flag
                
                if(global.playerControls && canLookDown && keyboard_check(global.KeyDown))
                {
                        if(gspd == 0) //Crouch down
                        {
                                isLookingDown = true;
                                gspd = 0;
                        }
                        else if(abs(gspd) >= 2 && !isSpinning && canSpin) //Activate spinning
                        {
                                audio_play_sound(snd_spin, 0, false);
                                net_sound_emit(snd_spin);
                                isSpinning = true;
                        }
                }
        
                //Look up
                if(global.playerControls && canLookUp && keyboard_check(global.KeyUp) && gspd == 0)
                {
                        isLookingUp = true;
                        gspd = 0;
                }
                
                // Actual movement
                if(!isSpinning)
                {
                        if(!isLookingDown && !isLookingUp)
                        {
                                // v62 ITEM BOX v2 (botas): tope y aceleracion efectivos.
                                // Solo mientras bootsTimer > 0: maxHSpeed+3 (de 11 a 14) y
                                // acc x1.5 — Power Sneakers clasico, control total. El cap se
                                // calcula una vez por frame ANTES de leer la input.
                                var _capH = maxHSpeed;
                                var _acc = acc;
                                if(variable_instance_exists(id, "bootsTimer") && bootsTimer > 0)
                                {
                                        _capH = maxHSpeed + 3;
                                        _acc = acc * 1.5;
                                }
                                
                                if(global.playerControls && keyboard_check(global.KeyLeft))
                                {
                                        if(gspd < 0)
                                                image_xscale = -1;
                                                
                                    if (gspd > 0)
                                    {
                                        gspd -= 0.5;
                                        if (gspd <= 0)
                                            gspd = -0.5;
                                    }
                                    else if (gspd > -_capH)
                                    {
                                        gspd -= _acc;
                                        if (gspd <= -_capH)
                                            gspd = -_capH;
                                    }
                                }
                                else if (global.playerControls && keyboard_check(global.KeyRight))
                                {
                                        if(gspd > 0)
                                                image_xscale = 1;
                                                
                                    if (gspd < 0)
                                    {
                                        gspd += 0.5;
                                        if (gspd >= 0)
                                            gspd = 0.5;
                                    }
                                    else if (gspd < _capH)
                                    {
                                        gspd += _acc;
                                        if (gspd >= _capH)
                                            gspd = _capH;
                                    }
                                }
                                else
                                {
                                        // Deceleration
                                        gspd -= min(abs(gspd), acc) * sign(gspd); 
                                }
                        }
                }
                else //Spinning (rolling)
                {
                        if(global.playerControls && keyboard_check(global.KeyLeft) && gspd > 0)
                        {
                                gspd -= 0.125;
                                
                                if(gspd <= 0)
                                        isSpinning = false;
                        }
                        else if(global.playerControls && keyboard_check(global.KeyRight) && gspd < 0)
                        {
                                gspd += 0.125;
                                
                                if(gspd >= 0)
                                        isSpinning = false;
                        }
                        
                        gspd -= min(abs(gspd), 0.0234375) * sign(gspd);
                }
                
                // So some shit when spinnin
                if(!isSpinning)
                {                       
                        // so that player couldnt go up big slopes
                        gspd -= 0.125 * sin(angle);
                        xspd = gspd * cos(angle);
                        yspd = gspd * -sin(angle);
                }
                else
                {
                        // when spinning its smaller so that player could go up slopes easier and gain speed downhill
                        gspd -= 0.225 * sin(angle);
                        xspd = gspd * cos(angle);
                        yspd = gspd * -sin(angle);
                }
                
                if(gspd == 0)
                        isSpinning = false;
        }
        
        specialFunc(); //Call special function so that character can do custom abilities
        
        // v4.9 — COYOTE TIME: en el suelo el contador se rellena; en el
        // aire se gasta 1 por frame. El bloque de salto (abajo) lo acepta
        // si todavia queda. Mata los saltos falsos: te pasas del borde un
        // instante y el Z que apretaste "ya no vale". Va DESPUES de
        // specialFunc a proposito: los especiales aereos que consumen Z
        // (vuelo de Tails, planeo de Knux, DJ de Fleetway) leen el valor
        // del frame anterior y ceden el input a la ventana de salto.
        if(isGrounded)
                coyoteTimer = PLAYER_COYOTE_FRAMES;
        else if(coyoteTimer > 0)
                coyoteTimer--;
        
        // In Air
        if(!isGrounded)
        {
                angle = 0; //Always reset angle in air
                
                if(global.playerControls) // Deccelerate when in air
                {
                        if(keyboard_check(global.KeyLeft))
                        {
                                image_xscale = -1;
                                xspd -= acc * 2;
                        }
                        else if(keyboard_check(global.KeyRight))
                        {
                                image_xscale = 1;
                                xspd += acc * 2;
                        }
                }       
                
                if (yspd < 0 && yspd > -4) // Apply friction
                {
                        if(abs(xspd) > 0)
                        {
                                var d = ceil(xspd / 0.125);
                                xspd -= (d / 256);
                        }
                }
        }
        
        // Jump — en el suelo, o EN EL AIRE dentro de la ventana coyote
        // (v4.9): acaba de dejar el borde y todavia cae (yspd >= 0; nunca
        // en pleno ascenso de un salto real: eso lo bloquea !isJumping y
        // los propios 10 frames de la ventana). En tirolina no: su salto
        // lo lleva el sistema de la tirolina. El mismo bloque y los
        // mismos guards de siempre: solo se abre la puerta del aire.
        if(global.playerControls && keyboard_check_pressed(global.KeyA) && !isJumping
        && (isGrounded || (coyoteTimer > 0 && yspd >= 0 && !isZipline)))
        {
                if(global.character == CHARACTER_EXE || global.character == CHARACTER_KNUX || (global.character == CHARACTER_AMY || global.character == CHARACTER_AMY_CANON) || global.character == CHARACTER_ROUGE || global.character == CHARACTER_KRIS)
                {
                        if(isAttacking)
                                return;
                }
                
                // SONIC: no salta mientras pega, ni mientras carga el spindash
                // (abajo + Z da revolucadas, no salta; ver scr_sonic_special).
                if(global.character == CHARACTER_SONIC && (isAttacking || isSpinCharging))
                        return;

                // AMELIA v2.6 (spindash de su placa TTB): no salta
                // mientras carga (abajo + Z da revolucadas, no salto;
                // ver scr_amelia_special).
                if(global.character == CHARACTER_AMELIA && isSpinCharging)
                        return;

                // ROUGE v13 (spindash, reglas de Sonic): igual que
                // Sonic/Amelia — abajo + Z da revolucadas, no salta
                // (ver scr_rouge_special).
                if(global.character == CHARACTER_ROUGE && isSpinCharging)
                        return;
                
                // SALLY CANON v5.4 (fase duelista): igual que Amelia,
                // no salta mientras carga el spindash (abajo + Z da
                // revolucadas; ver scr_sally_special).
                if(global.character == CHARACTER_SALLY_CANON && isSpinCharging)
                        return;
                

                // v2.2 (TTB): METAL no salta en pleno dash (la electro si
                // deja: es un campo pasivo alrededor).
                if(global.character == CHARACTER_METAL && metalDashing > 0)
                        return;
                
                // v2.2 (TTB): BLAZE no salta en la pose de disparo.
                if(global.character == CHARACTER_BLAZE && shootPose > 0 && isGrounded)
                        return;
                // CREAM/VANILLA (original del juego): no saltan
                // mientras invocan anillos.
                if((global.character == CHARACTER_CREAM || global.character == CHARACTER_VANILLA) && ringsSpawn > 0)
                        return;

                // VANILLA V2: en paciencia/moribunda no salta (quieta
                // e inmune). OJO: pacienciaState/moribundaState SOLO
                // existen en obj_vanilla — esta lectura debe ir en su
                // propia linea gated, NUNCA mezclada con la rama de
                // Cream de arriba (obj_cream no las define y leerlas
                // ahi crashea: bug v2.1.2, "Cream salto y tiro error").
                if(global.character == CHARACTER_VANILLA && (pacienciaState > 0 || moribundaState > 0))
                        return;
                
                audio_play_sound(snd_jump, 0, false);
                net_sound_emit(snd_jump);
                isGrounded = false;
                
                // v5.3 — SALTO EN BOLA: saltar ya NO mata la rodadura.
                // Antes este "isSpinning = false" rompia la habilidad:
                // un despegue por pendiente conservaba el estado SPIN y
                // la velocidad, pero el SALTO te devolvia a la animacion
                // de salto y al aterrizar ibas DE PIE, como si el
                // spindash se hubiera "perdido" (cancelacion prematura
                // de la habilidad). Ahora la regla es una sola y sale del
                // motor: SI ESTABAS EN BOLA, EL SALTO NO TE SACA DE LA
                // BOLA — mismo empujon vertical (jumpForce), misma
                // ventana coyote, y al aterrizar SIGUES RODANDO con la
                // velocidad que llevaras (fidelidad al manejo moderno:
                // Sonic MAX y compagnie tratan el spin como estado que
                // el salto no interrumpe).
                // Por que es seguro: "isSpinning en el aire" YA era un
                // estado legal del motor (rodar y despegarte de una
                // subida). La animacion prioriza SPIN sobre JUMP, la
                // pasiva de repeler el salto/rodadura del EXE ya cubria
                // (isJumping || isSpinning), el estado SPIN ya viaja por
                // red para las rodaduras, y los especiales aereos que
                // consumen Z (vuelo de Tails, planeo de Knux, vuelo de
                // Cream) apagan isSpinning al activarse ellos mismos.
                // El drop dash de Sonic ya NO arma desde un salto en
                // bola (gate !isSpinning en scr_sonic_special): ese
                // vuelo ya ES la habilidad.
                isJumping = true;
                justJumped = true;
                image_index = 0;
                xspd -= jumpForce * sin(angle);
                yspd = -jumpForce * cos(angle);
                
                // v4.9: el salto consumio la ventana coyote (si la uso)
                coyoteTimer = 0;
        }
}