# CAVE Hub

Propuesta de soporte digital para **CAVE Group** (Valparaíso, Chile): corresponsales P&I (Cave & Cía.), liquidadores CMF (Cave Liquidadores), e-Claims y Cave Traducciones.

> Todo el contenido usa **datos ficticios**. Ningún caso, monto, buque o cliente corresponde a datos reales de CAVE.

## Contenido

| Carpeta | Qué es |
| --- | --- |
| [`design-system/`](design-system/index.html) | Design system basado en la identidad pública de cavegroup.cl: colores del grupo y sub-marcas por empresa, tipografía (Montserrat), componentes, reglas de datos y voz. |
| [`mvp/`](mvp/index.html) | Prototipo navegable "CAVE Hub": panel de control, casos con copiloto, mapa de riesgos de Chile, agente de contexto, bandeja de correos con aprobación, inteligencia de siniestros, desarrollo de negocio y gobierno de datos. |
| [`reportes/`](reportes/reporte-clubes-ejemplo.html) | Ejemplo de reporte trimestral de inteligencia de siniestros para clubes P&I (en inglés, anonimizado). |
| [`docs/`](docs/) | Contexto de la industria y oportunidades. |

## Cómo verlo

Son archivos HTML autocontenidos (sin build). Abre `mvp/index.html` en el navegador. El mapa funciona sin internet; el "mapa base detallado" y la fuente Montserrat se cargan desde internet si hay conexión.

Para publicarlo con GitHub Pages: Settings → Pages → Deploy from branch → `main` / root. Quedaría en `/mvp/`.

## Principios

- **Confidencialidad primero:** datos por club separados, solo agregados anónimos (mínimo 5 casos de 3 clubes) en productos de inteligencia, sin datos personales.
- **Humano en el circuito:** ningún informe o correo externo sale sin aprobación de un ejecutivo.
- **Trazabilidad:** toda cifra y respuesta del agente cita su fuente.

## Video

`video/cave-hub-video.mp4` (52 s, 1080p): recorrido en motion design por la plataforma. `composicion.html` es la animación (función `render(t)`), `render.js` la exporta cuadro a cuadro con Playwright y `musica.py` genera la música original.
