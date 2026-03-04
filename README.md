# Proyecto Integrador - Journal y Planificador

Este repositorio contiene la primera entrega del proyecto integrador (Semana 6), enfocada en entorno, control de versiones y logica base en Python.

## 1) Planteamiento del caso de estudio
El archivo `CASO_ESTUDIO.md` describe el problema, el alcance y los datos reales que maneja el proyecto.

## 2) Repositorio y estrategia GitFlow
Ramas sugeridas para el equipo:
- `main`: version estable.
- `develop`: integracion de trabajo.
- `feature/logica-base-journal`: desarrollo del menu y funciones.
- `feature/documentacion-entorno`: README, requerimientos y caso de estudio.

Flujo recomendado:
1. Crear rama `feature/*` desde `develop`.
2. Hacer commits pequenos y descriptivos.
3. Abrir merge request hacia `develop`.
4. Al cerrar sprint, hacer merge de `develop` hacia `main`.

Comandos utiles para evidenciar el historial:
```bash
git log --oneline --graph --all
git branch
```

## 3) Configuracion del entorno
### Clonar
```bash
git clone <URL_DEL_REPOSITORIO>
cd Foro
```

### Crear entorno virtual
Windows (PowerShell):
```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

### Instalar requerimientos
```bash
pip install -r requirements.txt
```

## 4) Ejecutar el script principal
```bash
python Archivo.py
```

Opciones del menu:
- Registrar Pensamiento
- Registrar Gusto
- Registrar Nota de Bienestar
- Ver Promedio de Bienestar
- Ver Resumen del Journal
- Salir
