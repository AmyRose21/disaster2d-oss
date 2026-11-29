// v104 (FIX DEL ZOOM v103) — PRESENTACION MANUAL de la application
// surface MIENTRAS DURA EL ZOOM de las cajas shrink/grow (la historia
// completa en la cabecera del Draw_76). Este evento (Post-Draw) corre
// justo en el punto donde el motor presenta la superficie: con el
// auto-draw apagado (arranque del zoom, Draw_76), LA CAMARA hace el
// mismo draw del motor — draw_surface_stretched al rect de
// application_get_position (el MISMO rect que usa el auto-draw: mismo
// aspect, mismo letterbox en fullscreen). En reposo este evento no
// dibuja NADA (zoomPresentOwned == false: manda el motor, cero riesgo).
// El mapa marijua presenta con su propio shader (crystalcontroller):
// ahi nunca tomamos el mando y aqui TAMPOCO se presenta (skip).
if(!zoomPresentOwned)
	return;

if(instance_exists(obj_marijuna_crystalcontroller))
	return;

var _pr = application_get_position();
draw_surface_stretched(application_surface, _pr[0], _pr[1], _pr[2] - _pr[0], _pr[3] - _pr[1]);