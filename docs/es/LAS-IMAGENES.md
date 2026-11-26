# Lo que el cartucho dibuja

Debajo de cada imagen está de dónde sale y qué se está viendo.

![La pantalla de título, montada paso a paso como la monta el cartucho: los cuatro bloques comprimidos del fondo, los dos rectángulos de caracteres, el bloque de rótulos con el © KONAMI 1986 que fecha la compilación, y los seis atributos de sprite. Cotejada contra la VRAM de openMSX: de los 16.384 bytes, el único que discrepa es 0x39A9, y no es un error — es el cursor parpadeando](../imagenes/titulo.png)

*<b>La pantalla de título</b>, montada paso a paso como la monta el cartucho: los cuatro bloques comprimidos del fondo, los dos rectángulos de caracteres, el bloque de rótulos con el <code>© KONAMI 1986</code> que fecha la compilación, y los seis atributos de sprite. Cotejada contra la VRAM de openMSX: de los 16.384 bytes, el único que discrepa es <b>0x39A9</b>, y no es un error — es el cursor parpadeando*

![El MODIFY MODE, que es a lo que se viene: elegir en qué fase empezar y con cuántas vidas. Las bandas de colores de arriba y abajo no son un dibujo guardado: las escribe un bucle (0x504E) que repite cada casilla dos veces, del 1 al 15 y vuelta a empezar, cuatro filas enteras por banda](../imagenes/menu-modify.png)

*<b>El MODIFY MODE</b>, que es a lo que se viene: elegir en qué fase empezar y con cuántas vidas. Las bandas de colores de arriba y abajo no son un dibujo guardado: las escribe un bucle (0x504E) que repite cada casilla dos veces, del 1 al 15 y vuelta a empezar, cuatro filas enteras por banda*

![El menú de arranque, con el puntero de tiza señalando la opción elegida. Los tres punteros son doce casillas cada uno (0x4FA9, 0x4FB5 y 0x4FC1) que se pintan en el mismo sitio de la pantalla, y para saber qué eran hubo que dibujarlos: leídos como bytes no dicen nada](../imagenes/arranque-1.png)

*El menú de arranque, con <b>el puntero de tiza</b> señalando la opción elegida. Los tres punteros son doce casillas cada uno (0x4FA9, 0x4FB5 y 0x4FC1) que se pintan en el mismo sitio de la pantalla, y para saber qué eran hubo que dibujarlos: leídos como bytes no dicen nada*

![El menú de disco y cinta. En la máquina real la mitad de arriba es el juego corriendo: esta pantalla sólo borra las ocho filas de abajo, y antes se ha llevado la VRAM del juego a la RAM para devolverla al salir. Aquí sale sobre negro porque no hay juego que poner](../imagenes/menu-principal.png)

*El menú de disco y cinta. En la máquina real <b>la mitad de arriba es el juego corriendo</b>: esta pantalla sólo borra las ocho filas de abajo, y antes se ha llevado la VRAM del juego a la RAM para devolverla al salir. Aquí sale sobre negro porque no hay juego que poner*

![El SELF MODE, el menú de comprobaciones: el patrón de prueba de color y la carga de pantallas guardadas](../imagenes/menu-self.png)

*El <b>SELF MODE</b>, el menú de comprobaciones: el patrón de prueba de color y la carga de pantallas guardadas*

![El modo RANKING. El cartucho guarda una tabla de récords por juego, la imprime si hay impresora, y cuando se borra deja los seis puestos con el nombre de la casa: KONAMI](../imagenes/menu-modo-ranking.png)

*El modo <b>RANKING</b>. El cartucho guarda una tabla de récords por juego, la imprime si hay impresora, y cuando se borra deja los seis puestos con el nombre de la casa: <code>KONAMI</code>*
