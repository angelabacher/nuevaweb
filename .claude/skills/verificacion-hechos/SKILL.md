---
name: verificacion-hechos
description: Método de verificación de hechos (fact-checking) para artículos - extracción de afirmaciones, comprobación de fuentes y clasificación. La usa el Agente Revisor/Verificador.
---

# Verificación de hechos

## 1. Extrae las afirmaciones verificables
Cifras, fechas, estadísticas, citas, nombres, precios, normativa, características de productos, afirmaciones causales («X provoca Y») y comparativas.

## 2. Comprueba cada una
1. Abre la fuente citada con WebFetch. ¿Existe la URL? ¿Dice exactamente eso? ¿Está fuera de contexto?
2. Valora la fuente: primaria (organismo oficial, estudio, fabricante) > medio reputado > blog > foro. Una fuente de baja calidad para un dato importante = problema grave.
3. Si el dato es sensible o sorprendente, busca una **segunda fuente independiente**.
4. Comprueba la vigencia: precios, normativa y estadísticas de más de 2 años deben actualizarse o fecharse en el texto.

## 3. Clasifica
| Estado | Significado |
|---|---|
| ✅ Verificado | La fuente existe y lo respalda |
| ⚠️ Matizar | Parcialmente cierto, desactualizado o exagerado |
| ❌ Falso / sin fuente | La fuente no lo dice, no existe o no se encuentra respaldo |

## 4. Informe
En `03-revision.md`, tabla: `# | Afirmación | Fuente | Estado | Acción`.

## Reglas
- Un solo ❌ en un dato central = error **crítico**.
- Nunca «arregles» un dato inventando otra cifra: propón la cifra correcta con su fuente o la eliminación.
- Detecta también afirmaciones sin fuente que deberían tenerla.
