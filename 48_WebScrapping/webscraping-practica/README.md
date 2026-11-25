# Charla técnica: Web scraping con Python

## Empezar (un solo paso)

1. Descomprimimos `webscraping-practica.zip`.
2. Abrimos la carpeta y hacemos doble clic en `empezar.bat`. O, desde una terminal dentro de la carpeta:

   ```powershell
   .\empezar.bat
   ```

La primera vez prepara todo solo (un par de minutos con internet) y abre la práctica en el navegador. Las siguientes veces arranca en segundos. Para pararla, cerramos la ventana negra.

Si no tenemos Python, `empezar.bat` lo dice y da el comando para instalarlo:

```powershell
winget install Python.Python.3.12
```

Si Windows avisa de que protege el PC, pulsamos «Más información» y «Ejecutar de todas formas». Con la terminal no aparece el aviso.

### Mac o Linux

```bash
python3 -m venv .venv && .venv/bin/pip install -r requirements-web.txt && .venv/bin/python app.py
```

## Qué hay

| Archivo | Para qué |
|---|---|
| `empezar.bat` | Lo prepara todo y arranca la práctica |
| `app.py` + `web/` | Práctica guiada en el navegador: 12 pasos, unos 30 minutos |
| `bot_playwright.py` | Bot que abre Chrome y pasa de página en página (`quotes.toscrape.com/js`) |
| `scraper.py` | Funciones de scraping que usa la página, y regenera los CSV de `datos/` |
| `datos/` | CSV ya descargados (plan B si falla internet) |
| `requirements-web.txt` | Librerías de la práctica |
| `requirements.txt` | Librerías de la práctica y de los notebooks |
| `01_practica_guiada.ipynb` | La misma práctica, en notebook |
| `02_retos.ipynb` | Retos con pandas para hacer después |
| `03_soluciones.ipynb` | Soluciones de los retos |

## Práctica guiada (≈30 min)

Seguimos los pasos en orden. Cada paso explica qué hacemos y para qué, y al terminar cuenta qué ha pasado.

| Fase | Paso | Qué hace el alumno | Min |
|---|---|---|---|
| Permiso | 1. robots.txt | Lee las reglas de Mercadona y decide qué rutas están permitidas | 3 |
| Pedir | 2. Sitemap | Descarga el sitemap.xml | 2 |
| Contar | 3. Contar productos | Busca dos palabras en los nombres de los productos | 3 |
| Pedir | 4. Página de libros | Descarga una página y ve su HTML | 3 |
| Encontrar | 5 a 8. Selectores | Escribe el selector CSS de título, precio, estrellas y stock | 8 |
| Recorrer | 9. Categoría | Pasa de página con Next hasta que no hay más | 5 |
| Contar | 10. Preguntas | Ordena la tabla de sus libros y responde dos preguntas | 3 |
| Recorrer | 11. Bot (opcional) | Lanza un bot con Chrome sobre una web con JavaScript | 3 |
| Entregar | 12. README | Descarga `README_nombre.md` | 2 |

El progreso se guarda en el navegador: si se recarga la página, sigue donde estaba. «Empezar de cero» está al final de la lista de pasos.

El bot usa el Chrome o el Edge que ya tiene el ordenador. Si no hubiera ninguno:

```powershell
.venv\Scripts\python.exe -m playwright install chromium
```

## Entrega

Al final, el alumno descarga `README_nombre_apellidos.md` (pasos cortos con lo que ha hecho y sus resultados) y lo sube a Teams.

## Retos en Jupyter (opcional)

```powershell
.venv\Scripts\pip.exe install -r requirements.txt
.venv\Scripts\jupyter.exe lab
```

Abrimos `02_retos.ipynb`. Si Jupyter falla con un error de permisos en `AppData\Roaming\jupyter\runtime`:

```powershell
$env:JUPYTER_RUNTIME_DIR = "$env:TEMP\jupyter-runtime"; .venv\Scripts\jupyter.exe lab
```

## Webs que usamos

- **tienda.mercadona.es**: solo `sitemap.xml` y `robots.txt`. No usamos `/api`, que está prohibido.
- **books.toscrape.com** y **quotes.toscrape.com/js**: webs hechas para practicar scraping.

## Reparto de la charla (≈70 min)

| Bloque | Min |
|---|---|
| Teoría: qué es scraping, HTML, robots.txt, legalidad | 15 |
| Práctica guiada en la página | 30 |
| Retos en Jupyter | 15 |
| Entrega y preguntas | 10 |
