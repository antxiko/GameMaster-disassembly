# Por dentro

## Empezar

Este repositorio no trae el cartucho. Trae **lo que hace falta para volver a
generar el listado desde tu propia copia** y comprobar que sale el mismo
binario, byte a byte.

### Lo que necesitas

- **La ROM**, en la raíz y con el nombre `gamemaster.rom`. Es la *European
  Version* de 1986, 16.384 bytes exactos. Su sha256:

      3160911ae025207c80c40630f8ce94f857e7e820c97a437152124def25b0f7ee

- **Python 3** y **pasmo** para reensamblar.
- **openMSX**, sólo si quieres cotejar las imágenes contra la VRAM de verdad.

### Los cuatro comandos

    make comprueba   # que tu ROM es la misma: compara el sha256
    make listado     # traza el flujo y escribe src/gamemaster.asm
    make verify      # reensambla y compara con el original, byte a byte
    make             # todo lo anterior, más sanity y los tests

`make verify` es la prueba que decide si el desensamblado es fiable. Si el
binario reensamblado no da el mismo sha256, el listado miente en alguna parte.

### Lo que el reensamblado NO comprueba

Que salga el mismo binario no dice nada sobre si los bytes están **leídos**
bien: unos gráficos marcados como código dan el mismo fichero, porque los
bytes no cambian, sólo cambia lo que decimos de ellos. Para eso está
`make sanity`, que corre cuatro comprobaciones:

- ninguna zona declarada como datos puede salir como código;
- ningún punto de entrada puede caer dentro de una zona de datos —si las dos
  cosas están declaradas a la vez, una es falsa—;
- **ni un byte del cartucho sin asignar**: los 16.384 tienen que ser código
  alcanzado por el trazado o un rango de datos con nombre y explicación;
- y los rangos declarados se cruzan contra el trazado.

### Las imágenes

    make imagenes    # dibuja las pantallas desde la ROM
    make vram        # las cotea contra la VRAM de openMSX, byte a byte

Ninguna imagen de esta web es una captura. Todas salen de ejecutar en Python
los mismos pasos que ejecuta el Z80: el descompresor de `0x62F7`, el pintor de
rectángulos de `0x7852` y el de rótulos de `0x6294`. `make vram` deja correr el
cartucho en el emulador, vuelca los 16 KB de VRAM y los compara uno a uno con
los que montamos nosotros.

### Cómo está organizado

    src/gamemaster.entries   los puntos de entrada al trazado, con su porqué
    src/gamemaster.nocode    los rangos que NO son código
    src/gamemaster.notes     las anotaciones: etiquetas, comentarios y datos
    src/gamemaster.asm       el listado, GENERADO — no se edita a mano
    tools/                   el trazador, el generador y las comprobaciones
    tests/                   lo que vigila que la documentación no mienta

El listado **se genera**. Todo lo que quieras cambiar va en el `.notes`, que
ancla cada comentario a una dirección: así sobreviven a un retrazado.

### Las herramientas propias de este cartucho

    tools/rle.py          el descompresor de 0x62F7, rehecho en Python
    tools/pantallas.py    decodifica los bloques de rótulos y los enseña
    tools/cadenas.py      recorre los mensajes y mide dónde acaban
    tools/menus.py        saca los trece menús midiendo sobre el código
    tools/graficos.py     monta las pantallas desde la ROM
    tools/coteja_vram.py  las compara con las del emulador

## El cartucho

16 KB en la página 1 (`0x4000`–`0x7FFF`), MSX1. La cabecera `AB` declara **sólo
INIT** (`0x4010`); STATEMENT, DEVICE y TEXT van a cero.

### El problema que tiene que resolver

Y es todo el diseño del cartucho.

**El Game Master vive en la página 1. El juego al que le hace trucos vive
también en la página 1**, en otra ranura. Los dos no pueden estar puestos a la
vez: en cuanto conmutas la ranura para leerle algo al juego, el Game Master
desaparece del mapa de memoria —y con él la instrucción que estaba
ejecutándose—.

Todo lo demás sale de ahí:

1. **Seis bloques de código se copian a la RAM y se ejecutan allí.** Conmutar
   la ranura desde la ROM sería serrar la rama en la que uno está sentado.
2. Lo que está en la ROM y hay que llamar con la otra ranura puesta se llama
   por **CALSLT** (`0x001C`) con la ranura en IY, o por la plantilla de
   `RST 30h` que `0x6AAA` monta en `0xD33E`.
3. Para leer un byte del vecino se usa **RDSLT** (`0x000C`). `0x4CA6` es el
   LDIR entre ranuras: copia BC bytes, uno a uno, porque no hay otra manera.

Al leer el listado hay que tener presente que **las direcciones absolutas de
esos bloques apuntan a donde se ejecutan, no a donde están guardadas**. Un
`jp 0xDA4C` del primer bloque es un salto a su propio byte `0x4C`. El trazador
lleva una directiva, `!reubica`, que le da esa correspondencia; con ella el
trazado pasó del 52,9 % al 60,0 %, y con las entradas de CALSLT que destapó,
al 64,2 %.

Los seis bloques:

| en el listado | se ejecuta en | qué es |
|---|---|---|
| `0x40DE`–`0x419A` | `0xDA00` | el barrido de ranuras buscando un cartucho |
| `0x41A8`–`0x422F` | `0xC000` | el que además reconoce la ROM de disco |
| `0x4264`–`0x426F` | `0xC800` | once bytes: el camino de vuelta desde el juego |
| `0x426F`–`0x4272` | `0xFEDA` | tres bytes: un `jp 0xC800` en un gancho de la BIOS |
| `0x4CCA`–`0x4D17` | `0xD814` | a donde salta el parche metido en el juego |
| `0x4D17`–`0x4E61` | `0xD170` | **el gancho de interrupción** |

### El mapa de la VRAM

No es el de siempre, y leerlo mal descoloca la pantalla entera. Los ocho
registros están en `0x6284` y los escribe `0x6273`:

| registro | valor | qué coloca |
|---|---|---|
| R0 | `0x02` | modo gráfico 2 |
| R1 | `0xE2` | pantalla y sprites de 16x16 |
| R2 | `0x0E` | tabla de nombres en `0x3800` |
| R3 | `0x7F` | **tabla de color en `0x0000`** |
| R4 | `0x07` | **tabla de patrones en `0x2000`** |
| R5 | `0x76` | atributos de sprite en `0x3B00` |
| R6 | `0x03` | patrones de sprite en `0x1800` |
| R7 | `0xE1` | el borde |

**R3 y R4 no son direcciones: son base y máscara**, y salen al revés de lo que
parece. El color acaba abajo, en `0x0000`, y los patrones arriba, en `0x2000`.
Es lo que coloca los cuatro bloques comprimidos del fondo del menú, y está
confirmado contra los registros que el emulador tiene de verdad.

Detrás de esos ocho hay **cuatro bytes más** (`0x628C`: `0E 00 18 06`) que no
lee nadie: el bucle de `0x6279` para a los ocho, y buscadas sus direcciones por
los 16.384 bytes del cartucho no aparece ni una referencia.

### La RAM

El cartucho borra los 8 KB de `0xC000` a `0xDFFF` al arrancar y los usa de
trabajo. Las variables que más importan:

| dirección | qué guarda |
|---|---|
| `0xD12E` | mi ranura · `0xD12F` la del vecino |
| `0xD130` | el gancho de interrupción **del juego**, guardado por el parche |
| `0xD136` | el código de operación: nibble alto qué se hace, bajo sobre qué |
| `0xD300`–`0xD31x` | la cabecera del juego reconocido |
| `0xD31A`, `0xD31B` | la fase y las vidas que ha pedido el usuario |
| `0xD317` | qué trucos hay pedidos |

Y una que hace dos trabajos: **`0xD12D` guarda el volumen del canal C del PSG y
a la vez es el byte bajo del IY** con el que se llama entre ranuras. Se puede
porque CALSLT sólo mira IYh.

### La marca oculta

En los últimos 22 bytes, `0x7FEA`–`0x7FFF`: **RC-735** y 19 bytes de katakana
que dicen 10バイタノシムカートリッジ —«el cartucho para disfrutar diez veces
más»—, que era el eslogan.

El formato lo descubrió **Manuel Pazos**
([@ManuelPazosMSX](https://twitter.com/ManuelPazosMSX)): el título invertido, su
longitud, el número de catálogo en BCD y un `0xAA` de cierre. Esta marca, de
paso, **confirma que el `0xBA` es el alargamiento ー**, que hasta ahora estaba
sin cerrar.

Delante de la marca hay 272 bytes de relleno a `0xFF` (`0x7EDA`–`0x7FEA`): lo
que sobró del cartucho.

## El código

**10.522 bytes de código** trazado (64,2 %) y **5.862 de datos** (35,8 %), que
suman los 16.384 del cartucho: **el 100 % explicado, cero bytes sin asignar**.
663 rutinas, **22,1 % de las instrucciones comentadas** y **ninguna rutina por
debajo del 10 %**.

### Cómo se cuela dentro del juego

Es la idea central, y está en `0x4C76`.

1. Copia los **256 primeros bytes del INIT** del juego a `0xD861`, leyéndolos
   de la otra ranura con RDSLT.
2. Busca en esa copia la secuencia `9B FD`, que es el operando de
   `ld (0xFD9B),hl` —la instrucción con la que el juego instala su rutina de
   interrupción en el gancho H.KEYI de la BIOS—.
3. La sustituye por los cinco bytes de `0x4CB9`. Con el opcode `22` que ya
   había delante, la instrucción pasa de

       22 9B FD        ld (0xFD9B),hl

   a

       22 30 D1        ld (0xD130),hl   ; el gancho del juego, guardado
       CD 14 D8        call 0xD814      ; y el control, para el Game Master

4. Y ejecuta **la copia parcheada, no la original**.

O sea que no parchea el juego: parchea la **copia en RAM de su arranque**. A
partir de ahí se ejecuta una vez por fotograma dentro del juego y puede tocarle
las variables.

Funciona con el catálogo de MSX1 de Konami porque todos esos cartuchos arrancan
igual. Comprobado sobre las 67 ROM de cartucho de la colección: de las 60 de
Konami, **53 llevan esa instrucción** en los 256 bytes de su INIT. Las siete que
no son los seis cartuchos de MSX2 (Vampire Killer, King Kong 2, Hinotori, Ganbare Goemon, Metal Gear y The Treasure of Usas) y la versión europea del propio Game
Master.

### Cómo sabe qué juego tiene al lado

Dos caminos, y el orden importa (`0x5E64`):

**1. La segunda cabecera.** Lee dos bytes de `0x4010` del vecino y los compara
con `AB` y con `CD`. Si es `AB` se trae 19 bytes tal cual; si es `CD`, 21, y
los reparte según un **byte de banderas**: cada `rra` saca un bit que dice si
el campo que viene está o no, y el que no viene se queda con el valor por
defecto de `0x6034`. De las 67 ROM de cartucho de la colección, 17 llevan esa
cabecera: 16 juegos (Soccer y Football son el mismo binario con otro rótulo).

**2. La tabla de firmas.** Para todo lo demás —que es casi todo el catálogo—,
`0x5EF5` **suma los 256 bytes que van de `0x5000` a `0x50FF`** de la ROM del
vecino y busca esa suma de 16 bits en la tabla de `0x5F3A`: 62 entradas de
cuatro bytes que apuntan a 29 cabeceras postizas de 19 bytes, para 28 juegos.
Son 29 y no 28 porque Antarctic Adventure necesita dos, una por cada pareja de
compilaciones suyas, y se diferencian en **un solo byte**.

En los dos casos el resultado acaba en `0xD300` y siguientes, en el mismo
formato: las dos parejas BCD del número de catálogo y detrás los punteros a las
variables del juego en su RAM.

### Los trucos

La tabla de `0x5B02` tiene veintiuna entradas de tres bytes —número de catálogo
y rutina— y es donde vive lo que cada juego necesita de particular. Casi todas
acaban saltando a `0x5D13`, que es el truco universal de tres instrucciones.

Lo que cambia es la cuenta. `0x5E0F` divide entre C por restas y
desplazamientos, y ese C es **cuántas fases tiene el juego**:

| juego | entre | qué escribe |
|---|---|---|
| RC-701 Antarctic Adventure | 10 | la pista, en `0xE0E2`, **con dos tablas** |
| RC-710 / RC-711 Hyper Olympic | 4 | la prueba, y ocho bytes por cartucho |
| RC-713 Magical Tree | 9 | el nivel y **el marcador de partida** |
| RC-717 Hyper Sports 2 | 3 | la prueba |
| RC-718 Hyper Rally | 13 | la etapa y su pareja de bytes |
| RC-721 Sky Jaguar | 8 | no una fase: **una posición** del recorrido |
| RC-727 King's Valley | 15 | la sala, la vuelta y una pareja de la tabla |
| RC-730 Road Fighter | 6 | el recorrido, y limpia la pantalla |

Y dos parejas **comparten rutina**: RC-710 con RC-711 —se distinguen dentro
comparando el número—, y **RC-700 con RC-716**, o sea Athletic Land y Cabbage
Patch Kids.

### Los menús: tres piezas y siempre las mismas

Trece menús, todos montados igual:

    ld hl,<rótulos>      y `call 0x6294` los pinta
    ld hl,<sitios>       dónde puede ponerse el cursor, una fila por línea
    ld b,<N>             cuántas líneas tiene
    call 0x6581          elige, y devuelve en A la elegida
    ...
    call 0x6368          despacha
    <tabla de N punteros>    ← PEGADA al call, dentro del flujo

`0x6368` hace `pop hl` para recoger la dirección de retorno —que es el byte de
después del CALL— y de ahí lee la palabra número A. **La tabla va dentro del
código.** Son catorce, y su tamaño no está contado a ojo: sale del `ld b,N` que
precede al `call 0x6581`. `tools/menus.py` las lee.

### La fuente y los formatos

- **Los rótulos** (`0x6294`): `[dirección de VRAM][caracteres]0xFE`, y `0xFF`
  cierra. Las letras están donde el ASCII, pero **el hueco no es el `0x20`**:
  el `0x00` separa palabras y el `0x40` es el hueco resaltado con el que se
  enmarcan los títulos (`@@MENU@@`).
- **El descompresor** (`0x62F7`): RLE que escribe **directo al puerto del
  VDP**, sin pasar por la BIOS. Cuenta de siete bits, bit 7 puesto son
  literales y a cero una repetición; cuenta cero cierra, y si el byte no era
  cero entero, detrás viene **otra dirección de VRAM y más tiradas**. Ese
  último caso es fácil de pasar por alto y deja la descompresión cortada a la
  primera.
- Los `push hl / pop hl` de en medio no hacen nada: son la espera que el VDP
  necesita entre byte y byte.

### Código al que no llega nadie

Cuatro trozos —`0x6445`, `0x6787`, `0x6904` y `0x6938`— desensamblan a Z80
correcto y encajado: empiezan justo detrás de un `ret` y acaban justo donde
arranca una etiqueta que sí se usa. Pero **no hay ni una referencia de 16 bits
ni un salto relativo que caiga en ellos**, buscados por los 16.384 bytes.

Más dos puertas de dos bytes (`0x5022` y `0x6FB5`), cada una un `ld b,N` puesto
para poder entrar a la rutina de al lado con otro valor, a las que no salta
nadie.

No es el espejismo de leer un operando como opcode, porque no caen dentro de
otra instrucción. Son restos de una compilación anterior: de este cartucho hay
tres.

## En el emulador

### Arrancarlo solo

    "C:/Program Files/openMSX/openmsx.exe" -machine Philips_VG_8020 \
        -cart gamemaster.rom

Sin juego al lado, el cartucho se queda para él: monta su pantalla de título y
espera. `0x4079` lee la línea 7 del teclado y, si esa tecla está pulsada, no
entra al juego aunque lo haya.

### Arrancarlo con un juego

Que es para lo que sirve. Dos ranuras:

    openmsx.exe -machine Philips_VG_8020 \
        -cart gamemaster.rom -cartb <juego>.rom

El Game Master tiene que ir en la ranura **anterior** a la del juego: `0x402A`
calcula la del vecino sumándole 4 a la suya si está en una expandida, y 1 si
no.

### Volcar la VRAM y cotejar las imágenes

Es la comprobación que decide si las pantallas de esta web son las del
cartucho:

    make vram

Lo que hace por dentro:

    GM_SALIDA=work/omsx openmsx.exe -machine Philips_VG_8020 \
        -cart gamemaster.rom -script tools/omsx_vram.tcl
    python3 tools/coteja_vram.py gamemaster.rom 0x4000 work/omsx

`tools/omsx_vram.tcl` no pone ningún punto de ruptura: vuelca los 16.384 bytes
de VRAM y los ocho registros del VDP en cinco instantes por reloj emulado —a
los 8, 12, 16, 20 y 25 segundos—, porque **entre el arranque de la BIOS y el
barrido de ranuras que hace el cartucho, la pantalla de título tarda en
montarse**. El primer volcado que se probó, a los 6 segundos, salía negro
entero.

`tools/coteja_vram.py` compara byte a byte, elige el volcado que más se
parezca, comprueba los registros del VDP y separa las diferencias en dos
grupos: las de direcciones **animadas** —que están declaradas, con quién las
mueve— y las que no. Si aparece una que no está en la lista, sale en rojo con
su dirección.

### Los dos fotogramas

La pantalla de título no está quieta, y por eso un cotejo no puede dar cero
siempre:

- **`0x39A9`**, el cursor: `0x527C` alterna entre `0xAC` y `0xF5` cada `0x8000`
  vueltas del contador de `0xD147`.
- **`0x3B08`–`0x3B17`** y las casillas que los acompañan: `0x52C3` copia los
  atributos de sprite de `0x797F` o los de `0x798F` según el bit 0 de `0xD144`,
  que sube en cada vuelta del bucle del menú. Es el adorno moviéndose.

Un volcado cualquiera cae en uno de los dos fotogramas. Lo que se exige es que
todo lo demás esté a cero.

### Mirar por dentro mientras corre

Las variables que más dicen, en la consola de openMSX:

    debug read memory 0xD12E    ; mi ranura
    debug read memory 0xD12F    ; la del vecino
    debug read memory 0xD301    ; el número de catálogo reconocido
    debug read memory 0xD317    ; qué trucos hay pedidos
    debug read memory 0xD31A    ; la fase pedida
    debug read memory 0xD31B    ; las vidas pedidas

Si `0xD301` está a `0xFF`, el cartucho no ha reconocido nada: o no hay juego al
lado, o su suma no está en la tabla.

Y para ver el momento en el que se cuela:

    debug set_bp 0x4C8F         ; justo antes del cpir que busca el 0x9B
    debug set_bp 0x4C9B         ; y cuando ya lo ha encontrado

Entre esos dos puntos, `0xD861` y siguientes tienen la copia en RAM del
arranque del juego, todavía sin parchear.

## Código compartido con otros cartuchos de Konami

Este desensamblado se ha comparado, instrucción por instrucción, con
todos los demás de Konami de la serie. Cuenta un bloque cuando las
mismas instrucciones, al menos seis desde una etiqueta hasta su `ret`
o su salto sin condición, están en los dos cartuchos; las direcciones
no se miran, porque cambian de un cartucho a otro. De los otros 57,
**30** tienen al menos un bloque en común con este; estos son los
que más comparten:

| Cartucho | Bloques | Instrucciones | Por ejemplo (aquí = allí) |
|---|---:|---:|---|
| [Konami’s Game Master 2](https://antxiko.github.io/GameMaster2-disassembly/es/) | 155 | 2.447 | `lee_las_teclas_de_truco` (0x4F13) = `lee_teclas` |
| [Konami's Synthesizer](https://antxiko.github.io/KonamiSynthesizer-disassembly/es/) | 15 | 177 | `posicion_a_vram` (0x7612) = `nombre_del_punto` |
| [King's Valley II](https://antxiko.github.io/KingsValley2-disassembly/es/) | 9 | 81 | `posicion_a_vram` (0x7612) |
| [Gekitotsu Pennant Race 2](https://antxiko.github.io/PennantRace2-disassembly/es/) | 8 | 68 | 0x6957 = `abre_fichero` |
| [Shalom: Knightmare III](https://antxiko.github.io/Shalom-disassembly/es/) | 8 | 80 | `intercambia_bloques` (0x6871) = `intercambia_ram` |
| [The Pro Yakyuu Gekitotsu Pennant Race](https://antxiko.github.io/PennantRace-disassembly/es/) | 6 | 53 | `escribe_en_disco` (0x6987) |
| [The Maze of Galious](https://antxiko.github.io/MazeOfGalious-disassembly/es/) | 5 | 58 | 0x533B = `columna_del_logotipo` |

La matriz entera, los 58 cartuchos entre sí, está en
[Las rutinas](https://antxiko.github.io/MSX-disassembly-database/es/LAS-RUTINAS.html) de la base de datos de la
serie, con el método y el programa que la mide.
