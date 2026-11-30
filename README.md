# Orla de 1.º DAW 2026/27

Web de la clase de **Entornos de Desarrollo** (IES Doñana). Cada tarjeta de la orla es un fichero
de la carpeta `alumnado/` y ha llegado a este repositorio con un **pull request**.

**La orla publicada:** https://antvazcar.github.io/daw-orla-2627/

## Cómo añadir tu tarjeta

1. Haz un **fork** de este repositorio.
2. En tu fork, crea una rama `tarjeta-TU-USUARIO`.
3. Copia `alumnado/_plantilla.txt` como `alumnado/TU-USUARIO.txt` (tu usuario de GitHub, tal cual) y rellénalo.
4. Commit, push de la rama y abre un **pull request** hacia `antvazcar/daw-orla-2627`, rama `main`.
5. Espera a que la comprobación automática salga en verde y a que el profesor acepte el PR.

## Normas

- Solo se toca **tu** fichero. Un pull request que cambie otros ficheros no se acepta.
- El nombre del fichero tiene que ser exactamente tu usuario de GitHub.
- Nada de datos personales que no quieras que vea todo el mundo: esta web es pública.

## Cómo funciona por dentro

Cada vez que entra algo en `main`, GitHub Actions ejecuta `scripts/generar.py`, que lee los ficheros
de `alumnado/`, construye la página y la publica con GitHub Pages. En los pull requests solo
comprueba que tu fichero está bien escrito.
