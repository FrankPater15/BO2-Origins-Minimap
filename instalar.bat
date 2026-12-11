@echo off
setlocal
rem Instala el minimapa de Origins en %LOCALAPPDATA%\Plutonium\storage\t6
rem y borra las imagenes de versiones viejas que cambiaban los menus del juego.

set "T6=%LOCALAPPDATA%\Plutonium\storage\t6"
set "AQUI=%~dp0"

if not exist "%AQUI%mods\zm_minimapa\mod.iwd" (
  echo No encuentro mods\zm_minimapa junto a este archivo. Descomprime todo el zip primero.
  pause & exit /b 1
)
if not exist "%T6%" (
  echo No encuentro %T6%. Abre Plutonium una vez y vuelve a intentarlo.
  pause & exit /b 1
)
tasklist /fi "imagename eq plutonium-bootstrapper-win32.exe" | find /i "plutonium" >nul && (
  echo Cierra el juego antes de instalar.
  pause & exit /b 1
)

rem Imagenes de versiones anteriores que el juego usa en Opciones y Sonido
for %%F in (menu_mp_pip_outline menu_mp_pip_blue menu_mp_pip_green menu_mp_pip_red) do (
  if exist "%T6%\images\%%F.iwi" del /q "%T6%\images\%%F.iwi"
  if exist "%T6%\mods\zm_minimapa\images\%%F.iwi" del /q "%T6%\mods\zm_minimapa\images\%%F.iwi"
)

robocopy "%AQUI%mods\zm_minimapa" "%T6%\mods\zm_minimapa" /e /njh /njs /nfl /ndl >nul
if errorlevel 8 goto fallo
robocopy "%AQUI%images" "%T6%\images" *.iwi /njh /njs /nfl /ndl >nul
if errorlevel 8 goto fallo

echo.
echo Listo. En Zombies abre la consola y escribe:  loadmod zm_minimapa
pause
exit /b 0

:fallo
echo No se pudieron copiar los archivos.
pause
exit /b 1
