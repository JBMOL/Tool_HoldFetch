# UI_COLORS.md — Guía de colores para interfaces (tema oscuro)

| | |
|---|---|
| **Versión** | 1.1 |
| **Fecha** | 02-12-2026 |
| **Autor** | JaimeBM ~ https://github.com/JBMOL |
| **Licencia** | MIT |

> Instrucciones para asistentes de IA (Copilot, Claude, Cursor, etc.):
> usa SIEMPRE esta guía al asignar colores, pesos de fuente y bordes en cualquier UI de este proyecto. No inventes colores fuera de esta paleta.

Estilo: interfaces oscuras y sobrias. Fondos casi negros en capas, texto claro, bordes finos y un único color de acento. El color llamativo se reserva para acciones concretas.

## 1. Reglas generales

1. La interfaz es **oscura**. Los fondos son casi negros y se aclaran un poco por capas según la elevación (sección 2).
2. Hay **un único color de acento** (índigo). No añadas otros colores de marca.
3. Los **botones de confirmar y peligro** son los únicos verde y rojo, y son brillantes para destacar sobre el fondo oscuro.
4. La importancia se expresa con **relleno, borde y peso**, no con muchos colores distintos. Cuanto más importante, más relleno y más contraste.
5. Los botones secundarios son todos iguales: fondo gris oscuro y borde fino.
6. Nada de degradados, sombras de color ni cursiva.
7. Máximo, por vista o diálogo: **un** botón de acento, **un** botón verde y **un** botón rojo.
8. Esquinas redondeadas pequeñas: **6 px** en botones y campos, **3 px** en casillas.
9. **Ante la duda:** si un elemento no encaja en ningún rol de esta guía, usa el estilo secundario (sección 5). Nunca inventes un color nuevo.

## 2. Superficies (de más profundo a más elevado)

| Nombre | Color | Uso |
|---|---|---|
| Canvas | `#0F1012` | Fondo general de la ventana |
| Surface | `#17181B` | Campos, desplegables, casillas, paneles hundidos |
| Elevated | `#1F2126` | Botones secundarios, tarjetas, menús |
| Hover | `#26282D` | Elemento bajo el cursor (botones secundarios, filas) |
| Selected | `#252840` | Fila o elemento seleccionado (con borde de acento) |

## 3. Bordes

| Nombre | Color | Uso |
|---|---|---|
| Borde | `#2C2E34` | 1 px en botones secundarios, campos y separadores |
| Borde fuerte | `#6B6F78` | 1 px en casillas sin marcar y controles que deban verse con claridad |
| Foco | `#828FFF` | 2 px en el elemento con foco o pulsado |

## 4. Texto

| Nombre | Color | Uso |
|---|---|---|
| Principal | `#F7F8F8` | Texto normal, nombre de la app, botones secundarios |
| Secundario | `#D0D6E0` | Descripciones y texto de apoyo |
| Apagado | `#8A8F98` | Etiquetas de sección, ayudas, versión |
| Desactivado | `#5A5E66` | Elementos deshabilitados |
| Sobre acento | `#FFFFFF` | Texto sobre el botón de acento |
| Sobre color brillante | `#0B0C0E` | Texto sobre verde, rojo y amarillo |

- No uses texto gris sobre fondos de color. Sobre verde, rojo o amarillo, siempre `#0B0C0E`.
- El texto apagado (`#8A8F98`) solo se usa sobre Canvas, Surface y Elevated. No lo uses sobre Hover ni Selected: ahí no llega al contraste mínimo.

## 5. Botones y acciones

| Rol | Cuándo usarlo | Fondo | Hover | Texto | Peso |
|---|---|---|---|---|---|
| **Acento** (índigo) | Acción principal de la vista que no es confirmar (guardar, crear, continuar) | `#5E6AD2` | `#4F5BC0` | `#FFFFFF` | 600 |
| **Confirmar** (verde) | Aplicar, empezar, cargar, aceptar | `#59D498` | `#6BDDA8` | `#0B0C0E` | 600 |
| **Peligro** (rojo) | Cancelar, eliminar, borrar todo | `#FF6161` | `#FF7A7A` | `#0B0C0E` | 600 |
| **Secundario** | Resto de acciones | `#1F2126` + borde `#2C2E34` | `#26282D` | `#F7F8F8` | 400 |

Jerarquía de importancia de mayor a menor:

1. Confirmar (verde) y Peligro (rojo)
2. Acento (índigo)
3. Secundario (elevated con borde)
4. Campos y desplegables (surface con borde)
5. Texto sin fondo (enlaces o acciones terciarias en `#D0D6E0`)

## 6. Colores de estado y acento puntual

| Rol | Cuándo usarlo | Color | Hover | Texto |
|---|---|---|---|---|
| Éxito | Estados correctos, indicadores | `#59D498` | `#6BDDA8` | `#0B0C0E` |
| Advertencia | Avisos y precauciones | `#FFC533` | `#FFD155` | `#0B0C0E` |
| Error | Errores e indicadores de fallo | `#FF6161` | `#FF7A7A` | `#0B0C0E` |
| Información / selección | Enlaces, foco, selección, casillas marcadas | `#5E6AD2` | `#4F5BC0` | `#FFFFFF` |

- Para indicadores pequeños (puntos, insignias) usa el color de estado. Para mensajes largos, usa fondo Elevated con un punto o borde izquierdo del color, no un bloque entero de color.

## 7. Nombre de la aplicación y tipografía

El **nombre de la aplicación** va en la cabecera, en negrita (700), color principal `#F7F8F8` y el tamaño más grande de la interfaz. Puede ir acompañado de un pequeño icono cuadrado de 20 px con fondo de acento y esquinas de 5 px, y de la versión a la derecha en color apagado.

| Elemento | Color | Peso / formato |
|---|---|---|
| Nombre de la app | `#F7F8F8` | Negrita (700), tamaño grande |
| Etiquetas de sección | `#8A8F98` | Seminegrita (600), MAYÚSCULAS, tamaño pequeño |
| Botones de acento, confirmar y peligro | Ver sección 5 | Seminegrita (600) |
| Resto de texto y botones secundarios | `#F7F8F8` | Normal (400) |
| Ayudas y versión | `#8A8F98` | Normal (400), tamaño pequeño |

- Las mayúsculas se usan **solo** en las etiquetas de sección y se escriben directamente en el texto. Todo lo demás va en minúsculas con la primera letra en mayúscula.
- No uses cursiva ni subrayado para dar importancia.
- Separa secciones con espacio en blanco y, como mucho, una línea fina de `#2C2E34`.

### Fuente y tamaños

- **Fuente:** Inter si está disponible. Si no, la fuente del sistema (Segoe UI en Windows, SF Pro en macOS) o la de la aplicación anfitriona (por ejemplo, Maya).
- **Tamaños base:**

| Elemento | Tamaño |
|---|---|
| Nombre de la app | 14 px |
| Texto y botones | 11 px |
| Ayudas y versión | 10 px |
| Etiquetas de sección | 9 px |

- **Alturas mínimas:** botones y campos 28 px; botones de acento, confirmar y peligro 30 px.
- **Espaciado y márgenes:** ver la sección 8.

## 8. Márgenes y espaciado

Deja siempre aire. Una interfaz apretada se ve poco profesional. Todas las medidas son múltiplos de 4 px.

| Dónde | Espacio |
|---|---|
| Margen exterior de la ventana (izquierda, derecha y arriba) | 12 px |
| Margen inferior, bajo el último elemento | 16 px |
| Entre grupos o secciones | 12 px |
| Entre la etiqueta de sección y su primer elemento | 4 px |
| Entre elementos relacionados (botón y campo, campo y casilla) | 8 px |
| Entre botones de una misma fila | 4 px |
| Entre filas de casillas | 4 px |
| Bloque de casillas respecto a los botones de arriba y de abajo | 12 px |

- Ningún elemento toca el borde de la ventana ni el de otro grupo.
- Nunca pegues dos controles de distinto tipo (casilla con botón, campo con botón) a menos de 8 px.
- Si con estos márgenes el contenido no cabe, **aumenta la altura de la ventana**. Calcúlala sumando elementos y márgenes. No recortes contenido ni reduzcas los márgenes.
- En Qt usa `setContentsMargins` y `setSpacing`; en Maya (`cmds`), `columnOffset` y `rowSpacing`.

## 9. Estados

| Estado | Aspecto |
|---|---|
| Hover | Usa el color de la columna «Hover» de cada tabla |
| Foco o pulsado | Borde de 2 px `#828FFF` |
| Seleccionado | Fondo `#252840` con borde de 1 px `#5E6AD2` |
| Deshabilitado | Fondo `#17181B`, texto `#5A5E66`, sin borde |
| Casilla marcada | Fondo `#5E6AD2` con marca blanca |
| Casilla sin marcar | Fondo `#17181B` con borde `#6B6F78` |
| Desplegable o lista vacía | Texto de marcador en `#8A8F98` (por ejemplo «No saved selections»). Nunca un campo en blanco |

## 10. Contraste verificado

Ratios calculados con la fórmula de WCAG 2.x (mínimo 4.5:1 para texto normal y 3:1 para controles).

| Texto | Fondo | Ratio | Resultado |
|---|---|---|---|
| `#F7F8F8` | Canvas / Surface / Elevated | 17.9 / 16.7 / 15.1 | Cumple |
| `#F7F8F8` | Hover / Selected | 13.9 / 13.6 | Cumple |
| `#D0D6E0` | Canvas / Surface / Elevated | 13.0 / 12.2 / 11.0 | Cumple |
| `#8A8F98` | Canvas / Surface / Elevated | 5.9 / 5.5 / 5.0 | Cumple |
| `#8A8F98` | Hover / Selected | 4.5 / 4.4 | No usar |
| `#FFFFFF` | Acento `#5E6AD2` | 4.7 | Cumple |
| `#FFFFFF` | Acento hover `#4F5BC0` | 5.8 | Cumple |
| `#0B0C0E` | Verde `#59D498` / hover `#6BDDA8` | 10.5 / 11.7 | Cumple |
| `#0B0C0E` | Rojo `#FF6161` / hover `#FF7A7A` | 6.6 / 7.7 | Cumple |
| `#0B0C0E` | Amarillo `#FFC533` / hover `#FFD155` | 12.4 / 13.5 | Cumple |
| `#5A5E66` | Canvas / Surface / Elevated | 2.9 / 2.7 / 2.5 | Solo para elementos desactivados |

| Elemento | Fondo | Ratio | Resultado |
|---|---|---|---|
| Borde fuerte `#6B6F78` | Canvas / Surface / Elevated | 3.8 / 3.5 / 3.2 | Cumple (3:1) |
| Foco `#828FFF` | Surface | 6.2 | Cumple |

- Combinaciones prohibidas: texto blanco sobre verde, rojo o amarillo (≈ 2.9:1 sobre el rojo) y texto blanco sobre `#828FFF` (2.9:1).
- Los bordes finos `#2C2E34` son decorativos y no se usan como único indicador de un control.

## 11. Variables CSS de referencia

```css
:root {
  /* Superficies */
  --color-canvas: #0F1012;
  --color-surface: #17181B;
  --color-elevated: #1F2126;
  --color-hover: #26282D;
  --color-selected: #252840;

  /* Bordes */
  --color-border: #2C2E34;
  --color-border-strong: #6B6F78;
  --color-focus: #828FFF;

  /* Texto */
  --color-text: #F7F8F8;
  --color-text-secondary: #D0D6E0;
  --color-text-muted: #8A8F98;
  --color-text-disabled: #5A5E66;
  --color-on-accent: #FFFFFF;
  --color-on-bright: #0B0C0E;

  /* Acento y estados */
  --color-accent: #5E6AD2;
  --color-accent-hover: #4F5BC0;
  --color-success: #59D498;
  --color-success-hover: #6BDDA8;
  --color-danger: #FF6161;
  --color-danger-hover: #FF7A7A;
  --color-warning: #FFC533;
  --color-warning-hover: #FFD155;

  /* Forma */
  --radius-control: 6px;
  --radius-checkbox: 3px;
}
```

## 12. Ejemplo para Qt / Maya

Si la aplicación no usa CSS (Qt, Maya, Tkinter, WPF, Unity, etc.), usa los mismos valores y roles. En Qt o Maya, aplícalos con una hoja de estilos (`setStyleSheet`) y da a cada control un nombre propio. Ejemplo base:

```python
STYLE = """
QWidget { background-color: #0F1012; color: #F7F8F8; font-size: 11px; font-weight: 400; }
QLabel#sectionLabel { color: #8A8F98; font-size: 9px; font-weight: 600; }
QLabel#appName { font-size: 14px; font-weight: 700; }

QPushButton { background-color: #1F2126; border: 1px solid #2C2E34; border-radius: 6px; padding: 0px 8px; }
QPushButton:hover { background-color: #26282D; }
QPushButton:pressed { border: 2px solid #828FFF; }

QPushButton#accent { background-color: #5E6AD2; border: none; color: #FFFFFF; font-weight: 600; }
QPushButton#accent:hover { background-color: #4F5BC0; }
QPushButton#confirm { background-color: #59D498; border: none; color: #0B0C0E; font-weight: 600; }
QPushButton#confirm:hover { background-color: #6BDDA8; }
QPushButton#danger { background-color: #FF6161; border: none; color: #0B0C0E; font-weight: 600; }
QPushButton#danger:hover { background-color: #FF7A7A; }

QComboBox { background-color: #17181B; border: 1px solid #2C2E34; border-radius: 6px; padding: 0px 8px; }
QComboBox QAbstractItemView { background-color: #1F2126; selection-background-color: #252840; selection-color: #F7F8F8; }
QCheckBox::indicator { width: 14px; height: 14px; background-color: #17181B; border: 1px solid #6B6F78; border-radius: 3px; }
QCheckBox::indicator:checked { background-color: #5E6AD2; border: 1px solid #5E6AD2; }
"""
```

- Las mayúsculas de las etiquetas de sección se escriben en el texto (`"SAVE SINGLE SELECTION"`); la hoja de estilos no puede convertirlas.
- Si el entorno no admite estos controles, usa los mismos hexadecimales y respeta los mismos roles.

## 13. Qué NO hacer

- No uses fondos claros ni blanco puro como fondo de ventana.
- No uses más de un color de acento ni colores que no estén en este archivo. Si hace falta uno nuevo, pide que se añada antes aquí.
- No uses rojo o verde para elementos que no sean confirmar, cancelar o estados.
- No pongas texto blanco sobre verde, rojo o amarillo.
- No uses degradados, brillos, sombras de color ni cursiva.
- No pongas bordes gruesos ni de color en botones secundarios; solo el borde fino `#2C2E34`.
- No pintes de color cabeceras de sección, líneas de ayuda ni franjas enteras de la ventana.

## 14. Lista de comprobación para la IA

Antes de dar una UI por terminada, comprueba:

1. ¿Todos los colores salen de este archivo?
2. ¿Hay como máximo un botón de acento, uno verde y uno rojo por vista?
3. ¿El texto sobre verde, rojo y amarillo es `#0B0C0E`, y el texto apagado solo está sobre Canvas, Surface o Elevated?
4. ¿Los botones secundarios son todos iguales y las etiquetas de sección son lo único en mayúsculas?
5. ¿Hay algún degradado, cursiva, borde de color o franja de color que sobre?
6. ¿Hay 16 px de margen inferior, ninguna casilla pegada a otros controles y ningún desplegable o lista vacía sin texto de marcador?

## 15. Cómo usar este archivo

Colócalo en la raíz del proyecto y referéncialo desde el archivo de instrucciones que lea tu IA (por ejemplo `AGENTS.md`, `CLAUDE.md` o `.github/copilot-instructions.md`) con una línea como:

> Para cualquier color de UI, sigue estrictamente `UI_COLORS.md`.
