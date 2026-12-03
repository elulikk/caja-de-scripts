@echo off
setlocal enabledelayedexpansion

:: Establecer la carpeta donde se encuentra el .bat como raiz
set "ROOT_DIR=%~dp0"
cd /d "%ROOT_DIR%"

echo ======================================================
echo Explorando subcarpetas y moviendo archivos a la raiz...
echo ======================================================
echo.

:: Recorrer todos los archivos en subdirectorios
:: 'dir /s /b /a-d' lista todos los archivos recursivamente (excluyendo carpetas)
for /f "delims=" %%f in ('dir /s /b /a-d') do (
    set "FILE_PATH=%%f"
    set "FILE_DIR=%%~dpf"
    set "FILE_NAME=%%~nxf"
    
    :: Solo actuar si el archivo NO esta ya en la carpeta raiz
    if /i "!FILE_DIR!" NEQ "%ROOT_DIR%" (
        
        :: Evitar que el script intente moverse a si mismo si estuviera en una subcarpeta
        if /i "%%f" NEQ "%~f0" (
            
            :: Comprobar si el archivo ya existe en el destino para no sobreescribir
            if not exist "!FILE_NAME!" (
                echo Moviendo: "%%~nxf" desde "%%~pf"
                move "%%f" . >nul
            ) else (
                echo [AVISO] El archivo "!FILE_NAME!" ya existe en la raiz. Saltando...
            )
        )
    )
)

echo.
echo ======================================================
echo Borrando subcarpetas vacias...
echo ======================================================
echo.

:: Borrar carpetas vacias de forma recursiva (empezando por las mas profundas)
for /f "delims=" %%d in ('dir /ad /b /s ^| sort /r') do (
    :: 'rd' solo borrara la carpeta si esta vacia
    rd "%%d" 2>nul
    :: rd no marca error si la carpeta tiene archivos: se mira si de verdad desaparecio
    if not exist "%%d\" (
        echo Carpeta vacia eliminada: "%%~pd%%~nd"
    )
)

echo.
echo ======================================================
echo Proceso finalizado.
echo ======================================================
pause
