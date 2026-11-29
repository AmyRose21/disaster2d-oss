/// @description General movement
if(shockedTimer <= 0)
{
	scr_move_basic();
}
else
{
	isBoosting = false;
	isLookingDown = false;
	isLookingUp = false;
	isAttacking = false;
	krisAtkVariant = 0;
	isJumping = false;
	gspd -= min(abs(gspd), acc) * sign(gspd);
	xspd -= min(abs(xspd), acc) * sign(xspd);
	shockedTimer--;
	hurttime = global.noStunIframes ? 0 : 60 * 2;
}

// ESCUDO (tecla C): maquina de fases, deteccion de exito y stuneo del
// atacante (patron parry de Sonic — obj_sonic/Step_0). No toca el
// movimiento: el escudo es un estado, no una postura. SOLO en tierra:
// scr_parry_step cancela solo si se va al aire.
scr_parry_step();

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

if(bounceTimer > 0)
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

		var dmg = (isJumping || isSpinning) ? 0 : 20;
		var dirX = -sign(inst.x - x) * 3;
		var dirY = dmg == 0 ? -sign(inst.y - y) * 4 : -4;

		// exeSource=true: daño de un ataque del lado EXE (el escudo de
		// Kris puede negarlo si esta de frente, como el parry de Sonic)
		scr_player_hurt(dmg, dirX, dirY, (isJumping || isSpinning) ? snd_buble : snd_hurt, spr_blood2, true, true);

		if(hp <= 0 && inst.revivalTimes >= 2)
		{
			var pak = cpacket_tcp(PacketType.CLIENT_MERCOIN_BONUS, true);
			buffer_write(pak, buffer_u16, inst.master_id);
			buffer_write(pak, buffer_u8, 4);
			send_server_tcp(pak);
		}

		if(dmg > 0 && hurttime >= 0)
		{
			if(inst.character == CHARACTER_EXE)
				scr_exe_checkwin();

			var buffer = cpacket_tcp(PacketType.CLIENT_STATS_REPORT);
			buffer_write(buffer, buffer_u8, 2);
			buffer_write(buffer, buffer_u16, inst.master_id);
			buffer_write(buffer, buffer_u16, 20);
			buffer_write(buffer, buffer_u16, hp);
			send_server_tcp(buffer);

			obj_level.bloodFade = 0.4;
		}

		if(dmg <= 0 && bounceTimer <= -1)
			bounceTimer = 6;
	}
}

ds_list_destroy(list);