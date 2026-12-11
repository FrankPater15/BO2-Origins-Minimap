"""Pruebas automáticas del mod (sin abrir el juego).

Uso:  python -m unittest discover -s pruebas -v
"""
import hashlib
import os
import re
import struct
import unittest
import zipfile

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MOD = os.path.join(RAIZ, "mods", "zm_minimapa")
GSC = os.path.join(MOD, "scripts", "zm", "zm_tomb", "minimapa_lui.gsc")
LUA = os.path.join(MOD, "ui_mp", "t6", "zombie", "hudtimerzombie.lua")
IWD = os.path.join(MOD, "mod.iwd")
IMG_MOD = os.path.join(MOD, "images")
IMG_RAIZ = os.path.join(RAIZ, "images")

# Imágenes que el juego dibuja en sus propios menús (Opciones, Sonido, lobby).
# Reemplazarlas cambia esos menús: el mod no debe traerlas.
PROHIBIDAS = {
    "menu_mp_pip_outline", "menu_mp_pip_blue", "menu_mp_pip_green",
    "menu_mp_pip_red", "menu_mp_pip_yellow", "menu_mp_pip_white",
}

# Materiales del propio juego que el mod usa sin reemplazar su imagen.
DEL_JUEGO = re.compile(r"^(white|specialty_\w+)$")

# Material -> imagen cuando el nombre no coincide.
IMAGEN_DE = {
    "menu_lobby_icon_twitter": "icon_twitter",
    "menu_lobby_icon_facebook": "icon_facebook",
    "zombies_rank_5": "hud_zombierank_5",
    "zombies_rank_3_ded": "hud_zombierank_3_ded",
    "zombies_rank_4_ded": "hud_zombierank_4_ded",
    "zombies_rank_5_ded": "hud_zombierank_5_ded",
}


def leer(ruta):
    with open(ruta, encoding="utf-8", errors="replace") as f:
        return f.read()


def sin_comentarios_lua(s):
    s = re.sub(r"--\[(=*)\[.*?\]\1\]", "", s, flags=re.S)
    return re.sub(r"--[^\n]*", "", s)


def sin_cadenas(s):
    return re.sub(r'"(?:\\.|[^"\\\n])*"|\'(?:\\.|[^\'\\\n])*\'', '""', s)


def materiales_lua():
    return set(re.findall(r'"((?:menu|icon|zombies|hud)_[a-z0-9_]+)"', leer(LUA)))


def precaches_gsc():
    return set(re.findall(r'precacheshader\(\s*"([^"]+)"\s*\)', leer(GSC)))


def iwis(carpeta):
    return {f[:-4] for f in os.listdir(carpeta) if f.endswith(".iwi")}


def sha(ruta):
    with open(ruta, "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()


class Imagenes(unittest.TestCase):
    def test_no_reemplaza_imagenes_de_menus(self):
        for carpeta in (IMG_MOD, IMG_RAIZ):
            malas = iwis(carpeta) & PROHIBIDAS
            self.assertFalse(malas, f"{carpeta} trae imágenes de menús del juego: {malas}")

    def test_lua_y_gsc_no_usan_imagenes_de_menus(self):
        usadas = materiales_lua() | precaches_gsc()
        self.assertFalse(usadas & PROHIBIDAS, usadas & PROHIBIDAS)

    def test_cada_material_tiene_su_imagen(self):
        disponibles = iwis(IMG_MOD)
        for m in materiales_lua() | precaches_gsc():
            if DEL_JUEGO.match(m):
                continue
            self.assertIn(IMAGEN_DE.get(m, m), disponibles, f"falta la imagen de {m}")

    def test_no_sobran_imagenes(self):
        usadas = {IMAGEN_DE.get(m, m) for m in materiales_lua() | precaches_gsc()}
        sobrantes = iwis(IMG_MOD) - usadas
        self.assertFalse(sobrantes, f"imágenes que nadie usa: {sobrantes}")

    def test_material_del_lua_esta_precargado(self):
        faltan = {m for m in materiales_lua() if not DEL_JUEGO.match(m)} - precaches_gsc()
        self.assertFalse(faltan, f"el GSC no precarga: {faltan}")

    def test_cabecera_iwi_valida(self):
        for nombre in sorted(iwis(IMG_MOD)):
            with self.subTest(nombre):
                ruta = os.path.join(IMG_MOD, nombre + ".iwi")
                with open(ruta, "rb") as f:
                    cab = f.read(32)
                self.assertEqual(cab[:3], b"IWi")
                self.assertEqual(cab[3], 0x1B, "versión IWi de BO2")
                ancho, alto = struct.unpack_from("<HH", cab, 6)
                for lado in (ancho, alto):
                    self.assertTrue(lado and lado & (lado - 1) == 0, f"{lado} no es potencia de 2")
                self.assertGreaterEqual(os.path.getsize(ruta), 32 + ancho * alto)

    def test_carpetas_images_iguales(self):
        self.assertEqual(iwis(IMG_MOD), iwis(IMG_RAIZ))
        for n in iwis(IMG_MOD):
            self.assertEqual(sha(os.path.join(IMG_MOD, n + ".iwi")),
                             sha(os.path.join(IMG_RAIZ, n + ".iwi")), n)


class Paquete(unittest.TestCase):
    def test_iwd_igual_a_los_archivos_sueltos(self):
        with zipfile.ZipFile(IWD) as z:
            nombres = set(z.namelist())
            self.assertIn("ui_mp/t6/zombie/hudtimerzombie.lua", nombres)
            esperados = {"images/%s.iwi" % n for n in iwis(IMG_MOD)}
            self.assertEqual(nombres - {"ui_mp/t6/zombie/hudtimerzombie.lua"}, esperados)
            for n in nombres:
                with self.subTest(n):
                    suelto = os.path.join(MOD, *n.split("/"))
                    with open(suelto, "rb") as f:
                        suelto_b = f.read()
                    dentro = z.read(n)
                    if n.endswith(".lua"):  # git puede cambiar los saltos de línea
                        dentro, suelto_b = dentro.replace(b"\r\n", b"\n"), suelto_b.replace(b"\r\n", b"\n")
                    self.assertEqual(dentro, suelto_b)

    def test_mod_json(self):
        import json
        with open(os.path.join(MOD, "mod.json"), encoding="utf-8") as f:
            datos = json.load(f)
        self.assertTrue(datos)


class Codigo(unittest.TestCase):
    def _balance(self, texto, nombre):
        pila, pares = [], {")": "(", "]": "[", "}": "{"}
        for i, c in enumerate(texto):
            if c in "([{":
                pila.append((c, i))
            elif c in pares:
                self.assertTrue(pila and pila[-1][0] == pares[c],
                                f"{nombre}: '{c}' sin abrir en la línea {texto.count(chr(10), 0, i) + 1}")
                pila.pop()
        self.assertFalse(pila, f"{nombre}: quedan sin cerrar {pila[:3]}")

    def test_gsc_balanceado(self):
        t = sin_cadenas(re.sub(r"/\*.*?\*/", "", re.sub(r"//[^\n]*", "", leer(GSC)), flags=re.S))
        self._balance(t, "GSC")

    def test_lua_balanceado(self):
        self._balance(sin_cadenas(sin_comentarios_lua(leer(LUA))), "Lua")

    def test_lua_bloques_cerrados(self):
        t = sin_cadenas(sin_comentarios_lua(leer(LUA)))
        palabras = re.findall(r"\b(function|if|do|repeat|end|until)\b", t)
        abiertos = sum(p in ("function", "if", "do") for p in palabras)
        # 'while ... do' y 'for ... do' ya cuentan por su 'do'
        self.assertEqual(abiertos, palabras.count("end"), "function/if/do y end no cuadran")
        self.assertEqual(palabras.count("repeat"), palabras.count("until"))

    def test_gsc_funciones_llamadas_existen(self):
        t = leer(GSC)
        definidas = set(re.findall(r"^(\w+)\s*\(", t, flags=re.M))
        llamadas = set(re.findall(r"\b(?:thread\s+)?(mml_\w+)\s*\(", t))
        self.assertFalse(llamadas - definidas, f"funciones sin definir: {llamadas - definidas}")

    def test_lua_sin_globales_accidentales(self):
        t = sin_cadenas(sin_comentarios_lua(leer(LUA)))
        # asignación a nombre suelto al inicio de línea, sin 'local' ni tabla
        sueltas = re.findall(r"^\s*([a-z]\w*)\s*=[^=]", t, flags=re.M)
        locales = set(re.findall(r"\blocal\s+(?:function\s+)?([\w\s,]+)", t))
        declaradas = {n.strip() for g in locales for n in g.split(",")}
        params = {n.strip() for g in re.findall(r"function[\w\s.:]*\(([^)]*)\)", t) for n in g.split(",")}
        bucles = set(re.findall(r"\bfor\s+([\w\s,]+?)\s+(?:=|in)\b", t))
        bucle = {n.strip() for g in bucles for n in g.split(",")}
        malas = set(sueltas) - declaradas - params - bucle
        self.assertFalse(malas, f"posibles globales sin 'local': {malas}")


if __name__ == "__main__":
    unittest.main()
