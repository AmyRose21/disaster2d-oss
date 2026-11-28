isOwner = false;
// v98d: nid del jugador que LANZO este laser. Viaja en el paquete de
// spawn del server desde siempre (net_state_game solo lo usaba para
// calcular isOwner y lo tiraba). Lo necesita: (1) el zap del escudo
// electrico (scr_player_hurt recibe attackerNid: stun EXACTO al dueno
// del laser que rompio el escudo, sin tope de distancia ni estado
// "atacando"); (2) el credito de las cajas item rotas por proyectil
// (obj_itembox manda este nid al server: el DUENO cobra el reward).
// -1 = no conocido (no deberia pasar: el spawn siempre lo trae).
ownerNid = -1;
// v102 (AUDITORIA DE ESCUDOS — laser fantasma): id de la ENTIDAD del
// server que representa ESTE laser concreto (viaja al FINAL del
// paquete de spawn desde el v102). Con 2+ Tails en la partida hay
// hasta 3 lasers en vuelo a la vez y sin este id el cliente solo
// distinguiaba "la primera instancia" (el guard del spawn ignoraba a
// las demas): el 2.o laser de otro Tails era un FANTASMA — invisible,
// sin dano e imposible de parrear. El destroy/deflect del server
// apuntan a ESTA instancia por projId (patron fwId de la flecha de
// Fleetway). -1 = server viejo sin id (fallbacks al de siempre).
projId = -1;
isBreaking = false;
isExe = false;
dmg = 0;
charge = 0;
image_speed = 1.2;

_destroy = function()
{
	if(isBreaking)
		return;
		
	isBreaking = true;
	switch(charge)
	{
		case 0:
			sprite_index = spr_tail_ray_dead;
			break;
			
		case 1:
			sprite_index = spr_tail_ray_dead1;
			break;
			
		case 2:
			sprite_index = spr_tail_ray_dead2;
			break;
			
		case 3:
			sprite_index = spr_tail_ray_dead3;
			break;
			
		case 4:
			sprite_index = spr_tail_ray_dead4;
			break;
			
		case 5:
			sprite_index = spr_tail_ray_dead4;
			break;
	}
	image_speed = 1.2;
	
	// v102: con id conocido se pide el despawn de ESTA instancia
	// (CLIENT_TPROJECTILE_HIT_ID); sin id (server viejo) el paquete
	// sin cuerpo de siempre — el flip/despawn por-primero del server
	// viejo es exacto ahi porque ese server solo sirve a clientes que
	// solo tienen UNA instancia.
	var pk = cpacket_tcp(PacketType.CLIENT_TPROJECTILE_HIT);
	if(projId >= 0)
	{
		pk = cpacket_tcp(PacketType.CLIENT_TPROJECTILE_HIT_ID);
		buffer_write(pk, buffer_u16, projId);
	}
	send_server_tcp(pk);
}