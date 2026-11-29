/// @description General movement

// FASE 2 (modo al caer): mientras dura usa su fisica propia (el motor
// de scr_sally_canon_fase2); no corre, no salta, no ataca y es inmune
// a todo el dano (guard en scr_player_hurt).
if(fase2State != SALLY_CANON_F2_OFF)
{
        scr_sally_canon_fase2();
}
else if(shockedTimer <= 0)
{
        scr_move_basic();
}
else
{
        isBoosting = false;
        isLookingDown = false;
        isLookingUp = false;
        isAttacking = false;
        isJumping = false;
        isSliding = false;
        
        // DUELISTA: el stun corta la carga del spindash (si no, al salir
        // del stun con ABAJO ya soltado salia disparada sin querer)
        if(isSpinCharging)
        {
                isSpinCharging = false;
                spinCharge = 0;
                
                if(spinRevSnd != -1)
                        audio_stop_sound(spinRevSnd);
        }
        
        gspd -= min(abs(gspd), acc) * sign(gspd); 
        xspd -= min(abs(xspd), acc) * sign(xspd); 
        shockedTimer--;
        hurttime = global.noStunIframes ? 0 : 60 * 2;
}

scr_collision_basic();

if(reviveObj != noone)
{
        reviveObj.x = x;
        reviveObj.y = y - 40;
        reviveObj.master_id = obj_netclient.nid;
}

if(redRingTimer > 0)
{
        if(redRingTimer == 1)
        {
                audio_stop_sound(mus_mindfuck);
                instance_destroy(obj_redring_screen);
        }
        
        redRingTimer--;
}

if(hurttime > 0)
        hurttime--;
        
if(hurttime > 0)
        return;

if(hp <= 0 && revivalTimes < 2)
        return;
        
if(isAttacking && image_index <= 2)
        return;

// FASE 2 pt4: todavia levantandose, sin contacto de puppets
if(fase2State == SALLY_CANON_F2_PT4)
        return;

var list = ds_list_create();
scr_attack_place_puppets(list); // v103: wrap con el filtro SHRINK (scr_player_hurt.gml)

for(var i = 0; i < ds_list_size(list); i++)
{
        var inst = list[| i];
        if(inst.isDemonized && inst.visible && (inst.state == JUMP || inst.state == SPIN) && !isAttacking)
        {
                if(inst.character == CHARACTER_EGGMAN || (inst.character == CHARACTER_AMY || inst.character == CHARACTER_AMY_CANON) || inst.character == CHARACTER_SALLY || inst.character == CHARACTER_SALLY_CANON)
                        continue;
                        
                if(revivalTimes >= 2)
                        continue;
                        
                if(inst.character == CHARACTER_EXE && inst.exeCharacter == 1 && inst.slimeMode)
                        continue;
                        
                var isPussy = shieldTimer > 0;
                var dirX = -sign(inst.x - x) * 3;
                // exeSource=true: daño de un ataque del lado EXE (parry puede negarlo)
                scr_player_hurt(20, dirX, -4, snd_hurt, spr_blood2, false, true);
                        
                if(hp <= 0 && inst.revivalTimes >= 2)
                {
                        var pak = cpacket_tcp(PacketType.CLIENT_MERCOIN_BONUS, true);
                        buffer_write(pak, buffer_u16, inst.master_id);
                        buffer_write(pak, buffer_u8, 4);
                        send_server_tcp(pak);
                }
                        
                if(isPussy)
                {
                        global.player.isHurt = true;
                        global.player.isJumping = false;
                        
                        global.player.isGrounded = false;
                        global.player.isSpinning = false;
                        global.player.isLookingDown = false;
                        global.player.isLookingUp = false;
                        
                        global.player.xspd = dirX;
                        global.player.yspd = -4;
                }
                        
                if(inst.character == CHARACTER_EXE)
                        scr_exe_checkwin();
                        
                obj_level.bloodFade = 0.4;
                        
                var buffer = cpacket_tcp(PacketType.CLIENT_STATS_REPORT);
                buffer_write(buffer, buffer_u8, 2);
                buffer_write(buffer, buffer_u16, inst.master_id);
                buffer_write(buffer, buffer_u16, 20);
                buffer_write(buffer, buffer_u16, hp);
                send_server_tcp(buffer);
        }
}

ds_list_destroy(list);
