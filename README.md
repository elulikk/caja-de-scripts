# Caja de scripts

Scripts sueltos de Windows y Python que fui armando para el día a día del taller y la compu.
Cada uno se explica solo y no necesita instalar nada.

Página: https://elulikk.github.io/tiniebla/caja-de-scripts/

| Script | Qué hace |
|---|---|
| [`windows/AplanarCarpetas.bat`](windows/AplanarCarpetas.bat) | Trae a la carpeta del `.bat` todos los archivos de sus subcarpetas y borra las subcarpetas que quedan vacías. |
| [`windows/Firewall-Block-via-Context-Menu.reg`](windows/Firewall-Block-via-Context-Menu.reg) | Suma al clic derecho de cualquier `.exe` un menú para bloquearle la entrada, la salida o las dos en el Firewall de Windows, y para quitar esas reglas. |
| [`windows/Firewall-Quitar-Menu.reg`](windows/Firewall-Quitar-Menu.reg) | Saca ese menú del clic derecho (no toca las reglas ya creadas). |
| [`python/matrixstyle.py`](python/matrixstyle.py) | Lluvia de caracteres verdes tipo Matrix en la consola. Ctrl+C para salir. |

## Ojo antes de usar

- **AplanarCarpetas.bat** mueve archivos de verdad. Copialo a la carpeta que querés aplanar y ejecutalo ahí, nunca en el escritorio ni en una carpeta del sistema. Si dos archivos se llaman igual, deja el primero y avisa del segundo sin pisar nada. Los nombres con `!` no se mueven (limitación de `cmd` con expansión retardada).
- **Los `.reg`** modifican el registro (`HKEY_CLASSES_ROOT\exefile`). Doble clic, aceptás el aviso de Windows y listo. Cada acción del menú pide permisos de administrador.
- **matrixstyle.py** necesita Python 3 y una consola con colores ANSI (Windows Terminal o la consola de Windows 10/11).

San Martín de los Andes, Argentina
