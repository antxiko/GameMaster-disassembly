#!/usr/bin/env python3
"""EL CONTENIDO de la web de este juego: lo unico que es de este juego.

jekyll.py y make_web.py son la maquinaria y no llevan dentro el nombre de
ningun juego: lo leen de aqui.
"""

NOMBRE = "Konami's Game Master"
EDITOR = 'Konami'
ANIO = 1986
REPOSITORIO = 'https://github.com/antxiko/GameMaster-disassembly'

CODIGO = 10522
DATOS = 5862
DENSIDAD = 22.1
ESTILO = '\n:root{--tinta:#cfd0d4;--suave:#83868f;--fondo:#000;--panel:#0c0e13;--linea:#23262e;\n  --rojo:#ff897d;--cyan:#65dbef;--verde:#3eb849;--oro:#ded087}\n@media (prefers-color-scheme:light){:root{--tinta:#191a1e;--suave:#5a5d66;--fondo:#e9e7e1;\n  --panel:#f7f6f2;--linea:#d0cdc5;--rojo:#b23f34;--cyan:#1c6b7c;--verde:#2b7734;--oro:#8a7420}}\n:root[data-theme="dark"]{--tinta:#cfd0d4;--suave:#83868f;--fondo:#000;--panel:#0c0e13;\n  --linea:#23262e;--rojo:#ff897d;--cyan:#65dbef;--verde:#3eb849;--oro:#ded087}\n:root[data-theme="light"]{--tinta:#191a1e;--suave:#5a5d66;--fondo:#e9e7e1;--panel:#f7f6f2;\n  --linea:#d0cdc5;--rojo:#b23f34;--cyan:#1c6b7c;--verde:#2b7734;--oro:#8a7420}\n*{box-sizing:border-box}\nbody{margin:0;background:var(--fondo);color:var(--tinta);padding:0 1.25rem 6rem;\n  font:15px/1.7 ui-monospace,"SF Mono",Menlo,Consolas,monospace}\n.w{max-width:1120px;margin:0 auto}\n.n{max-width:68ch}\nh1,h2,h3,h4{font-weight:400;text-wrap:balance}\na{color:var(--cyan)}\nimg{image-rendering:pixelated;max-width:100%;height:auto;display:block}\nheader.top{display:flex;flex-direction:column;align-items:center;gap:1.5rem;\n  padding:4rem 0 2rem;text-align:center}\nheader.top img{width:min(100%,642px)}\n.claim{max-width:60ch;color:var(--suave);font-size:1.05rem}\n.claim b{color:var(--tinta);font-weight:400}\n.ficha{display:flex;flex-wrap:wrap;justify-content:center;gap:0 1.5rem;width:100%;\n  font-size:12px;letter-spacing:.08em;text-transform:uppercase;color:var(--suave);\n  border-top:1px solid var(--linea);border-bottom:1px solid var(--linea);padding:.85rem 0}\n.ficha b{color:var(--rojo);font-weight:400}\nnav{display:flex;flex-wrap:wrap;gap:1.25rem;justify-content:center;padding:1.25rem 0;\n  font-size:12px;letter-spacing:.08em;text-transform:uppercase}\nnav a{color:var(--suave);text-decoration:none;border-bottom:1px solid transparent}\nnav a:hover,nav a:focus{color:var(--tinta);border-bottom-color:var(--rojo)}\nnav.docs{border-top:1px solid var(--linea);border-bottom:1px solid var(--linea);\n  margin-bottom:1rem}\nsection{margin-top:4.5rem;scroll-margin-top:1rem}\nsection>h2{font-size:1rem;letter-spacing:.1em;text-transform:uppercase;\n  border-left:3px solid var(--rojo);padding-left:.9rem;margin:0 0 1.5rem}\n.cifras{display:grid;gap:1px;background:var(--linea);border:1px solid var(--linea);\n  grid-template-columns:repeat(auto-fit,minmax(160px,1fr))}\n.cifra{background:var(--panel);padding:1.1rem}\n.cifra b{display:block;font-size:1.7rem;color:var(--oro);font-weight:400;\n  font-variant-numeric:tabular-nums;line-height:1.2}\n.cifra span{font-size:11px;letter-spacing:.07em;text-transform:uppercase;color:var(--suave)}\n.hall{border-top:1px solid var(--linea);padding-top:1.75rem;margin-top:2.5rem}\n.hall:first-of-type{border-top:0;padding-top:0;margin-top:0}\n.hall h3{margin:0 0 .75rem;font-size:1.15rem;color:var(--rojo)}\n.hall h4{color:var(--oro);margin:1.5rem 0 .5rem;font-size:.95rem}\n.hall p{margin:0 0 1rem}\npre.asm{background:var(--panel);border-left:2px solid var(--verde);margin:1.25rem 0;\n  padding:1rem 1.1rem;overflow-x:auto;font-size:13px;line-height:1.6;color:var(--tinta)}\n.par{display:grid;gap:1.25rem;grid-template-columns:1fr}\n@media(min-width:820px){.par{grid-template-columns:1fr 1fr}}\n.par figure{margin:0}\ntable{border-collapse:collapse;width:100%;margin:1.25rem 0;font-size:13px;display:block;\n  overflow-x:auto}\nth,td{text-align:left;padding:.5rem .75rem;border-bottom:1px solid var(--linea)}\nth{color:var(--suave);font-weight:400;font-size:11px;letter-spacing:.07em;text-transform:uppercase}\ntd.num{font-variant-numeric:tabular-nums;color:var(--oro)}\n.nivel{margin-top:2rem}\n.nivel h3{margin:0 0 .9rem;font-size:.95rem;letter-spacing:.06em;text-transform:uppercase}\n.nivel em{color:var(--cyan);font-style:normal}\n.sep{color:var(--suave);margin:0 .6rem}\n.rejilla{display:grid;gap:.9rem;grid-template-columns:repeat(auto-fill,minmax(250px,1fr))}\n.rejilla figure{margin:0;background:var(--panel);box-shadow:0 0 0 1px var(--linea)}\n.rejilla figcaption{display:flex;justify-content:space-between;padding:.45rem .65rem;\n  font-size:11px;color:var(--suave);border-top:1px solid var(--linea)}\n.dir{font-variant-numeric:tabular-nums;color:var(--verde)}\nfooter{margin-top:5rem;padding-top:1.5rem;border-top:1px solid var(--linea);\n  color:var(--suave);font-size:12px}\n\n/* Aviso de trabajo en curso: tiene que verse antes que las cifras, porque un\n   100% mal leido hace mas dano que no ponerlo. */\n.aviso{background:#3a2a10;border-left:3px solid var(--oro);margin:1.5rem auto;\n  padding:1rem 1.2rem;max-width:900px;border-radius:4px}\n.aviso p{margin:0;color:var(--tinta);font-size:15px;line-height:1.65}\n.galeria{display:grid;grid-template-columns:repeat(auto-fit,minmax(280px,1fr));\n  gap:1.5rem;margin:1.5rem 0}\n.galeria figure{margin:0}\n.galeria img{width:100%;height:auto;image-rendering:pixelated;\n  border:1px solid var(--linea);border-radius:3px}\n.galeria figcaption{color:var(--suave);font-size:13px;margin-top:.5rem}\naudio{display:block;width:100%;max-width:640px;margin:.75rem 0 1.5rem}\n'
JUEGOS = 28
RUTINAS = 663

PIE_LEGAL = {'es': "<em>Konami's Game Master</em> lo publico Konami en 1986; su numero de catalogo es RC-735 y son 16 KB. No es un juego: es un cartucho de trucos que se enchufa junto a otro y le da vidas o le salta de fase. Todos los derechos sobre el cartucho y sobre los juegos que nombra siguen siendo de sus titulares. Este trabajo es de preservacion, estudio y documentacion, y la imagen del cartucho no se distribuye.", 'en': "<em>Konami's Game Master</em> was published by Konami in 1986; its catalogue number is RC-735 and it is 16 KB. It is not a game: it is a cheat cartridge that plugs in alongside another one and grants it lives or skips its stages. All rights in the cartridge and in the games it names remain with their holders. This is preservation, study and documentation work, and the cartridge image is not distributed."}

PORTADA = {
    'es': dict(
        titulo="Konami's Game Master — desensamblado comentado",
        claim='No es un juego: es el cartucho de trucos de Konami. Se enchufa en la ranura de al lado, <b>reconoce el juego que tiene enfrente</b> y le parchea el arranque en la RAM para quedarse con su interrupción. Es el único cartucho comercial de MSX cuyo trabajo entero consiste en leer y modificar otro cartucho.',
        ficha=['Konami · <b>© Konami 1986</b>', 'Cartucho <b>RC-735</b>, 16 KB', 'MSX1 · <b>página 1</b>', 'Volcado <b>3160911a…</b>'],
        h_num='El cartucho en cifras',
        cifras=[('100 %', 'del binario explicado'), ('22.1 %', 'de instrucciones comentadas'), ('28', 'juegos que reconoce'), ('10.522', 'bytes de código'), ('5.862', 'bytes de datos'), ('0', 'rutinas sin explicar')],
        pie_leg='Esto es trabajo de documentación y preservación: el código sigue siendo de sus autores y de Konami, y la imagen del cartucho no se distribuye.',
        aviso='<b>Aquí no hay ninguna ilustración ni captura.</b> El rótulo y todas las pantallas están <b>dibujados desde los bytes de la ROM</b>, ejecutando en Python el mismo descompresor y los mismos pintores que corre el Z80, y <b>cotejados byte a byte contra la VRAM de openMSX</b>. El listado y las cifras salen del binario y se reproducen con <code>make</code>.',
    ),
    'en': dict(
        titulo="Konami's Game Master — a commented disassembly",
        claim="It is not a game: it is Konami's cheat cartridge. It plugs into the next slot, <b>works out which game is sitting opposite</b> and patches that game's start-up in RAM to take over its interrupt. It is the only commercial MSX cartridge whose entire job is to read and modify another cartridge.",
        ficha=['Konami · <b>© Konami 1986</b>', 'An <b>RC-735</b> 16 KB cartridge', 'MSX1 · <b>page 1</b>', 'Dump <b>3160911a…</b>'],
        h_num='The cartridge in numbers',
        cifras=[('100%', 'of the binary explained'), ('22.1%', 'of instructions commented'), ('28', 'games it recognises'), ('10,522', 'bytes of code'), ('5,862', 'bytes of data'), ('0', 'routines left unexplained')],
        pie_leg='This is documentation and preservation work: the code still belongs to its authors and to Konami, and the cartridge image is not distributed.',
        aviso="<b>There is not one illustration or capture here.</b> The wordmark and every screen are <b>drawn from the bytes of the ROM</b>, by running in Python the same decompressor and the same painters the Z80 runs, and <b>checked byte for byte against openMSX's VRAM</b>. The listing and the numbers come from the binary and are reproducible with <code>make</code>.",
    ),
}

PAGINAS = [
    [('THE-GAME.html', 'EL-JUEGO.html', 'The game', 'El juego',
      'what the game is and how it plays',
      'qu&eacute; es el juego y c&oacute;mo se juega'),
     ('THE-SCREENS.html', 'LAS-PANTALLAS.html', 'The screens', 'Las pantallas',
      'not one of these pictures is a capture',
      'ninguna de estas im&#225;genes es una captura'),
     ('THE-PICTURES.html', 'LAS-IMAGENES.html', 'What the cartridge draws', 'Lo que el cartucho dibuja',
      'every picture drawn from the ROM, with its caption',
      'todas las im&aacute;genes dibujadas desde la ROM, con su pie')],
    [('CURIOSITIES.html', 'CURIOSIDADES.html', 'Curiosities', 'Curiosidades',
      'what turned up when taking it apart, and what is still open',
      'lo que apareci&oacute; al desmontarlo y lo que queda abierto')],
    [('UNDER-THE-HOOD.html', 'POR-DENTRO.html', 'Under the hood', 'Por dentro',
      'getting started, the cartridge, the code and the emulator',
      'empezar, el cartucho, el c&oacute;digo y el emulador')],
]

VIEJAS = {
    'FINDINGS.html': 'CURIOSITIES.html',
    'HALLAZGOS.html': 'CURIOSIDADES.html',
    'GETTING-STARTED.html': 'UNDER-THE-HOOD.html',
    'EMPEZAR.html': 'POR-DENTRO.html',
    'IN-THE-EMULATOR.html': 'UNDER-THE-HOOD.html',
    'EN-EL-EMULADOR.html': 'POR-DENTRO.html',
    'OPEN-QUESTIONS.html': 'CURIOSITIES.html',
    'PREGUNTAS-ABIERTAS.html': 'CURIOSIDADES.html',
    'THE-CARTRIDGE.html': 'UNDER-THE-HOOD.html',
    'EL-CARTUCHO.html': 'POR-DENTRO.html',
    'THE-CODE.html': 'UNDER-THE-HOOD.html',
    'EL-CODIGO.html': 'POR-DENTRO.html',
}

LOGOTIPO = 'rotulo.png'

# Los pies de las imagenes de la galeria: (imagen, pie en castellano, pie en ingles)
GALERIA = [('titulo.png',
  '<b>La pantalla de título</b>, montada paso a paso como la monta el cartucho: los cuatro bloques '
  'comprimidos del fondo, los dos rectángulos de caracteres, el bloque de rótulos con el <code>© '
  'KONAMI 1986</code> que fecha la compilación, y los seis atributos de sprite. Cotejada contra la '
  'VRAM de openMSX: de los 16.384 bytes, el único que discrepa es <b>0x39A9</b>, y no es un error '
  '— es el cursor parpadeando',
  '<b>The title screen</b>, built step by step the way the cartridge builds it: the four '
  'compressed background blocks, the two character rectangles, the label block with the <code>© '
  'KONAMI 1986</code> that dates the build, and the six sprite attributes. Checked against '
  "openMSX's VRAM: of the 16,384 bytes the only one that differs is <b>0x39A9</b>, and it is not a "
  'mistake — it is the cursor blinking'),
 ('menu-modify.png',
  '<b>El MODIFY MODE</b>, que es a lo que se viene: elegir en qué fase empezar y con cuántas '
  'vidas. Las bandas de colores de arriba y abajo no son un dibujo guardado: las escribe un bucle '
  '(0x504E) que repite cada casilla dos veces, del 1 al 15 y vuelta a empezar, cuatro filas '
  'enteras por banda',
  '<b>The MODIFY MODE</b>, which is what you came for: pick the stage to start on and how many '
  'lives. The colour bands top and bottom are not a stored picture: a loop (0x504E) writes them, '
  'repeating each tile twice from 1 to 15 and round again, four whole rows per band'),
 ('arranque-1.png',
  'El menú de arranque, con <b>el puntero de tiza</b> señalando la opción elegida. Los tres '
  'punteros son doce casillas cada uno (0x4FA9, 0x4FB5 y 0x4FC1) que se pintan en el mismo sitio '
  'de la pantalla, y para saber qué eran hubo que dibujarlos: leídos como bytes no dicen nada',
  'The start-up menu, with <b>the chalk pointer</b> aiming at the chosen line. The three pointers '
  'are twelve tiles each (0x4FA9, 0x4FB5 and 0x4FC1) painted in the same spot on screen, and '
  'finding out what they were meant drawing them: read as bytes they say nothing'),
 ('menu-principal.png',
  'El menú de disco y cinta. En la máquina real <b>la mitad de arriba es el juego corriendo</b>: '
  'esta pantalla sólo borra las ocho filas de abajo, y antes se ha llevado la VRAM del juego a la '
  'RAM para devolverla al salir. Aquí sale sobre negro porque no hay juego que poner',
  'The disk and tape menu. On a real machine <b>the top half is the running game</b>: this screen '
  "only clears the bottom eight rows, and the game's VRAM has been carried into RAM beforehand so "
  'it can be restored on the way out. Here it shows on black because there is no game to put'),
 ('menu-self.png',
  'El <b>SELF MODE</b>, el menú de comprobaciones: el patrón de prueba de color y la carga de '
  'pantallas guardadas',
  'The <b>SELF MODE</b>, the test menu: the colour test pattern and loading saved screens'),
 ('menu-modo-ranking.png',
  'El modo <b>RANKING</b>. El cartucho guarda una tabla de récords por juego, la imprime si hay '
  'impresora, y cuando se borra deja los seis puestos con el nombre de la casa: '
  '<code>KONAMI</code>',
  'The <b>RANKING</b> mode. The cartridge keeps a high-score table per game, prints it if there is '
  'a printer, and when cleared leaves all six places under the house name: <code>KONAMI</code>')]
