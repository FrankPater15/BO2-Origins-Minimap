<p align="center"><picture><source media="(prefers-reduced-motion: reduce)" srcset="capturas/readme/hero-quieto.webp"><img src="capturas/readme/hero.webp" width="100%" alt="BO2 Origins Minimap: mapa 3D de Origins con una flecha que lo recorre"></picture></p>

<p align="center">
  <a href="https://github.com/FrankPater15/BO2-Origins-Minimap/releases"><img src="capturas/readme/b-descargar.svg" height="46" alt="Descargar"></a>
  <a href="#instalacion"><img src="capturas/readme/b-instalar.svg" height="46" alt="Cómo instalar"></a>
</p>

Minimapa para **Origins** (Black Ops 2 Zombies) en Plutonium T6. Te sigue, gira contigo y muestra el relieve del mapa. Gratis.

> Probado en solitario. El cooperativo está sin comprobar.

<h2><img src="capturas/readme/t-hace.svg" width="100%" alt="Qué hace"></h2>

<table>
  <tr>
    <td width="40%"><img src="capturas/readme/girando.webp" width="100%" alt="El minimapa girando en la partida"></td>
    <td valign="top">

- Minimapa con zoom, giro y puntos cardinales
- Zombis (con marca si están arriba o abajo), Panzer Soldat, compañeros y pies de los robots gigantes
- Generadores G1–G6 con su estado: libre, capturando, tuyo, en peligro o atacado
- Ventajas, Wunderfizz, caja y Pack-a-Punch
- Ilumina la cueva o estructura en la que estás, la cripta y Crazy Place
- Zombis restantes, vida y nombre del lugar
- Mapa grande con leyenda (tecla **M**, se cambia en Controles)

    </td>
  </tr>
</table>

<p align="center"><img src="capturas/readme/detalles.svg" width="100%" alt="Relieve real desde la geometría del nivel. Radar en vivo de zombis y Panzer. Generadores con aviso si los atacan. Mapa completo con la tecla M."></p>

### El mapa grande

![Mapa grande en el juego](capturas/mapa_grande.png)

### Se ilumina donde estás

![Estructuras](capturas/estructuras.png)

### Iconos propios

<p align="center"><img src="capturas/readme/iconos.png" width="100%" alt="Iconos: jugador, zombi, Panzer, caja, generador, Pack-a-Punch, pie de robot, botellas y bastón"></p>

*El mapa grande y la pantalla de controles son capturas del juego; el minimapa que gira también, con fotogramas intermedios añadidos (v0.25). Las estructuras y las animaciones son ilustraciones. Las botellas reciben el logo de cada ventaja dentro del juego.*

<a id="instalacion"></a>

<h2><img src="capturas/readme/t-instalar.svg" width="100%" alt="Instalación"></h2>

**Necesitas:** Black Ops 2 funcionando en [Plutonium](https://plutonium.pw) (T6) y el mapa Origins.

### 1. Descarga

Entra a [**Releases**](https://github.com/FrankPater15/BO2-Origins-Minimap/releases), abre la versión que quieras y descarga el archivo `BO2-Origins-Minimap-vX.zip`.

> No uses el botón verde **Code** ni los archivos *Source code*: traen también archivos de desarrollo.

### 2. Instala

**Lo fácil:** descomprime el zip, cierra el juego y haz doble clic en **`instalar.bat`**. Copia todo en su sitio y borra las imágenes de versiones viejas que cambiaban los menús. Luego salta al paso 3.

**A mano:**

1. Cierra el juego.
2. Pulsa **Windows + R**, pega esto y dale a Enter:
   ```
   %localappdata%\Plutonium\storage\t6
   ```
3. Si ya hay una carpeta `images`, guarda una copia en otro sitio.
4. Abre el zip y copia **`mods`** e **`images`** dentro de `t6`. Si Windows pregunta, acepta combinar y reemplazar.

Van **las dos en `t6`**; no metas `images` dentro de `mods`. Debe quedar así:

```
Plutonium\storage\t6
├── images
│   ├── hud_zombierank_5.iwi
│   └── ... (18 archivos del mod)
└── mods
    └── zm_minimapa
        ├── mod.iwd
        ├── mod.json
        └── ...
```

### 3. Actívalo

1. Abre Plutonium y entra a **Zombies**.
2. En el menú, abre la consola: la tecla a la izquierda del **1** (`~`, `º` o `|`).
3. Escribe `loadmod zm_minimapa` y pulsa Enter.
4. Juega **Origins**, solo o como anfitrión. El minimapa sale arriba a la derecha y **M** abre el mapa grande.

Si al volver a abrir el juego no aparece, repite `loadmod zm_minimapa`.

<h2><img src="capturas/readme/t-tecla.svg" width="100%" alt="Cambiar la tecla del mapa grande"></h2>

Dentro de una partida en Origins: **Esc → Options → Controls → Interact → MAPA GRANDE (MINIMAPA)**. Haz clic, o usa las flechas izquierda y derecha, hasta la tecla que quieras. Se guarda sola y no ofrece teclas que ya uses para otra acción.

![Pantalla de controles](capturas/controles.png)

La opción no sale en el menú principal. Teclas disponibles: M, N, B, H, J, K, L, U, I, O, P, X, F6, F7 y F8.

<details>
<summary>En la v0.25.0 o anteriores</summary>

No existe esa opción. Escribe en la consola `bind M "toggle mm_big 0 1"`; cambia la `M` por otra tecla si quieres.
</details>

<h2><img src="capturas/readme/t-problemas.svg" width="100%" alt="Problemas comunes"></h2>

| Problema | Solución |
|---|---|
| `loadmod` no encuentra el mod | Comprueba que exista `t6\mods\zm_minimapa\mod.iwd`, sin carpetas de más en medio. |
| No sale el minimapa | Repite `loadmod zm_minimapa` en el menú y escribe `set minimapa_lui 1`. Sólo funciona en Origins y para el anfitrión. |
| Mapa en blanco o iconos raros | Falta copiar `images` en `t6\images`. |
| M no abre el mapa | Revisa la tecla en Controles. Si M ya era de otra acción, el mod eligió la siguiente libre. |
| El mapa tiembla al girar | Prueba `set mm_giro 0`, `1`, `2` o `3`. |
| No puedo unirme al grupo o partida de mis amigos | Plutonium sólo deja unirse a partidas con el mismo mod cargado. Escribe `unloadmod` en la consola antes de unirte y `loadmod zm_minimapa` después; o que todos carguen el mod. |
| Iconos del minimapa (botellas, bastón, portal) en los deslizadores de Opciones o Sonido | Venías de la v0.26.1 o anterior: ejecuta `instalar.bat`, o borra `menu_mp_pip_outline.iwi`, `menu_mp_pip_blue.iwi`, `menu_mp_pip_green.iwi` y `menu_mp_pip_red.iwi` de `t6\images` y de `t6\mods\zm_minimapa\images`. |
| Cambiaron tus controles | Plutonium usa controles aparte con un mod cargado; ajústalos una vez. |

<h2><img src="capturas/readme/t-consola.svg" width="100%" alt="Consola"></h2>

| Comando | Efecto |
|---|---|
| `set minimapa_lui 0` / `1` | Oculta / muestra el minimapa |
| `set mm_zoom 1000` | Zoom, de 700 (cerca) a 2500 (lejos); normal 1750 |
| `set mm_big 1` / `0` | Abre / cierra el mapa grande |
| `set mm_giro 0` / `1` / `2` / `3` | Modo de giro, si el mapa tiembla al mover la cámara |

<h2><img src="capturas/readme/t-mas.svg" width="100%" alt="Limitaciones"></h2>

- En cooperativo sólo lo ve el anfitrión.
- Reemplaza, mientras estén instaladas, imágenes del juego que no se usan en partida: las 18 de la carpeta `images` de este repositorio. Pueden verse cambiadas en el menú o el lobby.
- Plutonium usa controles y algunas estadísticas aparte con un mod cargado.

## Desinstalar

Borra `mods\zm_minimapa` y, de `images`, los archivos que tienen el mismo nombre que los de este repositorio. Restaura tu copia si la hiciste.

## Aviso

Proyecto de fans, gratuito y no oficial, sin relación con Activision, Treyarch ni Plutonium. Call of Duty y sus contenidos pertenecen a sus dueños. El trazado se basa en la geometría de Origins; los iconos son dibujos propios, salvo los logos de las ventajas: los muestra el juego desde sus propios archivos y no se incluyen aquí.

## Licencia

[PolyForm Noncommercial 1.0.0](LICENSE) para el código y los iconos propios: puedes usarlo, modificarlo y compartirlo gratis dando crédito, pero **no venderlo ni usarlo con fines comerciales**.

No cubre Call of Duty ni el diseño del mapa Origins, que pertenecen a sus dueños.

## Pruebas

`python -m unittest discover -s pruebas -v` revisa, sin abrir el juego, que cada icono tenga su imagen, que el mod no reemplace imágenes de los menús del juego, que el `.iwd` coincida con los archivos sueltos y que el Lua y el GSC estén bien cerrados. Se ejecutan solas en GitHub con cada cambio.
