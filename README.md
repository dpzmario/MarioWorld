# MarioWorld

Auto clicker básico en Python.

## Requisitos

- Python 3.9+
- Dependencias de `requirements.txt`

```bash
pip install -r requirements.txt
```

## Uso

```bash
python autoclicker.py --interval 0.1 --button left
```

Atajos:
- **F8**: activar/desactivar el click automático.
- **F9**: salir.

> Nota: este script utiliza `pynput` y requiere permisos de accesibilidad en macOS/Linux según tu entorno.

## Crear un .exe en Windows

1. Instala las dependencias de desarrollo:

```bash
pip install -r requirements-dev.txt
```

2. Genera el ejecutable (también puedes usar el script `build_windows.bat`):

```bash
pyinstaller --onefile --name autoclicker autoclicker.py
```

El ejecutable quedará en la carpeta `dist`.
