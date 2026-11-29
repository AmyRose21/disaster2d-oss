// v104: si la sala cambia en medio de un zoom, devolverle el dibujo al
// motor ANTES de que la camara muera (el flag de la superficie es GLOBAL:
// sin esto la siguiente sala naceria sin presentacion). Gemelo en CleanUp.
if(zoomPresentOwned)
	application_surface_draw_enable(true);