# Win2-7 Nostalgia Edition
<img width="1366" height="768" alt="image" src="https://github.com/user-attachments/assets/c0e33c0e-d205-41dd-a9a6-7eb816ea69cb" />

Recuperación moderna para XFCE del clásico **Win2-7 Pack**, con una instalación legible y reversible.

> Estado: restauración en desarrollo. Pruébala primero en una cuenta secundaria.

## Incluye

- **38 variantes de Aerobird**, incluidas 18 HDPI, Vista y XP Royale. Aerobird y Aerobird-Blue incluyen GTK 2, GTK 3, GTK 4 y XFWM4; las variantes adicionales incluyen GTK 3 y XFWM4. **Aerobird** sigue siendo el perfil inicial predeterminado.
- Asistente gráfico GTK3 inspirado en el instalador original, con detección automática de español o inglés.
- Administrador de personalización con selectores independientes de GTK, XFWM4, menú, botón Inicio, iconos, sonidos, cursores y fondos.
- Tema de iconos moderno **Windows-7** y archivos históricos **Win2-7Libre** y **Win2-7**.
- Cursores **aero-drop**, sonidos FreeDesktop y fondo clásico.
- Temas Win2-7 para [Angujanú](https://github.com/Renetrox/Angujanu).
- Perfil opcional de panel con **Kesú + Docklike**, bandeja, volumen, reloj y mostrar escritorio.

El perfil no contiene datos personales, redes, clima ni lanzadores fijados.

## Instalación recomendada — interfaz gráfica

Desde una sesión XFCE, como usuario normal (sin sudo):

```bash
git clone https://github.com/Renetrox/Win2-7-Nostagia-edition.git
cd Win2-7-Nostagia-edition
bash GUIInstall.sh
```
<img width="596" height="569" alt="image" src="https://github.com/user-attachments/assets/a9e339b0-fd6d-44f2-bdb9-afeed405608e" />

Si ya tienes el repositorio, basta con actualizarlo mediante `git pull` y ejecutar `bash GUIInstall.sh`.

El asistente permite elegir instalación asistida, completa online, activación offline, solo recursos offline o aplicación del panel con componentes locales. En **Personalización**, puedes instalar o actualizar el administrador opcional y abrirlo para elegir las variantes adicionales de Aerobird. En **Restaurar**, puedes ejecutar el desinstalador original.

Al pulsar **Iniciar instalación**, se abre una terminal que conserva las preguntas, solicitudes de sudo, progreso y mensajes del instalador actual. La ventana gráfica no instala componentes por sí sola.

Si faltan las dependencias gráficas, en Debian y derivados puedes instalarlas con:

```bash
sudo apt install python3-gi python3-cairo gir1.2-gtk-3.0
```

## Alternativa — instalación por terminal

```bash
bash install.sh --full
```

`--full` instala los recursos locales, activa la apariencia, intenta instalar Angujanú, Kesú y Docklike, aplica el panel y lo reinicia al final. Antes de modificar el panel crea una copia de seguridad.

Valores predeterminados:

- GTK/XFWM: `Aerobird`
- iconos: `Windows-7`
- cursor: `aero-drop`
- menú Angujanú: `Win2-7Blue`
- fondo: `Win2-7.jpg`

## Otros modos por terminal

```bash
./install.sh
```

Instala solamente los recursos. Si se ejecuta desde una terminal y hay Internet, pregunta si deseas añadir Angujanú, Kesú y Docklike.

```bash
./install.sh --apply
./install.sh --offline --apply
./install.sh --panel
./install.sh --apply --theme Aerobird --icons Win2-7Libre
```

- `--apply`: activa apariencia y fondo; si los complementos ya existen, ofrece aplicar el panel.
- `--offline`: no consulta ni descarga nada.
- `--panel`: aplica el perfil del panel únicamente si Kesú y Docklike están disponibles.
- `--theme` y `--icons`: seleccionan variantes.

En Debian, Docklike se instala desde `apt` cuando el paquete `xfce4-docklike-plugin` está disponible. En versiones que no lo incluyen, el instalador intenta compilarlo desde su [repositorio oficial](https://github.com/nsz32/docklike-plugin).

## Personalización después de instalar

Desde el asistente, entra en **Personalización** y pulsa **Instalar / actualizar personalización**. Alternativamente:

```bash
bash install-personalizer.sh
~/.local/bin/win2-7-personalizer
```

El administrador importa las variantes adicionales sin sobrescribir temas ya instalados. Los perfiles proponen combinaciones con Angujanú y Kesú; pueden ajustarse por separado. No modifican la estructura del panel ni Docklike. El perfil específico de panel e iconos XP todavía está pendiente.

Consulta [la documentación de personalización](PERSONALIZATION.md) para más detalles.

## Qué muestra el instalador

Cada etapa se informa por separado: temas GTK, XFWM, iconos, cursores, sonidos, fondo, Angujanú, Kesú, Docklike y panel. Los elementos que no pudieron completarse aparecen como `[PENDIENTE]`, sin ocultar una instalación parcial.

## Desinstalación

Desde el asistente gráfico, utiliza **Restaurar**, o ejecuta:

```bash
./uninstall.sh
```

Elimina los recursos propios de esta edición y restaura la apariencia, los fondos y el panel guardados antes de la primera activación. Angujanú, Kesú y Docklike se conservan porque son proyectos independientes y pueden estar siendo usados por otra configuración. El administrador adicional y los temas importados no se eliminan mediante el desinstalador original; deshaz primero la personalización experimental si corresponde.

## Requisitos

- Linux con XFCE
- Python 3.9+, PyGObject y GTK3 para el asistente y el administrador gráficos
- `xfconf-query` para activar la apariencia
- `tar` con bzip2
- Internet, `git`, compilador y `sudo` solamente para la experiencia completa

No se requieren Python 2, GConf, GNOME Panel, Compiz ni Emerald.

## Estructura

```text
Files/
├── gtk3-theme/     temas Aerobird GTK/XFWM
├── icon-theme/     iconos modernos e históricos
├── cursor/         cursores
├── sounds/         tema de sonidos
├── backgrounds/    fondos
├── gnomenu/        recursos para Angujanú
├── setup-art/      gráficos históricos del asistente
└── panel/          perfil XFCE portátil
```

## Nota histórica

El instalador original estaba dirigido a Ubuntu y GNOME 2 y modificaba numerosos componentes del sistema. Su código Python 2 y las operaciones globales inseguras fueron retirados del árbol activo; continúan disponibles en el historial del repositorio.

## Créditos

- **Juan de Jesús (juandejesuss)**: creador del Win2-7 Pack original,
  cuya idea, recursos y experiencia de transformación inspiran esta edición.
- **jmoney777**: creador de AeroBird y AeroBird-Blue para XFCE.
- **B00merang Artwork**: adaptación y mantenimiento moderno del tema
  de iconos Windows-7 basado en los iconos originales de Win2-7.
- **nsz32 y colaboradores**: desarrollo de Docklike Taskbar.
- **Renetrox**: restauración, adaptación para XFCE e integración con
  Angujanú y Kesú.
  
## Licencias y créditos

Esta edición combina material del Win2-7 Pack histórico y trabajos posteriores. Las licencias de cada recurso heredado deben documentarse individualmente antes de una publicación formal. Angujanú, Kesú y Docklike son proyectos separados y no se incluyen dentro de este repositorio.
