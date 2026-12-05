# Prestamos-06

[![CI](https://github.com/andreshern7/Prestamos-06/actions/workflows/ci.yml/badge.svg)](https://github.com/andreshern7/Prestamos-06/actions/workflows/ci.yml)

Laboratorio 6 de Ingenieria de Software II: pruebas unitarias, TDD, dobles de prueba,
pruebas de integracion y cobertura sobre el dominio de prestamo de equipos.

## Stack

| Pieza | Herramienta | Uso |
|---|---|---|
| Framework de pruebas | pytest 9.2 | Ejecuta las pruebas y muestra cuales pasan y cuales fallan |
| Libreria de dobles | unittest.mock (biblioteca estandar) | Mocks con `create_autospec` y verificacion de llamadas |
| Cliente HTTP con JSON | httpx 0.28 | Cliente del adaptador `DisponibilidadEquiposHttp` y `response.json()` |
| Servidor HTTP de prueba | pytest-httpserver 1.2 | Servidor HTTP real en localhost para las pruebas de integracion |
| Cobertura | coverage.py con pytest-cov 7.1 | Reporte en terminal y en HTML |

## Estructura

```
domain/   reglas del negocio y contratos (sin red ni base de datos)
data/     adaptadores hacia afuera (cliente HTTP)
tests/    pruebas unitarias y de integracion
```

## Comando único de pruebas

Instala las dependencias y ejecuta todas las pruebas. Es el mismo comando que usa el pipeline de CI:

```bash
pip install -r requirements.txt && pytest
```

## Comandos (Windows, PowerShell)

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt

# Todas las pruebas
pytest

# Cobertura de domain y data, en terminal y en HTML (carpeta htmlcov/)
pytest --cov=domain --cov=data --cov-report=term-missing --cov-report=html
start htmlcov\index.html
```

En Linux o macOS se activa el entorno con `source .venv/bin/activate` y se abre el reporte con
`open htmlcov/index.html` o `xdg-open htmlcov/index.html`.
