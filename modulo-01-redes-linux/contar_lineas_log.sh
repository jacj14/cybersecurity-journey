#!/bin/bash

# ==========================================================
# Script: contar_lineas_log.sh
# Objetivo: Contar líneas de archivos en /var/log
# Autor: Alexander Carrero
# ==========================================================

# 1. Configuración del reporte
REPORTE="reporte_lineas_logs.txt"

# 2. Crear o limpiar el archivo
if ! > "$REPORTE"; then
    echo "ERROR: No se pudo crear el reporte" >&2
    exit 1
fi

# 3. Escribir encabezado
{
    echo "Reporte de líneas por archivo en /var/log"
    echo "Generado el: $(date '+%d/%m/%Y %H:%M:%S')"
    echo "----------------------------------------"
} >> "$REPORTE"

# 4. Recorrer los archivos del directorio
for archivo in /var/log/*; do

    # 5. Verificar que sea un archivo regular
    if [ -f "$archivo" ]; then

        # 6. Obtener únicamente el nombre del archivo
        nombre="${archivo##*/}"

        # 7. Contar líneas y verificar el resultado
        if num_lineas=$(wc -l 2>/dev/null < "$archivo"); then

            # 8. Registrar resultado correcto
            echo "$nombre: $num_lineas líneas" >> "$REPORTE"

        else

            # 9. Registrar error de lectura
            echo "$nombre: ERROR al leer" >> "$REPORTE"

        fi
    fi
done

# 10. Mostrar encabezado en la terminal
echo "----------------------------------------"
echo "Contenido del reporte:"

# 11. Leer y mostrar el reporte
while IFS= read -r linea || [[ -n "$linea" ]]; do
    printf '%s\n' "$linea"
done < "$REPORTE"

# 12. Mensaje final
echo "----------------------------------------"
echo "Reporte generado en: $REPORTE"
