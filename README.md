# Te Ayudo · Registro de pacientes

App web de un solo archivo para anotar las visitas diarias y las constantes vitales de los pacientes, y descargar el PDF del mes con el formato de las hojas de Te Ayudo.

- **Para usarla:** abrir `te-ayudo.html` en el navegador (Chrome, Edge o Safari). Funciona sin internet.
- **Datos:** se guardan solo en el navegador del aparato donde se usa. No se envían a ningún servidor. En **Ajustes → Copia de seguridad** se guarda y se recupera una copia.
- **Ejemplo:** `ejemplo-pdf.pdf` (paciente inventada).

## Estructura

| Archivo | Qué es |
|---|---|
| `te-ayudo.html` | La app lista para usar (generada) |
| `src/app.html` | Código fuente de la app |
| `src/logo.jpg` | Logo de Te Ayudo |
| `vendor/` | jsPDF 2.5.1 y jsPDF-AutoTable 3.8.2 (licencia MIT) |
| `build.py` | Junta todo en `te-ayudo.html` |

## Cambiar la app

1. Editar `src/app.html`.
2. Ejecutar `python3 build.py`.
