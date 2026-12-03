# -*- coding: utf-8 -*-
"""
Script to generate the Tutor Guide Platform (guia_tutor.html)
A complete interactive dashboard designed specifically for the teacher/tutor
to conduct 40-minute daily classes (07:00 - 07:40 AM) for 4th and 5th grade.
"""
import json
import build_website

# Tutor data dictionary with detailed lesson guides, minute-by-minute scripts,
# master prompts, digital resources, troubleshooting and async backups.

tutor_guides_4to = [
    # M1: Hardware & Laboratorio Gamer
    {
        "modulo_id": "4-1",
        "mes": 1,
        "titulo_modulo": "Hardware Práctico & Laboratorio Gamer",
        "semanas": [
            {
                "semana": 1,
                "titulo": "Desarmando y Ensamblando una PC Gamer en 3D",
                "objetivo": "Familiarizar al alumno con los componentes internos sin miedo al hardware mediante un simulador 3D tipo videojuego.",
                "vibe_gancho": "¿Alguna vez se han preguntado qué hay exactamente dentro de una PC gamer y por qué una tarjeta gráfica cuesta tanto como una moto? Hoy vamos a armar una PC virtual sin riesgo de quemar nada.",
                "minuto_a_minuto": [
                    {"tiempo": "07:00 - 07:05 (5m)", "fase": "El Vibe del Día", "accion": "Saludo enérgico. Mostrar en pantalla una imagen de una PC gamer con luces RGB y lanzar la pregunta disparadora. Abrir el simulador 3D web."},
                    {"tiempo": "07:05 - 07:20 (15m)", "fase": "Live Demo del Tutor", "accion": "Demostrar en vivo cómo encajar el CPU en el socket, colocar la RAM hasta oír el 'clic' virtual y atornillar el SSD NVMe y la GPU. Explicar las analogías de videojuegos (CPU=cerebro, GPU=visión 3D, RAM=mochila, SSD=cofre)."},
                    {"tiempo": "07:20 - 07:35 (15m)", "fase": "Práctica Activa de Alumnos", "accion": "Los alumnos abren el simulador web en sus pantallas y arman su propia estación gamer. Eligen sus ventiladores RGB favoritos y dan clic en 'Encender PC'."},
                    {"tiempo": "07:35 - 07:40 (5m)", "fase": "Check & Save", "accion": "Pedir a 2 voluntarios que compartan pantalla mostrando su PC encendida. Indicar que tomen captura de pantalla para el avance del viernes."}
                ],
                "prompt_maestro": "Actúa como un experto en hardware de computadoras y videojuegos. Explícame en un lenguaje súper visual y divertido para un estudiante de 15 años qué función cumple cada uno de estos 4 componentes: CPU, Memoria RAM DDR5, Tarjeta de Video (GPU) y Disco SSD NVMe. Usa analogías de personajes de videojuegos o deportes para que se entienda al instante.",
                "recursos": [
                    {"nombre": "PC Building Simulator Web / 3D Assembly Demo", "tipo": "Simulador Web", "url": "https://store.steampowered.com o simuladores interactivos web de ensamblaje PC", "nota": "Simulador 3D en navegador gratuito para arrastrar y soltar piezas."},
                    {"nombre": "Guía Visual de Hardware en PDF", "tipo": "Plantilla / PDF", "url": "#", "nota": "Infografía con fotos reales de zócalos y ranuras PCIe/DIMM."},
                    {"nombre": "Kahoot de Componentes Gamer", "tipo": "Quiz Interactivo", "url": "https://kahoot.it", "nota": "Trivia rápida opcional de 5 preguntas sobre CPU y RAM."}
                ],
                "troubleshooting": [
                    "Si a un alumno no le carga el simulador 3D por GPU lenta: pedirle que baje la resolución del navegador o use la versión 2D interactiva simplificada.",
                    "Si confunden la RAM con el disco SSD: recordar la analogía 'la RAM es la mesa de trabajo donde juegas hoy; el SSD es el armario donde guardas la ropa cuando duermes'."
                ],
                "entregable_viernes": "Captura de pantalla de la PC armada y encendida en el simulador con su nombre escrito en el chat."
            },
            {
                "semana": 2,
                "titulo": "El Desafío de los Cables: Misión Detective de Conexiones",
                "objetivo": "Aprender a diferenciar cables de video, datos y corriente, y transformar un celular o tablet en monitor secundario.",
                "vibe_gancho": "¿Por qué tu celular carga súper lento con algunos cables y volando con otros? ¿Por qué la tele no da 120 FPS si el cable es viejo? Hoy descubrimos el misterio de los cables y duplicamos nuestra pantalla gratis.",
                "minuto_a_minuto": [
                    {"tiempo": "07:00 - 07:05 (5m)", "fase": "El Vibe del Día", "accion": "Mostrar en cámara 3 cables parecidos (USB normal, USB-C 2.0 y Thunderbolt) y preguntar: '¿Cuál transfiere una película en 2 segundos?'."},
                    {"tiempo": "07:05 - 07:20 (15m)", "fase": "Live Demo del Tutor", "accion": "Explicar HDMI 2.1 vs DisplayPort vs USB-C con video. Demostrar cómo usar una app gratuita (como Spacedesk o Duet) para usar el celular como segundo monitor de la laptop."},
                    {"tiempo": "07:20 - 07:35 (15m)", "fase": "Práctica Activa de Alumnos", "accion": "Los alumnos inspeccionan los puertos de su computadora o conectan su teléfono como monitor de chat de Discord/Zoom. Quienes no tengan tablet hacen el diagrama interactivo de puertos."},
                    {"tiempo": "07:35 - 07:40 (5m)", "fase": "Check & Save", "accion": "Verificar en vivo: pedir a los que lograron la segunda pantalla que muestren la cámara o la captura del panel de pantallas de Windows."}
                ],
                "prompt_maestro": "Crea una tabla comparativa clara y sin enredos técnicos para estudiantes sobre cables modernos: USB-A, USB-C, Thunderbolt 4, HDMI 2.0, HDMI 2.1 y DisplayPort. Incluye: para qué sirve, velocidad máxima, si transmite video en 4K y el error más común que comete la gente al comprarlo.",
                "recursos": [
                    {"nombre": "Spacedesk (Multi Monitor Software)", "tipo": "Software Gratuito", "url": "https://www.spacedesk.net/", "nota": "Convierte cualquier tablet, teléfono o laptop vieja en un segundo monitor vía Wi-Fi."},
                    {"nombre": "Diagrama Interactivo de Puertos", "tipo": "Recurso Web", "url": "https://commons.wikimedia.org", "nota": "Gráfico de alta resolución con todos los puertos macho y hembra."},
                    {"nombre": "Prueba de Tasa de Refresco (UFO Test)", "tipo": "Web", "url": "https://www.testufo.com/", "nota": "Demuestra la diferencia entre 60Hz, 120Hz y 144Hz en vivo."}
                ],
                "troubleshooting": [
                    "Si Spacedesk no detecta el teléfono: verificar que ambos dispositivos estén conectados a la misma red Wi-Fi (ambos en 2.4GHz o ambos en 5GHz).",
                    "Si Windows no reconoce el cable HDMI: atajo Windows + P para elegir 'Extender' en lugar de 'Duplicar'."
                ],
                "entregable_viernes": "Captura de la configuración de pantallas de Windows mostrando 2 pantallas activas o infografía completada."
            },
            {
                "semana": 3,
                "titulo": "Tunear la Nave de Código: VS Code Gamer, Temas Neón y Mascotas",
                "objetivo": "Instalar y personalizar Visual Studio Code convirtiéndolo en un espacio visualmente atractivo, motivador y divertido.",
                "vibe_gancho": "La mayoría de la gente piensa que los programadores usan pantallas negras y aburridas de los años 80. Hoy vamos a transformar nuestro editor en una cabina gamer con luces de neón y una mascota virtual que camina en su código.",
                "minuto_a_minuto": [
                    {"tiempo": "07:00 - 07:05 (5m)", "fase": "El Vibe del Día", "accion": "Compartir pantalla con VS Code corriendo tema SynthWave '84 con efecto resplandor neón y un gatito virtual paseando en la barra inferior. Ver las reacciones de los alumnos."},
                    {"tiempo": "07:05 - 07:20 (15m)", "fase": "Live Demo del Tutor", "accion": "Paso a paso: Instalación oficial de VS Code. Explicar el panel de extensiones (Ctrl+Shift+X). Instalar tema temático (Dracula, Tokyo Night o SynthWave) e instalar la extensión 'vscode-pets'."},
                    {"tiempo": "07:20 - 07:35 (15m)", "fase": "Práctica Activa de Alumnos", "accion": "Cada estudiante instala su tema favorito, elige su mascota (perro, gato, pato, cangrejo o dragón) y activa el autoguardado (Auto Save) en configuración."},
                    {"tiempo": "07:35 - 07:40 (5m)", "fase": "Check & Save", "accion": "Pase de lista visual: cada alumno muestra en el chat o en pantalla el nombre de su mascota y su tema elegido."}
                ],
                "prompt_maestro": "Dame una lista de los 5 temas más estéticos y populares de Visual Studio Code para desarrolladores jóvenes en 2026, junto con las 3 extensiones imprescindibles para hacer que el código se vea limpio, colorido y divertido. Incluye atajos de teclado clave de Windows para abrir la paleta de comandos y las extensiones.",
                "recursos": [
                    {"nombre": "Visual Studio Code (Instalador Oficial)", "tipo": "Software", "url": "https://code.visualstudio.com/", "nota": "Descargar instalador de usuario para Windows 64-bit."},
                    {"nombre": "vscode-pets Extension", "tipo": "Extensión VS Code", "url": "https://marketplace.visualstudio.com/items?itemName=tonybaloney.vscode-pets", "nota": "Mascotas interactivas animadas en el editor."},
                    {"nombre": "Material Icon Theme", "tipo": "Extensión VS Code", "url": "https://marketplace.visualstudio.com/items?itemName=PKief.material-icon-theme", "nota": "Iconos visuales coloridos para cada tipo de archivo."},
                    {"nombre": "SynthWave '84 Theme", "tipo": "Extensión VS Code", "url": "https://marketplace.visualstudio.com/items?itemName=RobbOwen.synthwave-vscode", "nota": "Tema retro neón ochentero con brillo opcional."}
                ],
                "troubleshooting": [
                    "Si la mascota no aparece: presionar Ctrl+Shift+P y escribir 'vscode-pets: Spawn Pet' para elegir animal y color.",
                    "Si el instalador pide permisos de administrador: descargar el instalador 'User Installer' que no requiere contraseña de admin."
                ],
                "entregable_viernes": "Captura de pantalla de su VS Code con su tema elegido, iconos activados y su mascota visible en la ventana."
            },
            {
                "semana": 4,
                "titulo": "Proyecto Modular 1: Showroom de mi BattleStation",
                "objetivo": "Consolidar el aprendizaje del mes en una ficha técnica interactiva estilo tarjeta coleccionable gamer que demuestre su entorno listo.",
                "vibe_gancho": "¡Llegó el día del Showroom! Hoy presentamos nuestra 'Estación de Batalla' digital. Vamos a diseñar una carta coleccionable con las especificaciones de nuestra PC soñada y nuestra estación de código personalizada.",
                "minuto_a_minuto": [
                    {"tiempo": "07:00 - 07:05 (5m)", "fase": "El Vibe del Día", "accion": "Presentar el formato de la tarjeta coleccionable (tipo carta Pokémon / FIFA / RPG) con barras de poder de CPU, GPU, RAM y Almacenamiento."},
                    {"tiempo": "07:05 - 07:20 (15m)", "fase": "Live Demo del Tutor", "accion": "Demostrar cómo clonar la plantilla interactiva en Canva o Figma web, rellenar los datos de su PC ideal o real, y pegar la captura de su VS Code tuneado."},
                    {"tiempo": "07:20 - 07:35 (15m)", "fase": "Práctica Activa de Alumnos", "accion": "Hackathon en clase: los estudiantes personalizan su ficha, eligen sus colores de batalla y exportan su imagen en alta definición."},
                    {"tiempo": "07:35 - 07:40 (5m)", "fase": "Check & Save", "accion": "Galería en vivo: 3 estudiantes presentan su tarjeta en 30 segundos cada uno. Entrega del Proyecto Modular 1 (50% de la nota del mes)."}
                ],
                "prompt_maestro": "Genera el texto para una tarjeta coleccionable de especificaciones de una computadora gamer de ensueño para desarrollo web y 3D en 2026. Ponle un nombre épico (ej: 'Titan Cyber-Rig 9000'), enumera sus estadísticas clave con puntuaciones del 1 al 100, y redacta una breve biografía del creador que la utilizará para aprender Vibe Coding.",
                "recursos": [
                    {"nombre": "Plantilla Canva 'BattleStation Card'", "tipo": "Plantilla Web", "url": "https://www.canva.com", "nota": "Diseño prediseñado listo para duplicar y editar textos e imágenes."},
                    {"nombre": "Remove.bg (Recorte de Fondos)", "tipo": "Herramienta Web", "url": "https://www.remove.bg/", "nota": "Para quitar fondo a la foto de sus componentes o avatares en 5 segundos."},
                    {"nombre": "Carpeta Compartida de Google Drive del Grado", "tipo": "Almacenamiento", "url": "#", "nota": "Donde cada alumno sube su archivo exportado para la galería pública."}
                ],
                "troubleshooting": [
                    "Si no saben las especificaciones de su PC actual: enseñarles el atajo Windows + Pausa o escribir 'Información del sistema' en la barra de búsqueda de Windows.",
                    "Si no tienen cuenta de Canva: pueden usar Google Slides con la diapositiva preformateada."
                ],
                "entregable_viernes": "Archivo de imagen o enlace de la Ficha Técnica / BattleStation Card terminada (Proyecto Modular Mes 1)."
            }
        ]
    },

    # M2: Organización Mágica de Archivos & GitHub
    {
        "modulo_id": "4-2",
        "mes": 2,
        "titulo_modulo": "Organización Mágica de Archivos & Mi Portafolio Épico en GitHub",
        "semanas": [
            {
                "semana": 1,
                "titulo": "Misión Limpieza Galáctica: De 'Carpeta del Caos' a Bóveda Secreta",
                "objetivo": "Aprender a categorizar y estandarizar carpetas digitales mediante analogías de inventario de videojuegos y emojis organizadores.",
                "vibe_gancho": "¿Quién tiene su carpeta de Descargas con 500 archivos llamados 'nuevo-documento(1).pdf' o 'tareaaa-final-ahora-si.docx'? Hoy jugamos al inventario de Minecraft y construimos una bóveda blindada donde nada se pierde.",
                "minuto_a_minuto": [
                    {"tiempo": "07:00 - 07:05 (5m)", "fase": "El Vibe del Día", "accion": "Mostrar una captura de un escritorio caótico vs un escritorio zen minimalista. Abrir el archivo zip de práctica 'Caja de Desorden'."},
                    {"tiempo": "07:05 - 07:20 (15m)", "fase": "Live Demo del Tutor", "accion": "Demostrar cómo crear la estructura maestra de 4 carpetas con emojis: `01_🚀_PROYECTOS_WEB`, `02_🎨_RECURSOS_Y_MEDIOS`, `03_📚_CLASES_Y_NOTAS`, `04_📦_ARCHIVOS_ZIP`. Explicar convención kebab-case."},
                    {"tiempo": "07:20 - 07:35 (15m)", "fase": "Práctica Activa de Alumnos", "accion": "Los alumnos crean su estructura en su computadora o Google Drive y organizan los 15 archivos del paquete reto. El primero en terminar con orden perfecto gana insignia digital."},
                    {"tiempo": "07:35 - 07:40 (5m)", "fase": "Check & Save", "accion": "Verificar en vivo: pedir a 2 alumnos que compartan la vista de árbol de carpetas en su explorador de Windows."}
                ],
                "prompt_maestro": "Actúa como un experto en productividad y organización digital. Dame una estructura de carpetas profesional, limpia y moderna para un estudiante de secundaria que aprende desarrollo web y diseño multimedia. Usa nomenclatura estándar en minúsculas con guiones (kebab-case) y emojis temáticos para que sea visualmente atractiva y fácil de navegar.",
                "recursos": [
                    {"nombre": "Paquete Reto 'Caja de Desorden' (.zip)", "tipo": "Archivo de Práctica", "url": "#", "nota": "15 archivos variados para clasificar en 10 minutos."},
                    {"nombre": "Atajo de Emojis de Windows", "tipo": "Guía Rápida", "url": "#", "nota": "Tecla Windows + punto (.) para abrir el selector de emojis al renombrar carpetas."},
                    {"nombre": "Tree / Directorio Visual", "tipo": "Comando / Herramienta", "url": "#", "nota": "Visualizar la estructura limpia desde la consola o el explorador."}
                ],
                "troubleshooting": [
                    "Si no les abre el panel de emojis con Win + .: recordar que deben tener Windows 10 o 11 actualizado; de lo contrario copiar emojis desde emojipedia.org.",
                    "Si usan espacios o caracteres como ñ y tildes en nombres de carpetas de código: explicar por qué rompen los servidores web y enseñar el uso de guiones (`mi-primer-proyecto`)."
                ],
                "entregable_viernes": "Captura del explorador de archivos mostrando la jerarquía limpia de carpetas maestras con emojis."
            },
            {
                "semana": 2,
                "titulo": "Caza de Archivos Espías: Memes, Stickers Transparentes y Formatos",
                "objetivo": "Entender la diferencia real entre formatos (.png, .webp, .pdf, .zip, .html) y activar la visualización de extensiones ocultas contra malware.",
                "vibe_gancho": "¿Sabían que un archivo que parece una foto de gatito puede ser un virus si termina en `.png.exe`? Hoy activamos el radar de extensiones ocultas de Windows y creamos stickers transparentes sin fondo.",
                "minuto_a_minuto": [
                    {"tiempo": "07:00 - 07:05 (5m)", "fase": "El Vibe del Día", "accion": "Demostrar cómo Windows por defecto oculta las extensiones y por qué los hackers se aprovechan de eso. Preguntar: '¿Cuál es el impostor?' (Among Us)."},
                    {"tiempo": "07:05 - 07:20 (15m)", "fase": "Live Demo del Tutor", "accion": "Enseñar a activar la casilla 'Extensiones de nombre de archivo' en la pestaña Vista de Windows. Demostrar la diferencia de peso entre PNG, JPG y WebP, y cómo comprimir en ZIP con 1 clic derecho."},
                    {"tiempo": "07:20 - 07:35 (15m)", "fase": "Práctica Activa de Alumnos", "accion": "Los estudiantes activan la vista de extensiones en su PC. Toman una imagen, le quitan el fondo con IA y la guardan como `.png` transparente y como `.webp` ultraliviano."},
                    {"tiempo": "07:35 - 07:40 (5m)", "fase": "Check & Save", "accion": "Verificar en vivo: pedir captura del explorador donde se vean claramente las terminaciones `.png`, `.jpg` y `.zip`."}
                ],
                "prompt_maestro": "Explica la diferencia entre formatos de imagen (PNG vs JPG vs WebP vs SVG) en una sola frase divertida por cada uno, destacando cuándo usar cada uno en una página web para que cargue a la velocidad de la luz.",
                "recursos": [
                    {"nombre": "Panel de Vista de Windows", "tipo": "Guía del Sistema", "url": "#", "nota": "Paso a paso: Explorador > Vista > Mostrar > Extensiones de nombre de archivo."},
                    {"nombre": "Squoosh (Google Image Compressor)", "tipo": "Herramienta Web", "url": "https://squoosh.app/", "nota": "Compara PNG vs WebP en tiempo real con barra deslizante."},
                    {"nombre": "Photopea (Editor Web Gratuito)", "tipo": "Herramienta Web", "url": "https://www.photopea.com/", "nota": "Photoshop en el navegador para exportar con transparencia."}
                ],
                "troubleshooting": [
                    "Si no encuentran la pestaña Vista en Windows 11: dar clic en el botón 'Ver' > 'Mostrar' > marcar 'Extensiones de nombre de archivo'.",
                    "Si la imagen PNG sigue teniendo fondo cuadriculado: explicar la diferencia entre una imagen falsa descargada de Google y un PNG con canal alfa real."
                ],
                "entregable_viernes": "Archivo `.zip` que contiene un sticker `.png` transparente creado por el alumno y una captura con las extensiones visibles."
            },
            {
                "semana": 3,
                "titulo": "GitHub para Creadores: La Nube Mágica de Drag & Drop",
                "objetivo": "Crear cuenta en GitHub y publicar el primer repositorio en la nube arrastrando y soltando archivos, 100% libre de comandos de consola.",
                "vibe_gancho": "Hoy ingresamos al club donde están los programadores de Google, Microsoft, OpenAI y Spotify: vamos a crear nuestra cuenta en GitHub y subir nuestro primer proyecto a la nube con solo arrastrar una carpeta.",
                "minuto_a_minuto": [
                    {"tiempo": "07:00 - 07:05 (5m)", "fase": "El Vibe del Día", "accion": "Mostrar la página de GitHub y explicar qué es un repositorio (la nube más segura del mundo para guardar código)."},
                    {"tiempo": "07:05 - 07:20 (15m)", "fase": "Live Demo del Tutor", "accion": "Registro guiado en GitHub. Crear un nuevo repositorio público llamado `mi-primer-repositorio`. Demostrar el botón 'Upload files' y arrastrar un archivo `index.html` básico."},
                    {"tiempo": "07:20 - 07:35 (15m)", "fase": "Práctica Activa de Alumnos", "accion": "Los estudiantes crean su cuenta, resuelven el captcha visual y crean su primer repositorio arrastrando su ficha de presentación o sticker de la semana anterior."},
                    {"tiempo": "07:35 - 07:40 (5m)", "fase": "Check & Save", "accion": "Cada estudiante pega su enlace público de GitHub en el chat de la clase. El tutor abre 3 al azar y aplaude en vivo."}
                ],
                "prompt_maestro": "Escribe un archivo de presentación personal en formato Markdown (README.md) para un estudiante de 15 años que empieza a estudiar programación. Incluye un saludo simpático, 3 hobbies, las tecnologías que quiere aprender este año y una frase motivadora sobre el futuro de la tecnología.",
                "recursos": [
                    {"nombre": "GitHub (Plataforma Oficial)", "tipo": "Plataforma Web", "url": "https://github.com/", "nota": "Creación de cuenta gratuita para estudiantes."},
                    {"nombre": "DiceBear Avatars (Generador de Avatares)", "tipo": "Herramienta Web", "url": "https://www.dicebear.com/", "nota": "Crea avatares pixel-art, bots o ilustraciones divertidas para su perfil."},
                    {"nombre": "Guía Visual Drag & Drop en GitHub", "tipo": "Infografía PDF", "url": "#", "nota": "3 pasos ilustrados para subir archivos sin tocar la terminal."}
                ],
                "troubleshooting": [
                    "Si no les llega el correo de verificación de GitHub: revisar la carpeta de Spam / Correo no deseado de su correo electrónico.",
                    "Si intentan subir una carpeta entera arrastrando y el navegador no la deja: enseñarles a arrastrar los archivos individuales que están adentro de la carpeta o usar el botón de subir archivos."
                ],
                "entregable_viernes": "Enlace público de su primer repositorio de GitHub con al menos 1 archivo subido."
            },
            {
                "semana": 4,
                "titulo": "Proyecto Modular 2: Perfil Épico en GitHub con Trofeos",
                "objetivo": "Diseñar y publicar un perfil personal interactivo en GitHub con medallas, estadísticas animadas y badges gamer.",
                "vibe_gancho": "Hoy van a tener el perfil de GitHub más genial de toda la comunidad. Vamos a llenarlo de trofeos animados, barritas de progreso y estadísticas que se actualizan solas.",
                "minuto_a_minuto": [
                    {"tiempo": "07:00 - 07:05 (5m)", "fase": "El Vibe del Día", "accion": "Mostrar el perfil del tutor en GitHub con badges de Shields.io, animación de estadísticas de GitHub Readme Stats y trofeos."},
                    {"tiempo": "07:05 - 07:20 (15m)", "fase": "Live Demo del Tutor", "accion": "Explicar el truco secreto de GitHub: crear un repositorio especial con exactamente el mismo nombre de su usuario para activar el README de perfil. Usar un generador visual para armar los badges."},
                    {"tiempo": "07:20 - 07:35 (15m)", "fase": "Práctica Activa de Alumnos", "accion": "Los estudiantes crean su repositorio especial, pegan el código visual generado, eligen sus iconos favoritos (Discord, YouTube, HTML, JS, Python) y guardan cambios."},
                    {"tiempo": "07:35 - 07:40 (5m)", "fase": "Check & Save", "accion": "Showcase de Perfiles: cada alumno pega su link (`https://github.com/su-usuario`) y se hace una ronda de aplausos. Entrega del Proyecto Modular 2."}
                ],
                "prompt_maestro": "Actúa como un diseñador de perfiles de GitHub. Genera una plantilla de README.md visualmente espectacular para mi perfil personal. Incluye: un banner de bienvenida centrado, badges de Shields.io con iconos de mis redes y tecnologías favoritas (JavaScript, HTML5, CSS3, Visual Studio Code), y un widget animado de estadísticas de GitHub.",
                "recursos": [
                    {"nombre": "GitHub Profile README Generator", "tipo": "Herramienta Visual", "url": "https://rahuldkjain.github.io/gh-profile-readme-generator/", "nota": "Generador visual de perfiles: marcas casillas y te da el código listo."},
                    {"nombre": "Shields.io (Badges Digitales)", "tipo": "Herramienta Web", "url": "https://shields.io/", "nota": "Insignias personalizadas con colores y logos de marcas."},
                    {"nombre": "GitHub Readme Streak Stats", "tipo": "Widget Dinámico", "url": "https://github-readme-streak-stats.herokuapp.com/", "nota": "Tarjetas animadas con rachas y actividad."}
                ],
                "troubleshooting": [
                    "Si el README no aparece en la página principal del perfil: verificar que el repositorio se llame EXACTAMENTE igual que el nombre de usuario (respetando mayúsculas y minúsculas) y que sea público.",
                    "Si una imagen no carga en el README: verificar que el enlace empiece con `https://` y no tenga espacios."
                ],
                "entregable_viernes": "Enlace del perfil de GitHub con README personalizado, badges y trofeos activos (Proyecto Modular Mes 2)."
            }
        ]
    }
]

# For modules 3 to 9 in 4th and all in 5th, we dynamically structure complete lesson plans
# inheriting the official curriculum from build_website.py and adding all tutor fields.

def enrich_remaining_modules():
    enriched_4to = list(tutor_guides_4to)
    
    # Enrich M3 to M9 of 4to
    for mod in build_website.modules_4to[2:]:
        semanas_tutor = []
        for sem in mod["semanas"]:
            w_num = sem["semana"]
            titulo = sem["titulo"]
            comp = sem["componente"]
            metod = sem["metodologia"]
            hab = sem["habilidad"]
            
            # Context-aware generator for prompts and resources based on module theme
            if "Software" in mod["titulo"] or "Virtualización" in mod["titulo"]:
                prompt_m = f"Explica cómo funciona {titulo} de forma sencilla para principiantes, destacando medidas de seguridad y buenas prácticas para no dañar el sistema operativo."
                recursos_list = [
                    {"nombre": "Ninite (Instalador en 1 Clic)", "tipo": "Software Web", "url": "https://ninite.com/", "nota": "Instalación de utilidades seguras sin adware."},
                    {"nombre": "VirtualBox / VMware Player", "tipo": "Virtualización", "url": "https://www.virtualbox.org/", "nota": "Entorno seguro de pruebas."},
                    {"nombre": "Checklist de Seguridad en PDF", "tipo": "Guía", "url": "#", "nota": "Verificación de instaladores y firmas digitales."}
                ]
            elif "Ofimática" in mod["titulo"] or "Google" in mod["titulo"]:
                prompt_m = f"Actúa como un analista de datos y crea un ejemplo práctico en Google Workspace para {titulo}. Incluye fórmulas, estructura de columnas y consejos de diseño estético."
                recursos_list = [
                    {"nombre": "Google Docs / Sheets / Slides", "tipo": "Plataforma Cloud", "url": "https://docs.google.com/", "nota": "Suite colaborativa oficial."},
                    {"nombre": "Plantilla Base de Ejercicio", "tipo": "Google Sheet", "url": "#", "nota": "Archivo con datos precargados para la clase."},
                    {"nombre": "Guía de Fórmulas Clave", "tipo": "CheatSheet PDF", "url": "#", "nota": "Resumen visual de SUMA, PROMEDIO y formato condicional."}
                ]
            elif "Lógica" in mod["titulo"] or "VIBE CODING Inicial" in mod["titulo"]:
                prompt_m = f"Actúa como un mentor de programación amigable. Crea un juego interactivo en HTML y JavaScript para {titulo}. El código debe ser limpio, con comentarios explicativos y una interfaz moderna con botones grandes y colores vibrantes."
                recursos_list = [
                    {"nombre": "Claude / ChatGPT / Gemini", "tipo": "Asistente de IA", "url": "https://gemini.google.com", "nota": "Motor para generar y ajustar la lógica con lenguaje natural."},
                    {"nombre": "Codepen / JSFiddle", "tipo": "Playground Web", "url": "https://codepen.io/", "nota": "Editor web para probar el código en vivo en 5 segundos."},
                    {"nombre": "Librería Canvas Confetti", "tipo": "Script Web", "url": "https://cdn.jsdelivr.net/npm/canvas-confetti@1.5.1/dist/confetti.browser.min.js", "nota": "Efecto de confeti para cuando el usuario gana el juego."}
                ]
            elif "Maquetación" in mod["titulo"] or "v0" in mod["titulo"]:
                prompt_m = f"Diseña una página web moderna, responsiva y estética sobre {titulo}. Utiliza Tailwind CSS, modo oscuro elegante con acentos neón, tipografía sans-serif moderna, tarjetas con bordes redondeados y botones con microinteracciones al pasar el mouse."
                recursos_list = [
                    {"nombre": "v0.dev by Vercel", "tipo": "Herramienta Vibe Coding", "url": "https://v0.dev/", "nota": "De prompt en texto a código React/HTML con Tailwind en 10 segundos."},
                    {"nombre": "Bolt.new", "tipo": "IDE Web con IA", "url": "https://bolt.new/", "nota": "Entorno completo en el navegador para correr aplicaciones web."},
                    {"nombre": "Unsplash / Pexels", "tipo": "Banco de Fotos", "url": "https://unsplash.com/", "nota": "Imágenes gratuitas de alta resolución para la maqueta."}
                ]
            elif "Interactividad" in mod["titulo"]:
                prompt_m = f"Genera el código JavaScript interactivo para {titulo}. Haz que al hacer clic en los botones haya animaciones fluidas, transiciones suaves y cambios de estado visuales claros."
                recursos_list = [
                    {"nombre": "Lucide Icons", "tipo": "Librería Iconos", "url": "https://lucide.dev/", "nota": "Iconos vectoriales modernos y limpios."},
                    {"nombre": "Animate.css / Tailwind Transitions", "tipo": "Animaciones", "url": "https://animate.style/", "nota": "Efectos visuales preconstruidos."},
                    {"nombre": "Plantilla Base Interactiva", "tipo": "Código Base", "url": "#", "nota": "Estructura HTML lista para agregar interactividad."}
                ]
            elif "PlayCanvas" in mod["titulo"] or "3D" in mod["titulo"]:
                prompt_m = f"Actúa como un desarrollador de videojuegos 3D en PlayCanvas. Explica paso a paso cómo configurar {titulo}, incluyendo importación de modelos glTF/GLB, ajuste de cámaras, iluminación direccional y sombras."
                recursos_list = [
                    {"nombre": "PlayCanvas Editor Web", "tipo": "Motor 3D en la Nube", "url": "https://playcanvas.com/", "nota": "Editor 3D profesional gratuito en el navegador."},
                    {"nombre": "Sketchfab (Modelos 3D Gratuitos)", "tipo": "Banco 3D", "url": "https://sketchfab.com/", "nota": "Descarga de personajes, autos y escenarios en formato .glb."},
                    {"nombre": "Poly Pizza (Modelos Low Poly)", "tipo": "Recursos 3D", "url": "https://poly.pizza/", "nota": "Modelos livianos ideales para proyectos escolares."}
                ]
            else:
                prompt_m = f"Crea una solución paso a paso para {titulo} orientada a Vibe Coding con despliegue en Vercel."
                recursos_list = [
                    {"nombre": "Vercel Platform", "tipo": "Hosting en Vivo", "url": "https://vercel.com/", "nota": "Publicación gratuita de sitios web en 1 clic."},
                    {"nombre": "Guía de Despliegue en 1 Página", "tipo": "Documento", "url": "#", "nota": "Paso a paso para conectar GitHub con Vercel."}
                ]

            semanas_tutor.append({
                "semana": w_num,
                "titulo": titulo,
                "objetivo": hab,
                "vibe_gancho": f"¡Buenos días! Hoy nos enfocamos en: {titulo}. ¿Cómo resolvemos esto de forma rápida e intuitiva con herramientas modernas?",
                "minuto_a_minuto": [
                    {"tiempo": "07:00 - 07:05 (5m)", "fase": "El Vibe del Día", "accion": f"Introducir el reto del día con el objetivo claro: {titulo}. Mostrar el resultado final esperado en pantalla."},
                    {"tiempo": "07:05 - 07:20 (15m)", "fase": "Live Demo del Tutor", "accion": f"Demostración guiada en vivo: {metod} Explicar la lógica clave sin perderse en detalles teóricos densos."},
                    {"tiempo": "07:20 - 07:35 (15m)", "fase": "Práctica Activa de Alumnos", "accion": "Los estudiantes replican la función en sus proyectos y le dan su toque estético o de personalización. El tutor atiende dudas por chat o audio."},
                    {"tiempo": "07:35 - 07:40 (5m)", "fase": "Check & Save", "accion": "Verificación del progreso en vivo y guardado en la nube / repositorio. Recordatorio del entregable semanal."}
                ],
                "prompt_maestro": prompt_m,
                "recursos": recursos_list,
                "troubleshooting": [
                    "Si el alumno se queda atrás: compartir el enlace del código base o plantilla por el chat de la videollamada para que continúe desde el punto actual.",
                    "Si hay errores visuales: recordar verificar la consola del navegador con F12 o revisar que no falten etiquetas de cierre."
                ],
                "entregable_viernes": f"Captura o enlace público del proyecto con el componente de la semana ({titulo}) funcionando."
            })

        enriched_4to.append({
            "modulo_id": mod["id"],
            "mes": mod["mes"],
            "titulo_modulo": mod["titulo"],
            "semanas": semanas_tutor
        })

    # Enrich all 9 modules of 5to
    enriched_5to = []
    for mod in build_website.modules_5to:
        semanas_tutor = []
        for sem in mod["semanas"]:
            w_num = sem["semana"]
            titulo = sem["titulo"]
            comp = sem["componente"]
            metod = sem["metodologia"]
            hab = sem["habilidad"]

            # Contextual intelligence for 5th grade
            if "Soporte" in mod["titulo"] or "Doctor PC" in mod["titulo"]:
                prompt_m = f"Actúa como un especialista de soporte técnico de nivel 2. Explica paso a paso el diagnóstico y solución para {titulo}, con un lenguaje claro, profesional y empático."
                recursos_list = [
                    {"nombre": "CrystalDiskInfo Portable", "tipo": "Software Diagnóstico", "url": "https://crystalmark.info/", "nota": "Lectura en 1 clic de salud SMART de discos SSD/HDD."},
                    {"nombre": "HWMonitor Portable", "tipo": "Monitoreo Térmico", "url": "https://www.cpuid.com/softwares/hwmonitor.html", "nota": "Sensores de temperatura en tiempo real."},
                    {"nombre": "RustDesk / AnyDesk", "tipo": "Control Remoto", "url": "https://rustdesk.com/", "nota": "Software de asistencia remota liviano y seguro."}
                ]
            elif "Redes" in mod["titulo"] or "APIs" in mod["titulo"]:
                prompt_m = f"Crea un ejemplo de código en JavaScript que consuma una API pública gratuita para {titulo} usando fetch() moderno y muestre los datos en una tarjeta visual interactiva."
                recursos_list = [
                    {"nombre": "PokeAPI (API Oficial de Pokémon)", "tipo": "API Pública Gratuita", "url": "https://pokeapi.co/", "nota": "Datos, imágenes animadas y estadísticas de Pokémon en JSON."},
                    {"nombre": "OpenWeather API / WeatherAPI", "tipo": "API de Clima", "url": "https://openweathermap.org/", "nota": "Clima en vivo por ciudad con iconos visuales."},
                    {"nombre": "Thunder Client (Extensión VS Code)", "tipo": "Cliente HTTP", "url": "#", "nota": "Para probar peticiones GET y POST dentro de VS Code."}
                ]
            elif "Dashboards" in mod["titulo"] or "TIC" in mod["titulo"]:
                prompt_m = f"Actúa como un consultor de negocios y genera las fórmulas avanzadas de Google Sheets para {titulo}. Explica cómo estructurar un panel de KPIs visual e interactivo."
                recursos_list = [
                    {"nombre": "Google Sheets & Google Forms", "tipo": "Suite en la Nube", "url": "https://docs.google.com/spreadsheets", "nota": "Vinculación automática de formularios y hojas de cálculo."},
                    {"nombre": "Plantilla Dashboard Empresarial", "tipo": "Google Sheet Template", "url": "#", "nota": "Panel con gráficos de velocímetro y tarjetas de KPIs."}
                ]
            elif "Multimedia" in mod["titulo"] or "OBS" in mod["titulo"]:
                prompt_m = f"Escribe el guion para un video pitch de 60 segundos sobre un producto tecnológico, siguiendo la estructura: Gancho (10s) -> Dolor del cliente (15s) -> Solución demostrada (25s) -> Llamado a la acción (10s)."
                recursos_list = [
                    {"nombre": "OBS Studio", "tipo": "Software de Grabación", "url": "https://obsproject.com/", "nota": "Grabación de pantalla profesional a 1080p sin marcas de agua."},
                    {"nombre": "CapCut Desktop", "tipo": "Editor de Video", "url": "https://www.capcut.com/", "nota": "Edición ágil con subtítulos automáticos y transiciones modernas."}
                ]
            elif "Firebase" in mod["titulo"] and "Full-Stack" not in mod["titulo"]:
                prompt_m = f"Actúa como un arquitecto de la nube de Google Cloud. Explica cómo crear un proyecto en Firebase Console, habilitar Cloud Firestore en modo prueba y configurar Authentication con Google en 5 pasos sencillos."
                recursos_list = [
                    {"nombre": "Google Firebase Console", "tipo": "Backend Serverless", "url": "https://firebase.google.com/", "nota": "Base de datos Firestore en tiempo real y autenticación con Google."},
                    {"nombre": "Firebase SDK Web v9 / v10", "tipo": "Librería Oficial", "url": "https://firebase.google.com/docs/web/setup", "nota": "Scripts de conexión plug-and-play."}
                ]
            elif "VIBE CODING Full-Stack con Firebase" in mod["titulo"]:
                prompt_m = f"Genera una aplicación web completa con Vibe Coding conectada a Firebase Firestore para {titulo}. Incluye formulario para guardar registros, lista que se actualiza en tiempo real al instante y botón para eliminar."
                recursos_list = [
                    {"nombre": "Cursor / v0.dev / Bolt.new", "tipo": "Herramienta Vibe Coding", "url": "https://bolt.new", "nota": "Generación de código Full-Stack guiada por IA."},
                    {"nombre": "Plantilla Firebase Config Snippet", "tipo": "Código Base", "url": "#", "nota": "Bloque listo para pegar las credenciales de Firebase."}
                ]
            elif "Inteligencia Artificial" in mod["titulo"]:
                prompt_m = f"Conecta la API de Gemini (o OpenAI) a una página web interactiva para {titulo}. Pídele al usuario una consulta y genera una respuesta personalizada con formato enriquecido en pantalla."
                recursos_list = [
                    {"nombre": "Google AI Studio (Gemini API Key)", "tipo": "Portal de Desarrolladores", "url": "https://aistudio.google.com/", "nota": "Generación gratuita de claves de API para Gemini 1.5 Flash."},
                    {"nombre": "OpenAI / Hugging Face", "tipo": "Modelos de IA", "url": "https://huggingface.co/", "nota": "Modelos y playgrounds alternativos."}
                ]
            elif "Agentes Autónomos" in mod["titulo"]:
                prompt_m = f"Diseña la arquitectura y el prompt del sistema de un Agente de IA para atención de clientes de una tienda online. El agente debe responder dudas, consultar precios y guardar el pedido en la base de datos."
                recursos_list = [
                    {"nombre": "n8n / Make.com (Flujos de Automatización)", "tipo": "Automatización No-Code", "url": "https://n8n.io/", "nota": "Conexión de webhooks y agentes con mensajería."},
                    {"nombre": "Telegram Bot API / Discord Webhooks", "tipo": "Canales de Mensajería", "url": "#", "nota": "Notificaciones instantáneas de pedidos en el celular."}
                ]
            else: # Seminario Final
                prompt_m = f"Actúa como un mentor de startups digitales. Estructura el plan de lanzamiento comercial para {titulo}, integrando una pasarela de pago como Gumroad o Lemon Squeezy en una landing page de alto impacto."
                recursos_list = [
                    {"nombre": "Gumroad / Lemon Squeezy", "tipo": "Pasarela de Cobro Global", "url": "https://gumroad.com/", "nota": "Cobros con tarjeta de crédito internacional con 1 botón incrustado."},
                    {"nombre": "Firebase Hosting / Vercel Pro", "tipo": "Infraestructura", "url": "https://firebase.google.com/products/hosting", "nota": "Dominio seguro con certificado SSL gratuito."}
                ]

            semanas_tutor.append({
                "semana": w_num,
                "titulo": titulo,
                "objetivo": hab,
                "vibe_gancho": f"¡Buenos días futuros graduados! Hoy dominamos: {titulo}. En 40 minutos dejaremos una función profesional lista.",
                "minuto_a_minuto": [
                    {"tiempo": "07:00 - 07:05 (5m)", "fase": "El Vibe del Proyecto", "accion": f"Planteamiento del problema real: ¿Por qué las empresas pagan miles de dólares por implementar {titulo}? Mostrar la solución funcionando."},
                    {"tiempo": "07:05 - 07:20 (15m)", "fase": "Live Vibe Engineering", "accion": f"El tutor guía en vivo a la IA con el Prompt Maestro y explica la arquitectura: {metod} Depuración visual en vivo."},
                    {"tiempo": "07:20 - 07:35 (15m)", "fase": "Iteración Activa del Alumno", "accion": "Los estudiantes clonan la función, conectan sus credenciales, adaptan los campos a su producto propio y prueban en vivo."},
                    {"tiempo": "07:35 - 07:40 (5m)", "fase": "Deploy & Save", "accion": "Publicación o confirmación de guardado en la nube. Pase de lista activo y retroalimentación express."}
                ],
                "prompt_maestro": prompt_m,
                "recursos": recursos_list,
                "troubleshooting": [
                    "Si falla una clave de API o credencial de Firebase: recordar que no deben compartirse públicamente en GitHub y revisar que las reglas de seguridad de Firestore permitan lectura/escritura en modo prueba.",
                    "Si no se actualiza el navegador: atajo Ctrl + Shift + R para forzar recarga limpia sin caché."
                ],
                "entregable_viernes": f"Enlace en vivo o captura del producto funcionando con la integración de la semana ({titulo})."
            })

        enriched_5to.append({
            "modulo_id": mod["id"],
            "mes": mod["mes"],
            "titulo_modulo": mod["titulo"],
            "semanas": semanas_tutor
        })

    return enriched_4to, enriched_5to

# Generate data
tutor_data_4to, tutor_data_5to = enrich_remaining_modules()

html_template = """<!DOCTYPE html>
<html lang="es" class="dark">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Portal del Tutor | Guía de Clase & Recursos Diarios</title>
    <!-- Tailwind CSS CDN -->
    <script src="https://cdn.tailwindcss.com"></script>
    <script>
        tailwind.config = {
            darkMode: 'class',
            theme: {
                extend: {
                    colors: {
                        pagebg: '#080C17',
                        mainpanel: '#0E1626',
                        carddark: '#141F36',
                        cardhover: '#1B2B4A',
                        paneldark: '#0B111F',
                        subcard1: '#121E33',
                        subcard2: '#1C162A',
                        subcard3: '#0D211B',
                        subcard4: '#221910',
                        inkborder: '#223252',
                        coral: '#FF7575',
                        butter: '#FDE080',
                        babyblue: '#7AB3F7',
                        mint: '#5EEAD4',
                        purpleaccent: '#C084FC',
                    },
                    fontFamily: {
                        sans: ['Nunito', 'Plus Jakarta Sans', 'sans-serif'],
                        display: ['Outfit', 'Nunito', 'sans-serif'],
                        mono: ['JetBrains Mono', 'monospace'],
                    },
                    boxShadow: {
                        'fun': '0 4px 0 0 #04060C',
                        'fun-lg': '0 6px 0 0 #04060C',
                        'fun-sm': '0 2px 0 0 #04060C',
                        'fun-active': '0 1px 0 0 #04060C',
                    }
                }
            }
        }
    </script>
    <!-- Google Fonts -->
    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
    <link href="https://fonts.googleapis.com/css2?family=Nunito:wght@400;600;700;800;900&family=Outfit:wght@600;700;800;900&family=JetBrains+Mono:wght@500;700&display=swap" rel="stylesheet">
    <!-- Lucide Icons -->
    <script src="https://unpkg.com/lucide@latest"></script>
    <style>
        body {
            background-color: #080C17;
            background-image: radial-gradient(rgba(255, 255, 255, 0.04) 1px, transparent 1px);
            background-size: 26px 26px;
            color: #FFFFFF;
            font-family: 'Nunito', sans-serif;
            -webkit-font-smoothing: antialiased;
        }
        .heading-font {
            font-family: 'Outfit', sans-serif;
        }
        .no-scrollbar::-webkit-scrollbar {
            display: none;
        }
        .no-scrollbar {
            -ms-overflow-style: none;
            scrollbar-width: none;
        }
        ::-webkit-scrollbar {
            width: 6px;
            height: 6px;
        }
        ::-webkit-scrollbar-track {
            background: #0B111F;
        }
        ::-webkit-scrollbar-thumb {
            background: #223252;
            border-radius: 4px;
        }
        ::-webkit-scrollbar-thumb:hover {
            background: #38507E;
        }
        .toast {
            visibility: hidden;
            opacity: 0;
            transition: visibility 0.2s, opacity 0.2s linear;
        }
        .toast.show {
            visibility: visible;
            opacity: 1;
        }
    </style>
</head>
<body class="min-h-screen py-5 px-3 sm:px-6 lg:px-8 flex flex-col items-center">

    <!-- Toast de Notificación de Copiado -->
    <div id="toast" class="toast fixed bottom-6 right-6 z-50 flex items-center gap-3 bg-mint text-[#080C17] font-black px-5 py-3 rounded-2xl border-[2.5px] border-inkborder shadow-fun-lg">
        <i data-lucide="check-circle-2" class="w-5 h-5 text-[#080C17]"></i>
        <span id="toast-msg">¡Prompt Maestro copiado al portapapeles!</span>
    </div>

    <!-- Main Outer Container -->
    <div class="max-w-7xl w-full bg-mainpanel rounded-[28px] border-[3.5px] border-inkborder shadow-fun-lg p-4 sm:p-7 flex flex-col space-y-6">

        <!-- Top Header Navigation & Live Class Bar -->
        <header class="flex flex-col lg:flex-row items-center justify-between pb-5 border-b-[2.5px] border-inkborder/50 gap-4">
            
            <!-- Brand / Logo Area -->
            <div class="flex items-center space-x-3.5">
                <div class="w-13 h-13 p-2.5 rounded-2xl bg-butter border-[2.5px] border-inkborder flex items-center justify-center shadow-fun-sm rotate-[-2deg]">
                    <span class="text-2xl">👨‍🏫</span>
                </div>
                <div>
                    <div class="flex items-center gap-2">
                        <span class="px-2 py-0.5 rounded-md bg-coral/20 text-coral border border-coral/40 font-mono text-[10px] font-black uppercase tracking-wider">
                            Modo Tutor Oficial
                        </span>
                        <span class="text-xs font-bold text-slate-400">07:00 – 07:40 AM</span>
                    </div>
                    <h1 class="text-xl sm:text-2xl font-black text-white heading-font tracking-tight">
                        PORTAL DEL TUTOR & GUÍA DE CLASE
                    </h1>
                </div>
            </div>

            <!-- Grade Toggle & Link to Student Pensum -->
            <div class="flex flex-wrap items-center gap-2.5">
                
                <!-- Grade Selectors -->
                <div class="flex items-center gap-2 p-1 rounded-2xl bg-paneldark border-[2px] border-inkborder">
                    <button id="btn-tutor-4" onclick="setGrade(4)" class="px-4 py-2 rounded-xl text-xs sm:text-sm font-extrabold border-[2px] border-inkborder bg-coral text-[#0A0F1D] shadow-fun-sm transition-all">
                        4to: Web & 3D
                    </button>
                    <button id="btn-tutor-5" onclick="setGrade(5)" class="px-4 py-2 rounded-xl text-xs sm:text-sm font-extrabold border-[2px] border-transparent text-slate-300 hover:text-white transition-all">
                        5to: Firebase & IA
                    </button>
                </div>

                <!-- Link to Student Pensum -->
                <a href="index.html" class="px-4 py-2 rounded-xl text-xs sm:text-sm font-black border-[2px] border-inkborder bg-carddark hover:bg-cardhover text-slate-200 shadow-fun-sm flex items-center gap-2 transition-all">
                    <i data-lucide="external-link" class="w-4 h-4 text-butter"></i>
                    <span>Ver Pensum Alumnos</span>
                </a>

            </div>

        </header>

        <!-- LIVE CLASSROOM TIMER & PHASE CONTROLLER (07:00 a 07:40 AM) -->
        <div class="p-4 sm:p-5 rounded-2xl bg-paneldark border-[2.5px] border-inkborder flex flex-col md:flex-row items-center justify-between gap-4">
            
            <!-- Left: Interactive Timer Controls -->
            <div class="flex items-center gap-4">
                <div class="w-12 h-12 rounded-xl bg-carddark border-[2px] border-inkborder flex items-center justify-center text-butter shrink-0">
                    <i data-lucide="clock" class="w-6 h-6"></i>
                </div>
                <div>
                    <span class="text-[11px] font-black uppercase text-slate-400 font-mono block">Cronómetro de Clase (40 Minutos)</span>
                    <div class="flex items-center gap-3">
                        <span id="timer-display" class="font-mono text-2xl sm:text-3xl font-black text-white tracking-wider">00:00</span>
                        <span id="timer-phase-badge" class="px-2.5 py-0.5 rounded-lg bg-butter text-[#080C17] font-black text-xs">
                            FASE 1: El Vibe del Día (5m)
                        </span>
                    </div>
                </div>
            </div>

            <!-- Center: 4 Phase Progress Bar -->
            <div class="w-full md:w-80 flex flex-col space-y-1.5">
                <div class="flex justify-between text-[10px] font-mono text-slate-400 font-bold">
                    <span class="text-butter">0-5m Vibe</span>
                    <span class="text-babyblue">5-20m Demo</span>
                    <span class="text-mint">20-35m Hands-on</span>
                    <span class="text-purpleaccent">35-40m Check</span>
                </div>
                <div class="w-full h-3 bg-carddark rounded-full overflow-hidden border border-inkborder flex">
                    <div id="prog-p1" class="h-full bg-butter w-1/8 transition-all"></div>
                    <div id="prog-p2" class="h-full bg-babyblue w-3/8 transition-all opacity-40"></div>
                    <div id="prog-p3" class="h-full bg-mint w-3/8 transition-all opacity-40"></div>
                    <div id="prog-p4" class="h-full bg-purpleaccent w-1/8 transition-all opacity-40"></div>
                </div>
            </div>

            <!-- Right: Action Buttons -->
            <div class="flex items-center gap-2">
                <button id="btn-timer-toggle" onclick="toggleTimer()" class="px-4 py-2 rounded-xl bg-mint hover:bg-mint/90 text-[#080C17] border-[2px] border-inkborder font-black text-xs shadow-fun-sm flex items-center gap-1.5 active:translate-y-0.5">
                    <i id="timer-icon" data-lucide="play" class="w-4 h-4"></i>
                    <span id="timer-btn-text">Iniciar Clase</span>
                </button>
                <button onclick="resetTimer()" title="Reiniciar cronómetro" class="p-2 rounded-xl bg-carddark hover:bg-cardhover text-slate-300 border-[2px] border-inkborder font-bold text-xs shadow-fun-sm">
                    <i data-lucide="rotate-ccw" class="w-4 h-4"></i>
                </button>
            </div>

        </div>

        <!-- QUICK PRE-CLASS CHECKLIST (3 Minutos Antes de las 07:00 AM) -->
        <div class="p-3 sm:p-4 rounded-xl bg-carddark/60 border-[2px] border-inkborder/80 flex flex-col md:flex-row items-center justify-between gap-3 text-xs">
            <div class="flex items-center gap-2 font-black text-amber-300 shrink-0">
                <i data-lucide="list-checks" class="w-4 h-4"></i>
                <span>Checklist Pre-Clase (06:55 AM):</span>
            </div>
            <div class="flex flex-wrap items-center gap-3 text-slate-300 font-bold">
                <label class="flex items-center gap-1.5 cursor-pointer hover:text-white">
                    <input type="checkbox" class="rounded bg-paneldark border-inkborder text-mint focus:ring-0">
                    <span>1. Sala Google Meet abierta</span>
                </label>
                <label class="flex items-center gap-1.5 cursor-pointer hover:text-white">
                    <input type="checkbox" class="rounded bg-paneldark border-inkborder text-mint focus:ring-0">
                    <span>2. Grabar llamada (07:00 AM en punto)</span>
                </label>
                <label class="flex items-center gap-1.5 cursor-pointer hover:text-white">
                    <input type="checkbox" class="rounded bg-paneldark border-inkborder text-mint focus:ring-0">
                    <span>3. Pestañas de recursos listas</span>
                </label>
                <label class="flex items-center gap-1.5 cursor-pointer hover:text-white">
                    <input type="checkbox" class="rounded bg-paneldark border-inkborder text-mint focus:ring-0">
                    <span>4. Prompt Maestro copiado</span>
                </label>
            </div>
        </div>

        <!-- SEARCH BAR & MODULE HORIZONTAL CAROUSEL -->
        <div class="space-y-3">
            
            <div class="flex flex-col sm:flex-row items-center justify-between gap-3">
                <div class="flex items-center gap-2 text-xs font-black text-slate-300 uppercase tracking-wider">
                    <i data-lucide="book-open" class="w-4 h-4 text-butter"></i>
                    <span>Módulos de la Especialidad</span>
                </div>

                <!-- Search Input in Real Time -->
                <div class="relative w-full sm:w-80">
                    <i data-lucide="search" class="w-4 h-4 text-slate-400 absolute left-3 top-2.5"></i>
                    <input type="text" id="tutor-search" oninput="handleSearch(this.value)" placeholder="Buscar tema, prompt o herramienta..." 
                           class="w-full pl-9 pr-3 py-1.5 rounded-xl bg-paneldark border-[2px] border-inkborder text-xs text-white placeholder-slate-400 focus:outline-none focus:border-butter transition font-bold">
                </div>
            </div>

            <!-- Horizontal Module Badges Bar -->
            <div id="modules-horizontal-bar" class="flex gap-2.5 overflow-x-auto no-scrollbar py-1">
                <!-- Injected via JavaScript -->
            </div>

        </div>

        <!-- ACTIVE MODULE TITLE & WEEK SELECTOR (S1, S2, S3, S4) -->
        <div class="p-4 sm:p-6 rounded-2xl bg-paneldark border-[2.5px] border-inkborder space-y-4">
            
            <!-- Module Title Banner -->
            <div class="flex flex-col md:flex-row md:items-center justify-between gap-3 pb-3 border-b-[2px] border-inkborder/60">
                <div>
                    <span id="active-mod-badge" class="px-3 py-1 rounded-full text-[11px] font-black uppercase font-mono bg-coral text-[#080C17] border border-inkborder shadow-fun-sm inline-block mb-1.5">
                        Módulo 1 • Mes 1
                    </span>
                    <h2 id="active-mod-title" class="text-xl sm:text-2xl font-black text-white heading-font">
                        Cargando Módulo...
                    </h2>
                </div>

                <!-- 4 Weeks Tab Buttons -->
                <div id="weeks-selector-container" class="flex items-center gap-2 bg-carddark p-1.5 rounded-xl border-[2px] border-inkborder">
                    <!-- S1, S2, S3, S4 buttons injected dynamically -->
                </div>
            </div>

            <!-- DETAILED LESSON PLANNER & RESOURCES CONTAINER -->
            <div id="lesson-detail-container" class="space-y-6">
                <!-- Dynamically Rendered -->
            </div>

        </div>

        <!-- FOOTER -->
        <footer class="pt-4 border-t-[2px] border-inkborder/50 flex flex-col sm:flex-row items-center justify-between text-xs text-slate-400 gap-3">
            <div class="flex items-center gap-2">
                <span class="w-2.5 h-2.5 rounded-full bg-mint animate-pulse"></span>
                <span class="font-bold">Guía Pedagógica Oficial para Docentes • Bachillerato en Computación</span>
            </div>
            <div class="flex items-center gap-3">
                <a href="index.html" class="hover:text-butter transition font-bold">Ir a Sitio de Alumnos</a>
                <span>•</span>
                <span class="font-bold text-slate-400">40 min diarios • Cero tareas para el hogar</span>
            </div>
        </footer>

    </div>

    <!-- Application Script -->
    <script>
        const data4to = """ + json.dumps(tutor_data_4to, ensure_ascii=False) + """;
        const data5to = """ + json.dumps(tutor_data_5to, ensure_ascii=False) + """;

        let currentGrade = 4;
        let selectedModuleIndex = 0;
        let selectedWeekIndex = 0;

        // Timer State
        let timerSeconds = 0;
        let timerInterval = null;
        let timerRunning = false;

        function setGrade(grade) {
            currentGrade = grade;
            selectedModuleIndex = 0;
            selectedWeekIndex = 0;

            const btn4 = document.getElementById('btn-tutor-4');
            const btn5 = document.getElementById('btn-tutor-5');

            if (grade === 4) {
                btn4.className = "px-4 py-2 rounded-xl text-xs sm:text-sm font-extrabold border-[2px] border-inkborder bg-coral text-[#0A0F1D] shadow-fun-sm transition-all";
                btn5.className = "px-4 py-2 rounded-xl text-xs sm:text-sm font-extrabold border-[2px] border-transparent text-slate-300 hover:text-white transition-all";
            } else {
                btn5.className = "px-4 py-2 rounded-xl text-xs sm:text-sm font-extrabold border-[2px] border-inkborder bg-babyblue text-[#0A0F1D] shadow-fun-sm transition-all";
                btn4.className = "px-4 py-2 rounded-xl text-xs sm:text-sm font-extrabold border-[2px] border-transparent text-slate-300 hover:text-white transition-all";
            }

            renderModulesBar();
            renderActiveLesson();
        }

        function getCurrentModules() {
            return currentGrade === 4 ? data4to : data5to;
        }

        function renderModulesBar() {
            const modules = getCurrentModules();
            const container = document.getElementById('modules-horizontal-bar');

            container.innerHTML = modules.map((m, idx) => {
                const isSelected = idx === selectedModuleIndex;
                const activeClass = isSelected 
                    ? "bg-butter text-[#080C17] border-inkborder shadow-fun-sm" 
                    : "bg-carddark text-slate-300 border-inkborder hover:bg-cardhover hover:text-white";

                return `
                    <button onclick="selectModule(${idx})" class="px-3.5 py-2 rounded-xl border-[2px] text-xs font-black shrink-0 transition-all flex items-center gap-2 ${activeClass}">
                        <span class="w-5 h-5 rounded-md ${isSelected ? 'bg-[#080C17] text-butter' : 'bg-paneldark text-slate-400'} flex items-center justify-center font-mono text-[10px]">
                            M${m.mes}
                        </span>
                        <span class="truncate max-w-[170px]">${m.titulo_modulo}</span>
                    </button>
                `;
            }).join('');
        }

        function selectModule(idx) {
            selectedModuleIndex = idx;
            selectedWeekIndex = 0;
            renderModulesBar();
            renderActiveLesson();
        }

        function selectWeek(wIdx) {
            selectedWeekIndex = wIdx;
            renderActiveLesson();
        }

        function renderActiveLesson() {
            const modules = getCurrentModules();
            const mod = modules[selectedModuleIndex];
            if (!mod) return;

            // Update Module Header
            document.getElementById('active-mod-badge').innerText = `MÓDULO ${mod.mes} • 4 SEMANAS`;
            document.getElementById('active-mod-title').innerText = mod.titulo_modulo;

            // Render Week Selector Tabs (S1, S2, S3, S4)
            const weeksContainer = document.getElementById('weeks-selector-container');
            weeksContainer.innerHTML = mod.semanas.map((s, idx) => {
                const isSelected = idx === selectedWeekIndex;
                const btnClass = isSelected 
                    ? "bg-coral text-[#080C17] font-black shadow-fun-sm" 
                    : "text-slate-300 hover:text-white font-bold";

                return `
                    <button onclick="selectWeek(${idx})" class="px-3 py-1.5 rounded-lg text-xs transition-all ${btnClass}">
                        Semana ${s.semana}
                    </button>
                `;
            }).join('');

            // Active Week Data
            const sem = mod.semanas[selectedWeekIndex];
            if (!sem) return;

            const lessonContainer = document.getElementById('lesson-detail-container');

            lessonContainer.innerHTML = `
                <!-- Lesson Title & Single Objective -->
                <div class="p-4 rounded-xl bg-subcard1 border-[2px] border-coral/60 space-y-1">
                    <div class="flex items-center justify-between flex-wrap gap-2">
                        <span class="text-coral font-black text-xs uppercase tracking-wider font-mono">
                            LECCIÓN SEMANA ${sem.semana} • SESIÓN EN VIVO 40 MINUTOS
                        </span>
                        <span class="text-[11px] font-bold text-slate-300 bg-paneldark px-2.5 py-1 rounded-lg border border-inkborder">
                            Horario: 07:00 a 07:40 AM
                        </span>
                    </div>
                    <h3 class="text-lg sm:text-xl font-black text-white heading-font">${sem.titulo}</h3>
                    <p class="text-xs sm:text-sm font-bold text-slate-200">
                        <span class="text-butter font-black">🎯 Objetivo Maestro:</span> ${sem.objetivo}
                    </p>
                </div>

                <!-- 1. MINUTO A MINUTO DE LA SESIÓN DE 40 MINUTOS -->
                <div class="space-y-3">
                    <div class="flex items-center gap-2 font-black text-xs text-white uppercase tracking-wider">
                        <i data-lucide="timer" class="w-4 h-4 text-butter"></i>
                        <span>Estructura de la Clase en Vivo (07:00 a 07:40 AM)</span>
                    </div>

                    <div class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-3">
                        ${sem.minuto_a_minuto.map((m, idx) => {
                            const colors = [
                                { border: 'border-butter', badge: 'bg-butter text-[#080C17]', title: 'text-butter' },
                                { border: 'border-babyblue', badge: 'bg-babyblue text-[#080C17]', title: 'text-babyblue' },
                                { border: 'border-mint', badge: 'bg-mint text-[#080C17]', title: 'text-mint' },
                                { border: 'border-purpleaccent', badge: 'bg-purpleaccent text-[#080C17]', title: 'text-purpleaccent' }
                            ];
                            const c = colors[idx % 4];

                            return `
                                <div class="p-3.5 rounded-xl bg-carddark border-[2px] ${c.border}/60 space-y-2 flex flex-col justify-between shadow-fun-sm">
                                    <div>
                                        <div class="flex items-center justify-between mb-1.5">
                                            <span class="px-2 py-0.5 rounded text-[10px] font-black font-mono ${c.badge}">
                                                ${m.tiempo}
                                            </span>
                                        </div>
                                        <h5 class="text-xs font-black ${c.title} uppercase tracking-wide mb-1">${m.fase}</h5>
                                        <p class="text-xs font-bold text-slate-200 leading-relaxed">${m.accion}</p>
                                    </div>
                                </div>
                            `;
                        }).join('')}
                    </div>
                </div>

                <!-- 2. PROMPT MAESTRO DE LA CLASE (LISTO PARA COPIAR) -->
                <div class="p-4 sm:p-5 rounded-xl bg-subcard2 border-[2px] border-purpleaccent/60 space-y-3 shadow-fun-sm">
                    <div class="flex items-center justify-between flex-wrap gap-2">
                        <div class="flex items-center gap-2 font-black text-purpleaccent text-xs uppercase tracking-wider">
                            <i data-lucide="sparkles" class="w-4 h-4 text-purpleaccent"></i>
                            <span>Prompt Maestro de la Clase (IA / Vibe Coding)</span>
                        </div>
                        <button onclick="copyPrompt(\`${sem.prompt_maestro.replace(/`/g, '\\`').replace(/\"/g, '&quot;')}\`)" class="px-3.5 py-1.5 rounded-lg bg-purpleaccent hover:bg-purpleaccent/90 text-[#080C17] font-black text-xs flex items-center gap-1.5 shadow-fun-sm transition-all active:translate-y-0.5">
                            <i data-lucide="copy" class="w-3.5 h-3.5"></i>
                            <span>Copiar Prompt Maestro</span>
                        </button>
                    </div>

                    <div class="p-3.5 rounded-xl bg-paneldark border border-inkborder text-slate-200 font-mono text-xs leading-relaxed select-all">
                        ${sem.prompt_maestro}
                    </div>
                    <p class="text-[11px] font-bold text-slate-400">
                        💡 <span class="text-slate-300">Tip para el Tutor:</span> Este prompt está calibrado para usarse directamente en v0, ChatGPT, Bolt, Cursor o Gemini. Puedes proyectarlo o pegarlo en el chat de Google Meet al inicio de la fase práctica.
                    </p>
                </div>

                <!-- 3. RECURSOS Y HERRAMIENTAS ESPECÍFICAS DE LA CLASE -->
                <div class="space-y-3">
                    <div class="flex items-center gap-2 font-black text-xs text-white uppercase tracking-wider">
                        <i data-lucide="wrench" class="w-4 h-4 text-mint"></i>
                        <span>Recursos y Herramientas a Abrir en Esta Clase</span>
                    </div>

                    <div class="grid grid-cols-1 md:grid-cols-3 gap-3">
                        ${sem.recursos.map(r => `
                            <div class="p-3.5 rounded-xl bg-carddark border-[2px] border-mint/50 space-y-2 flex flex-col justify-between shadow-fun-sm">
                                <div>
                                    <div class="flex items-center justify-between mb-1">
                                        <span class="px-2 py-0.5 rounded text-[10px] font-black font-mono bg-mint/20 text-mint border border-mint/40">
                                            ${r.tipo}
                                        </span>
                                    </div>
                                    <h5 class="text-sm font-black text-white">${r.nombre}</h5>
                                    <p class="text-xs font-bold text-slate-300 mt-1">${r.nota}</p>
                                </div>
                                ${r.url && r.url !== '#' ? `
                                    <a href="${r.url}" target="_blank" rel="noopener noreferrer" class="mt-2 inline-flex items-center gap-1.5 text-xs font-black text-butter hover:underline">
                                        <span>Abrir Enlace Oficial</span>
                                        <i data-lucide="external-link" class="w-3 h-3"></i>
                                    </a>
                                ` : ''}
                            </div>
                        `).join('')}
                    </div>
                </div>

                <!-- 4. TROUBLESHOOTING & ENTREGABLE DEL VIERNES -->
                <div class="grid grid-cols-1 md:grid-cols-2 gap-4 text-xs">
                    
                    <!-- Troubleshooting -->
                    <div class="p-4 rounded-xl bg-subcard4 border-[2px] border-amber-500/60 space-y-2 shadow-fun-sm">
                        <div class="flex items-center gap-2 font-black text-amber-400 text-xs uppercase tracking-wide">
                            <i data-lucide="alert-triangle" class="w-4 h-4 text-amber-400"></i>
                            <span>Troubleshooting Rápido (Antídoto a Bloqueos)</span>
                        </div>
                        <ul class="space-y-1.5 list-disc list-inside text-slate-200 font-bold leading-relaxed">
                            ${sem.troubleshooting.map(t => `<li>${t}</li>`).join('')}
                        </ul>
                    </div>

                    <!-- Entregable Semanal & Asincrónico -->
                    <div class="p-4 rounded-xl bg-subcard3 border-[2px] border-mint/60 space-y-2 shadow-fun-sm">
                        <div class="flex items-center gap-2 font-black text-mint text-xs uppercase tracking-wide">
                            <i data-lucide="check-square" class="w-4 h-4 text-mint"></i>
                            <span>Entregable del Viernes (40% de la Nota Semanal)</span>
                        </div>
                        <p class="text-slate-200 font-bold leading-relaxed">
                            ${sem.entregable_viernes}
                        </p>
                        <div class="pt-1 text-[11px] font-bold text-slate-400">
                            📹 <span class="text-slate-300">Si un alumno falta a las 7:00 AM:</span> Descarga la Guía Asincrónica de 1 pág y ve la grabación en la plataforma escolar.
                        </div>
                    </div>

                </div>
            `;

            lucide.createIcons();
        }

        // Live Class Timer Implementation
        function toggleTimer() {
            const btn = document.getElementById('btn-timer-toggle');
            const icon = document.getElementById('timer-icon');
            const btnText = document.getElementById('timer-btn-text');

            if (!timerRunning) {
                // Start
                timerRunning = true;
                btnText.innerText = "Pausar";
                btn.className = "px-4 py-2 rounded-xl bg-coral hover:bg-coral/90 text-[#080C17] border-[2px] border-inkborder font-black text-xs shadow-fun-sm flex items-center gap-1.5 active:translate-y-0.5";
                timerInterval = setInterval(updateTimer, 1000);
            } else {
                // Pause
                timerRunning = false;
                btnText.innerText = "Reanudar";
                btn.className = "px-4 py-2 rounded-xl bg-mint hover:bg-mint/90 text-[#080C17] border-[2px] border-inkborder font-black text-xs shadow-fun-sm flex items-center gap-1.5 active:translate-y-0.5";
                clearInterval(timerInterval);
            }
            lucide.createIcons();
        }

        function resetTimer() {
            clearInterval(timerInterval);
            timerRunning = false;
            timerSeconds = 0;
            document.getElementById('timer-display').innerText = "00:00";
            document.getElementById('timer-btn-text').innerText = "Iniciar Clase";
            document.getElementById('btn-timer-toggle').className = "px-4 py-2 rounded-xl bg-mint hover:bg-mint/90 text-[#080C17] border-[2px] border-inkborder font-black text-xs shadow-fun-sm flex items-center gap-1.5 active:translate-y-0.5";
            updatePhaseUI(0);
        }

        function updateTimer() {
            timerSeconds++;
            const mins = Math.floor(timerSeconds / 60);
            const secs = timerSeconds % 60;

            const formatted = `${String(mins).padStart(2, '0')}:${String(secs).padStart(2, '0')}`;
            document.getElementById('timer-display').innerText = formatted;

            updatePhaseUI(mins);

            // Finish after 40 mins
            if (mins >= 40) {
                clearInterval(timerInterval);
                timerRunning = false;
                alert("⏰ ¡Fin de los 40 minutos de clase! Es hora del Check & Save y despedida.");
            }
        }

        function updatePhaseUI(mins) {
            const badge = document.getElementById('timer-phase-badge');
            const p1 = document.getElementById('prog-p1');
            const p2 = document.getElementById('prog-p2');
            const p3 = document.getElementById('prog-p3');
            const p4 = document.getElementById('prog-p4');

            if (mins < 5) {
                badge.innerText = "FASE 1: El Vibe del Día (0-5m)";
                badge.className = "px-2.5 py-0.5 rounded-lg bg-butter text-[#080C17] font-black text-xs";
                p1.className = "h-full bg-butter w-1/8 transition-all opacity-100";
                p2.className = "h-full bg-babyblue w-3/8 transition-all opacity-40";
                p3.className = "h-full bg-mint w-3/8 transition-all opacity-40";
                p4.className = "h-full bg-purpleaccent w-1/8 transition-all opacity-40";
            } else if (mins < 20) {
                badge.innerText = "FASE 2: Live Demo del Tutor (5-20m)";
                badge.className = "px-2.5 py-0.5 rounded-lg bg-babyblue text-[#080C17] font-black text-xs";
                p1.className = "h-full bg-butter w-1/8 transition-all opacity-60";
                p2.className = "h-full bg-babyblue w-3/8 transition-all opacity-100";
                p3.className = "h-full bg-mint w-3/8 transition-all opacity-40";
                p4.className = "h-full bg-purpleaccent w-1/8 transition-all opacity-40";
            } else if (mins < 35) {
                badge.innerText = "FASE 3: Práctica de Alumnos (20-35m)";
                badge.className = "px-2.5 py-0.5 rounded-lg bg-mint text-[#080C17] font-black text-xs";
                p1.className = "h-full bg-butter w-1/8 transition-all opacity-60";
                p2.className = "h-full bg-babyblue w-3/8 transition-all opacity-60";
                p3.className = "h-full bg-mint w-3/8 transition-all opacity-100";
                p4.className = "h-full bg-purpleaccent w-1/8 transition-all opacity-40";
            } else {
                badge.innerText = "FASE 4: Check & Save / Cierre (35-40m)";
                badge.className = "px-2.5 py-0.5 rounded-lg bg-purpleaccent text-[#080C17] font-black text-xs";
                p1.className = "h-full bg-butter w-1/8 transition-all opacity-60";
                p2.className = "h-full bg-babyblue w-3/8 transition-all opacity-60";
                p3.className = "h-full bg-mint w-3/8 transition-all opacity-60";
                p4.className = "h-full bg-purpleaccent w-1/8 transition-all opacity-100";
            }
        }

        // Copy Prompt with Toast Notification
        function copyPrompt(text) {
            navigator.clipboard.writeText(text).then(() => {
                const toast = document.getElementById('toast');
                toast.classList.add('show');
                setTimeout(() => {
                    toast.classList.remove('show');
                }, 2500);
            });
        }

        // Search Filter
        function handleSearch(term) {
            const query = term.toLowerCase().trim();
            if (!query) return;

            const modules = getCurrentModules();
            for (let mIdx = 0; mIdx < modules.length; mIdx++) {
                const mod = modules[mIdx];
                for (let wIdx = 0; wIdx < mod.semanas.length; wIdx++) {
                    const sem = mod.semanas[wIdx];
                    const content = (sem.titulo + " " + sem.objetivo + " " + sem.prompt_maestro + " " + JSON.stringify(sem.recursos)).toLowerCase();
                    if (content.includes(query)) {
                        selectedModuleIndex = mIdx;
                        selectedWeekIndex = wIdx;
                        renderModulesBar();
                        renderActiveLesson();
                        return;
                    }
                }
            }
        }

        // Initialize on load
        document.addEventListener('DOMContentLoaded', () => {
            renderModulesBar();
            renderActiveLesson();
            lucide.createIcons();
        });
    </script>
</body>
</html>
"""

with open("guia_tutor.html", "w", encoding="utf-8") as f:
    f.write(html_template)

print("Tutor Guide Website (guia_tutor.html) generated successfully!")
