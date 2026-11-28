#!/usr/bin/env bash
# Verifica que el sitio publicado en GitHub Pages sea el correcto (Ruta Local).
#
#   bash .github/scripts/verificar_sitio.sh URL [REF]
#
# 1. Cada archivo de docs/ en REF (por defecto HEAD) debe publicarse idéntico
#    (misma huella SHA-256). Así se confirma que el despliegue terminó.
# 2. La página publicada debe enlazar styles.css y mostrar "Versión N". Así se
#    detecta un contenido roto aunque sea justo lo que está en main (como en B04).
#
# Reintenta cada INTERVALO segundos hasta MAX_ESPERA segundos, porque Pages
# tarda en desplegar. Escribe estado, hora y detalle en $GITHUB_OUTPUT si existe.
set -uo pipefail

URL="${1:?Uso: verificar_sitio.sh URL [REF]}"
REF="${2:-HEAD}"
URL="${URL%/}/"
MAX_ESPERA="${MAX_ESPERA:-600}"
INTERVALO="${INTERVALO:-20}"
export TZ="${TZ:-America/Bogota}"

salida() { [ -n "${GITHUB_OUTPUT:-}" ] && echo "$1=$2" >> "$GITHUB_OUTPUT"; true; }

mapfile -t ARCHIVOS < <(git ls-tree -r --name-only "$REF" docs | grep -v '/\.nojekyll$')
if [ "${#ARCHIVOS[@]}" -eq 0 ]; then
  echo "::error::No hay archivos en docs/ en $REF."
  exit 1
fi

revisar() {
  PROBLEMAS=()
  local f ruta esperado publicado codigo tmp
  tmp="$(mktemp)"
  for f in "${ARCHIVOS[@]}"; do
    ruta="${f#docs/}"
    [ "$ruta" = "index.html" ] && ruta=""
    # El parámetro t= evita la caché (~10 min) de Pages
    codigo="$(curl -sS -L -o "$tmp" -w '%{http_code}' --max-time 20 "${URL}${ruta}?t=$(date +%s%N)" || echo 000)"
    if [ "$codigo" != "200" ]; then
      PROBLEMAS+=("\`${f}\` responde HTTP ${codigo}")
      continue
    fi
    esperado="$(git show "$REF:$f" | sha256sum | cut -d' ' -f1)"
    publicado="$(sha256sum < "$tmp" | cut -d' ' -f1)"
    [ "$esperado" != "$publicado" ] && PROBLEMAS+=("\`${f}\` publicado no coincide con el repositorio (despliegue pendiente o fallido)")
    if [ -z "$ruta" ]; then
      PAGINA="$(cat "$tmp")"
    fi
  done
  rm -f "$tmp"

  VISIBLE="$(grep -oE 'Versión [0-9]+' <<<"${PAGINA:-}" | head -1)"
  PIE="$(grep -oE 'v[0-9]+\.[0-9]+\.[0-9]+' <<<"${PAGINA:-}" | head -1)"
  grep -qiE '<link[^>]+href="styles\.css"' <<<"${PAGINA:-}" || PROBLEMAS+=("la página publicada no enlaza \`styles.css\` (se vería sin estilos)")
  [ -z "$VISIBLE" ] && PROBLEMAS+=("la página publicada no muestra \"Versión N\" (¿contenido incorrecto?)")
  [ "${#PROBLEMAS[@]}" -eq 0 ]
}

INICIO=$(date +%s)
INTENTO=0
while :; do
  INTENTO=$((INTENTO + 1))
  if revisar; then ESTADO=ok; break; fi
  TRANSCURRIDO=$(( $(date +%s) - INICIO ))
  echo "Intento $INTENTO (${TRANSCURRIDO}s): ${PROBLEMAS[*]}"
  if [ "$TRANSCURRIDO" -ge "$MAX_ESPERA" ]; then ESTADO=fallo; break; fi
  sleep "$INTERVALO"
done

HORA="$(date '+%Y-%m-%d %H:%M:%S %Z')"
COMMIT="$(git rev-parse --short "$REF")"
VERSION="${VISIBLE:-sin 'Versión N'}${PIE:+ · $PIE}"
DETALLE=""
for p in "${PROBLEMAS[@]}"; do DETALLE+="- ${p}"$'\n'; done

salida estado "$ESTADO"
salida hora "$HORA"
salida version "$VERSION"
salida commit "$COMMIT"
{ [ -n "${GITHUB_OUTPUT:-}" ] && printf 'detalle<<FIN\n%sFIN\n' "$DETALLE" >> "$GITHUB_OUTPUT"; } || true

RESUMEN="## Verificación del sitio publicado

| Dato | Valor |
| --- | --- |
| URL | ${URL} |
| Commit esperado | \`${COMMIT}\` |
| Versión visible | ${VERSION} |
| Archivos comparados | ${#ARCHIVOS[@]} (${ARCHIVOS[*]}) |
| Intentos | ${INTENTO} |
| Hora | ${HORA} |
| Resultado | $([ "$ESTADO" = ok ] && echo '✅ el sitio publicado coincide con el repositorio y se ve bien' || echo '❌ problemas') |
"
[ "$ESTADO" = fallo ] && RESUMEN+=$'\n'"**Problemas:**"$'\n'"${DETALLE}"
if [ -n "${GITHUB_STEP_SUMMARY:-}" ]; then echo "$RESUMEN" >> "$GITHUB_STEP_SUMMARY"; else echo "$RESUMEN"; fi

if [ "$ESTADO" = fallo ]; then
  while IFS= read -r p; do [ -n "$p" ] && echo "::error::${p#- }"; done <<<"$DETALLE"
  exit 1
fi
echo "Sitio verificado: $VERSION a las $HORA"
