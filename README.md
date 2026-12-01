# GRIT ENGINE A8 — 0.1.0-alpha
Tony C. Ware · Atari XL/XE · Base de integración

Esta entrega inicia la extracción del banco real de Vórtice 6. No es todavía un motor modular autónomo ni una release jugable certificada. No modifica el repositorio original.

## Preparación en Linux
Instalar git, python3, python3-pip, python3-venv, cc65, gcc y make. Para las herramientas audiovisuales: Pillow, numpy, scipy, ffmpeg y, opcionalmente, Playwright. Consultar upstream/banco/GUIA.md para compilar libatari800 y run8.

```
bash install.sh main
python3 -m unittest discover -s tests -v
```
El instalador importa el banco y los fuentes de referencia sin sobrescribir una importación existente, y registra el commit exacto. Se puede indicar un SHA en vez de main. Revisar la licencia importada antes de redistribuir recursos.

## Arquitectura objetivo
- Núcleo: VBI/DLI, doble buffer PMG, scroll y asignación de sprites por bandas.
- Juego: colisiones, proyectiles, oleadas, jefes y dificultad como módulos parametrizables.
- Sistema: entrada, POKEY, HUD, cine, cargador común.
- Herramientas: generadores, empaquetadores y análisis headless.

El código original queda en upstream/banco/plantilla/motor_vortice6.s. La extracción futura debe preservar el comportamiento y las restricciones de memoria, no introducir llamadas por cuadro innecesarias. El build.sh histórico del banco NO es un build universal; consultar los scripts de upstream/referencia para la compilación original.

## Herramienta nueva
`python3 tools/pack.py -o juego.xex --entry 0x2000 0x2000:main.bin`
Empaqueta segmentos XEX no solapados y añade RUNAD. No admite segmentos INITAD múltiples ni cargadores especiales. Para disco y cartucho se conservan los empaquetadores originales, aún específicos del juego.

## Validación pendiente
Compilar la referencia con ca65/ld65, comprobar sus binarios contra originales, ejecutar PAL/NTSC y los tres formatos, extraer módulos por separado y repetir las pruebas tras cada extracción. No se ha ejecutado el emulador ni compilado el motor en esta entrega; solo se han ejecutado cinco pruebas unitarias del nuevo empaquetador.
