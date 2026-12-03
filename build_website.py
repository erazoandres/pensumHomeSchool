# -*- coding: utf-8 -*-
"""
Script to generate the interactive, modern Pensum Website
"""
import json

modules_4to = [
    {
        "id": "4-1",
        "mes": 1,
        "titulo": "Hardware Práctico & Laboratorio Gamer: Arma y Personaliza tu Estación",
        "tagline": "Simulador 3D tipo videojuego, estación de trabajo personalizada y cero fricción",
        "icono": "gamepad-2",
        "color": "from-blue-500 to-cyan-500",
        "tag": "Hardware & Gaming Lab",
        "proyecto": "Showroom Virtual: Mi Estación Gamer (BattleStation) y Ficha Interactiva",
        "semanas": [
            {
                "semana": 1,
                "titulo": "Desarmando y Ensamblando una PC Gamer en 3D",
                "componente": "Arquitectura interna con analogías de videojuegos: CPU (cerebro), GPU (gráficos 3D), RAM (mochila rápida) y SSD NVMe (cofre del tesoro).",
                "metodologia": "Misión interactiva con simulador 3D web (estilo PC Building Simulator). Ensamblan componentes, encienden luces RGB virtuales y celebran el arranque exitoso sin riesgo físico.",
                "habilidad": "Identificar sin miedo cualquier pieza interna de una PC/laptop, comprendiendo su función con analogías visuales claras y divertidas.",
                "justificacion": "Quita el miedo a la tecnología desde la primera clase; aprender jugando genera entusiasmo inmediato y curiosidad para conectarse a las 7:00 AM."
            },
            {
                "semana": 2,
                "titulo": "El Desafío de los Cables y Conexiones: Misión Detective",
                "componente": "Conectividad moderna: USB-C, Thunderbolt, HDMI 2.1, DisplayPort y adaptadores para streaming, consolas y doble pantalla.",
                "metodologia": "Juego de rol 'Detective de Conexiones': quiz interactivo en vivo y reto express de 5 minutos conectando un celular o tablet como segunda pantalla de la PC.",
                "habilidad": "Elegir el cable y puerto exacto para monitores, audífonos o controles sin perder velocidad de transmisión ni calidad de imagen.",
                "justificacion": "Resuelve dilemas tecnológicos cotidianos del estudiante de forma lúdica y práctica, logrando victorias rápidas y tangibles en casa."
            },
            {
                "semana": 3,
                "titulo": "Tunear la Nave de Código: VS Code Gamer, Temas Neón y Mascotas",
                "componente": "Configuración amigable de Visual Studio Code: temas de alto impacto visual (Cyberpunk, SynthWave, Dracula) y extensiones lúdicas (VS Code Pets).",
                "metodologia": "Taller 'Pimp My Code': configuran su editor con un instalador guiado, activan su mascota virtual (un gatito o dragón caminando en pantalla) y efectos visuales al escribir.",
                "habilidad": "Instalar, personalizar y dominar el editor de software más prestigioso del mundo sintiéndolo como su videojuego favorito.",
                "justificacion": "Cero fricción de instalación; transformar el editor de código en un espacio lúdico y visual elimina la intimidación inicial hacia la programación."
            },
            {
                "semana": 4,
                "titulo": "Proyecto Modular 1: Showroom de mi BattleStation",
                "componente": "Integración visual de especificaciones de hardware y personalización de la estación de trabajo digital.",
                "metodologia": "Feria de BattleStations en vivo: usan una plantilla interactiva para diseñar la tarjeta de su PC soñada con barras de poder estilo RPG/Pokémon y su VS Code tuneado.",
                "habilidad": "Documentar y presentar especificaciones técnicas de forma creativa y estética, lista para compartir con amigos y familia.",
                "justificacion": "Cierra el primer mes con un entregable divertido y visualmente gratificante que genera orgullo y motivación para continuar el año escolar."
            }
        ]
    },
    {
        "id": "4-2",
        "mes": 2,
        "titulo": "Organización Mágica de Archivos & Mi Portafolio Épico en GitHub",
        "tagline": "De la carpeta del caos a una bóveda digital con badges y trofeos en GitHub",
        "icono": "folder-git-2",
        "color": "from-emerald-500 to-teal-500",
        "tag": "Git & Bóveda Digital",
        "proyecto": "Perfil Épico en GitHub con Badges, Trofeos y Portafolio Visual",
        "semanas": [
            {
                "semana": 1,
                "titulo": "Misión Limpieza Galáctica: De 'Carpeta del Caos' a Bóveda Secreta",
                "componente": "Jerarquía de almacenamiento, nombres estandarizados y carpetas maestras con emojis temáticos (📁 🚀 Proyectos, 🎮 Juegos, 🎨 Diseños).",
                "metodologia": "Reto 'Inventario de Minecraft': los alumnos reciben un paquete de archivos revueltos y compiten por organizar su bóveda digital en 15 minutos con insignias de velocidad.",
                "habilidad": "Estructurar archivos digitales de forma ordenada e intuitiva, asegurando que nunca más se extravíe un trabajo escolar o proyecto.",
                "justificacion": "Convierte una tarea tradicionalmente aburrida en un juego de velocidad y orden con recompensa visual inmediata y paz mental."
            },
            {
                "semana": 2,
                "titulo": "Caza de Archivos Espías: Memes, Stickers Transparentes y Formatos",
                "componente": "Formatos digitales clave (`.png` transparente, `.webp`, `.pdf`, `.zip`, `.html`), compresión y detección de extensiones trampa.",
                "metodologia": "Laboratorio de Stickers y Memes: crean un sticker transparente sin fondo para Discord/WhatsApp, empaquetan un regalo en `.zip` y juegan 'Among Us' detectando archivos camuflados.",
                "habilidad": "Diferenciar formatos de archivos al instante, optimizar recursos visuales para internet y evitar trampas de malware camuflado.",
                "justificacion": "Ciberhigiene y cultura digital aprendida a través de la creación de stickers y memes familiares para los estudiantes."
            },
            {
                "semana": 3,
                "titulo": "GitHub para Creadores: La Nube Mágica de Drag & Drop",
                "componente": "Control de versiones visual: repositorios públicos en GitHub y sincronización arrastrando y soltando (100% libre de comandos de consola).",
                "metodologia": "Misión 'Sube tu tesoro al mundo': crean su cuenta con avatar pixel-art o IA, arrastran su carpeta al navegador y celebran con animación de confeti su primer repositorio en vivo.",
                "habilidad": "Publicar y respaldar proyectos en GitHub con total fluidez mediante la interfaz visual moderna que usan millones de creadores.",
                "justificacion": "Eliminar la terminal de Git en las primeras etapas reduce la fricción a cero, permitiendo que el alumno se sienta parte de la comunidad global de programadores."
            },
            {
                "semana": 4,
                "titulo": "Proyecto Modular 2: Perfil Épico en GitHub con Trofeos",
                "componente": "Diseño de README interactivo con Markdown visual, badges coleccionables de tecnologías, videojuegos y estadísticas animadas.",
                "metodologia": "Showcase de perfiles: con un generador visual de plantillas eligen sus habilidades favoritas, barritas de progreso y gifs, publicando su perfil profesional en vivo.",
                "habilidad": "Crear una carta de presentación digital impactante en GitHub que funciona como currículum y portafolio público.",
                "justificacion": "Dota al estudiante de un activo digital propio que puede presumir con un link público, consolidando su autoestima y pertenencia técnica."
            }
        ]
    },
    {
        "id": "4-3",
        "mes": 3,
        "titulo": "Software Seguro, Mantenimiento y Virtualización",
        "tagline": "Instalaciones limpias, máquinas virtuales y protección total contra fallos",
        "icono": "shield-check",
        "color": "from-indigo-500 to-purple-500",
        "tag": "Seguridad & VM",
        "proyecto": "Máquina Virtual Funcional con Respaldo y Kit de Puesta a Punto",
        "semanas": [
            {
                "semana": 1,
                "titulo": "Instalación Limpia en 1 Clic (Ninite)",
                "componente": "Gestores de software desatendidos, verificación de fuentes oficiales y eliminación de adware/bloatware.",
                "metodologia": "Práctica en vivo usando Ninite para instalar suites completas en 1 clic sin instalar barras de búsqueda ni virus.",
                "habilidad": "Capacidad de dejar una computadora recién formateada 100% lista para trabajar en menos de 10 minutos.",
                "justificacion": "Ahorra incontables horas de configuración y evita la infección común por programas trampa descargados de internet."
            },
            {
                "semana": 2,
                "titulo": "Drivers Oficiales y Resolución de Conflictos",
                "componente": "Controladores de hardware (audio, video, Wi-Fi), Administrador de Dispositivos de Windows e IDs de hardware.",
                "metodologia": "Taller de simulación de falla: 'No tengo audio/Wi-Fi'. Diagnóstico y descarga guiada desde sitios web oficiales de fabricantes.",
                "habilidad": "Detectar qué driver falta y actualizarlo correctamente sin instalar programas basura que prometen actualizar drivers.",
                "justificacion": "Resuelve de forma autónoma el 70% de los problemas técnicos que sufren las computadoras domésticas."
            },
            {
                "semana": 3,
                "titulo": "El Patio de Juegos: Máquinas Virtuales (VirtualBox)",
                "componente": "Concepto de virtualización, hipervisores, aislamiento de memoria y disco virtual `.vdi`.",
                "metodologia": "Instalación asistida de VirtualBox y montaje de un sistema operativo ligero (Ubuntu Linux) dentro de Windows.",
                "habilidad": "Crear entornos de prueba aislados donde el alumno puede experimentar y probar sin arriesgar su computadora personal.",
                "justificacion": "Es la base de la nube moderna (Cloud Computing); todo servidor en la nube es una máquina virtual."
            },
            {
                "semana": 4,
                "titulo": "Proyecto Modular 3: Respaldo y Puntos de Restauración",
                "componente": "Copias de seguridad automáticas, puntos de restauración del sistema y regla de respaldo 3-2-1.",
                "metodologia": "Creación del primer punto de restauración del sistema y respaldo en la nube verificado durante la clase.",
                "habilidad": "Garantizar que ante cualquier virus o actualización fallida, la computadora vuelva a funcionar en 5 minutos.",
                "justificacion": "Tranquilidad total para las familias y cultura de prevención de pérdida de datos."
            }
        ]
    },
    {
        "id": "4-4",
        "mes": 4,
        "titulo": "Ofimática Colaborativa en la Nube (Google Workspace)",
        "tagline": "Documentación técnica, hojas de cálculo inteligentes y presentaciones ejecutivas",
        "icono": "file-spreadsheet",
        "color": "from-amber-500 to-orange-500",
        "tag": "Ofimática Cloud",
        "proyecto": "Suite de Proyecto: Documento Formal + Presupuesto Automatizado + Presentación",
        "semanas": [
            {
                "semana": 1,
                "titulo": "Google Docs Técnico y Colaborativo",
                "componente": "Estructura formal de documentos, estilos de párrafo (`H1`, `H2`), numeración automática, tablas estilizadas y exportación PDF.",
                "metodologia": "Edición síncrona en vivo: todos los estudiantes colaboran en un documento compartido aplicando estilos y notas al pie.",
                "habilidad": "Redactar informes limpios, profesionales y estructurados que cumplen con estándares editoriales formales.",
                "justificacion": "El formato de documentos es la carta de presentación de cualquier propuesta académica o laboral."
            },
            {
                "semana": 2,
                "titulo": "Google Sheets I: Fórmulas Esenciales",
                "componente": "Celdas, rangos, formato de moneda/porcentaje y fórmulas aritméticas (`SUMA`, `PROMEDIO`, `MAX`, `MIN`, `CONTAR`).",
                "metodologia": "Ejercicio práctico: 'Creando mi presupuesto mensual de estudiante'. Construcción paso a paso de la plantilla.",
                "habilidad": "Organizar números en tablas y hacer que la computadora calcule balances automáticamente sin margen de error.",
                "justificacion": "Educación financiera y dominio de la herramienta más utilizada en el mundo empresarial."
            },
            {
                "semana": 3,
                "titulo": "Google Sheets II: Alertas Visuales y Gráficos",
                "componente": "Formato condicional (cambio de color según reglas), gráficos de barras/pastel y lectura de tendencias.",
                "metodologia": "Creación de un tablero visual donde las celdas se iluminan en rojo si el presupuesto se supera y en verde si hay ahorro.",
                "habilidad": "Traducir datos fríos en gráficos visuales que cualquiera puede entender de un solo vistazo.",
                "justificacion": "Capacidad de análisis crítico y visualización de datos cuantitativos."
            },
            {
                "semana": 4,
                "titulo": "Proyecto Modular 4: Presentación Ejecutiva en Slides",
                "componente": "Diseño en Google Slides: jerarquía visual, regla 6x6 (poco texto), contraste cromático y transiciones elegantes.",
                "metodologia": "Pitch Deck de 3 minutos: cada alumno presenta su presupuesto y propuesta usando sus diapositivas.",
                "habilidad": "Comunicar ideas con síntesis y elegancia visual frente a una audiencia.",
                "justificacion": "Las habilidades blandas de presentación multiplican el valor de cualquier conocimiento técnico."
            }
        ]
    },
    {
        "id": "4-5",
        "mes": 5,
        "titulo": "Lógica Informática y Sesiones de VIBE CODING",
        "tagline": "Pensamiento computacional acelerado por Inteligencia Artificial",
        "icono": "sparkles",
        "color": "from-pink-500 to-rose-500",
        "tag": "Vibe Coding",
        "proyecto": "Mini-Juego de Trivia Interactiva en la Web Diseñado con Vibe Coding",
        "semanas": [
            {
                "semana": 1,
                "titulo": "Descomposición Lógica y Prompts de Código",
                "componente": "Algoritmos cotidianos, descomposición de problemas en pasos finitos e ingeniería de prompts para código.",
                "metodologia": "Taller 'Sé el Director': los alumnos describen un juego de dados en lenguaje natural para que una IA genere la estructura lógica.",
                "habilidad": "Aprender a pensar con claridad lógica y formular instrucciones precisas sin ambigüedades.",
                "justificacion": "En la era de la IA, saber qué pedir y cómo formularlo vale más que escribir sintaxis de memoria."
            },
            {
                "semana": 2,
                "titulo": "Vibe Coding en Vivo: Creación del Juego",
                "componente": "Sintaxis básica de JavaScript interpretada: variables (`let`, `const`), funciones y lógica condicional (`if / else`).",
                "metodologia": "Sesión de Vibe Coding en vivo: el profesor proyecta la herramienta de IA y los alumnos dictan las reglas del juego.",
                "habilidad": "Comprender la lógica de un programa observando cómo el código generado reacciona a los cambios en lenguaje natural.",
                "justificacion": "Permite aprender programación por inmersión y resultado visual, sin la frustración de errores tipográficos."
            },
            {
                "semana": 3,
                "titulo": "Personalización del 'Vibe' del Juego",
                "componente": "Modificación de variables, adición de vidas, puntaje acumulativo y efectos de sonido en la web.",
                "metodologia": "Taller de customización: cada alumno modifica el código base para darle su propia temática (anime, fútbol, ciencia, misterio).",
                "habilidad": "Modificar y leer código ajeno sin miedo, adaptándolo a nuevas necesidades de forma autónoma.",
                "justificacion": "El 80% del trabajo de un desarrollador profesional es leer y adaptar código existente."
            },
            {
                "semana": 4,
                "titulo": "Proyecto Modular 5: Lanzamiento de Trivia Web",
                "componente": "Integración de preguntas, lógica de puntuación y mensaje de victoria interactivo.",
                "metodologia": "Torneo en vivo en clase: los estudiantes comparten los enlaces de sus juegos y juegan entre sí.",
                "habilidad": "Crear una experiencia lúdica e interactiva completa que corre en el navegador web.",
                "justificacion": "Refuerza la autoconfianza del estudiante: '¡Yo creé un videojuego web en solo 1 mes!'."
            }
        ]
    },
    {
        "id": "4-6",
        "mes": 6,
        "titulo": "Maquetación Web con VIBE CODING (v0 / Bolt.new)",
        "tagline": "De una idea en texto a una interfaz web profesional en segundos",
        "icono": "layout",
        "color": "from-violet-500 to-indigo-500",
        "tag": "Vibe Web",
        "proyecto": "Landing Page de Presentación Personal o Producto 100% Responsiva",
        "semanas": [
            {
                "semana": 1,
                "titulo": "El Nuevo Paradigma del Diseño Web",
                "componente": "Herramientas de Vibe Coding generativo (v0.dev / Bolt.new), conceptos de UI/UX modernos y estructura HTML5.",
                "metodologia": "Demostración de impacto: generar una página web moderna completa a partir de un solo párrafo descriptivo.",
                "habilidad": "Traducir una visión creativa o comercial en un prototipo web visualmente impecable en segundos.",
                "justificacion": "Multiplica por 10x la velocidad de diseño de cualquier emprendimiento o tarea escolar."
            },
            {
                "semana": 2,
                "titulo": "Dirección de Diseño en Lenguaje Natural",
                "componente": "Estilos con CSS moderno, tipografía, paletas de color con degradados, espaciados y componentes reutilizables.",
                "metodologia": "Práctica guiada: promptear mejoras estéticas ('Cambia a modo oscuro con toques neón y botones con efecto cristal').",
                "habilidad": "Desarrollar criterio estético y saber dirigir a herramientas de IA para refinar interfaces visuales.",
                "justificacion": "En el mercado actual, la dirección artística y la experiencia de usuario (UX) son altamente valoradas."
            },
            {
                "semana": 3,
                "titulo": "Ajustes Manuales de HTML y CSS en VS Code",
                "componente": "Descarga de código generado, apertura en VS Code y edición directa de textos, enlaces e imágenes.",
                "metodologia": "Paso a paso en VS Code: los alumnos editan el código para reemplazar imágenes genéricas por sus propias fotos.",
                "habilidad": "Perder el miedo a abrir archivos de código fuente y saber modificar partes específicas con precisión quirúrgica.",
                "justificacion": "Combina lo mejor de dos mundos: velocidad de la IA con el control manual del desarrollador."
            },
            {
                "semana": 4,
                "titulo": "Proyecto Modular 6: Landing Page Responsiva",
                "componente": "Diseño adaptable a dispositivos móviles (Responsive Web Design) y pruebas de visualización.",
                "metodologia": "Inspección móvil con las herramientas de desarrollador de Google Chrome (`F12`) para probar en formato celular.",
                "habilidad": "Verificar que una página web se lea y use cómodamente tanto en computadoras como en teléfonos inteligentes.",
                "justificacion": "Más del 70% del tráfico web proviene de celulares; un sitio web que no es móvil no sirve en el mundo real."
            }
        ]
    },
    {
        "id": "4-7",
        "mes": 7,
        "titulo": "Interactividad Web y Efectos Visuales Dinámicos",
        "tagline": "Botones que reaccionan, animaciones y formularios interactivos",
        "icono": "wand-2",
        "color": "from-fuchsia-500 to-pink-500",
        "tag": "Interactividad",
        "proyecto": "Herramienta Web Interactiva con Efectos Visuales y Modo Oscuro",
        "semanas": [
            {
                "semana": 1,
                "titulo": "Conectando Clics y Efectos Especiales",
                "componente": "El DOM (Document Object Model): eventos de clic, cambio de clases CSS y librerías de efectos (confetti, partículas).",
                "metodologia": "Vibe coding en clase: pedir a la IA que inyecte un efecto de confeti y aplausos cuando el usuario presione un botón.",
                "habilidad": "Crear microinteracciones web atractivas que generan satisfacción en el usuario.",
                "justificacion": "Las microinteracciones diferencian a una web amateur de una aplicación web profesional de calidad."
            },
            {
                "semana": 2,
                "titulo": "El Botón de Modo Oscuro / Modo Claro",
                "componente": "Variables de color CSS, almacenamiento de preferencias en `localStorage` del navegador.",
                "metodologia": "Implementación guiada: construir un interruptor de tema visual que recuerda la preferencia del usuario.",
                "habilidad": "Programar preferencias de usuario persistentes en el navegador web.",
                "justificacion": "Es una función obligatoria en todo sitio web moderno que cuida la salud visual de los usuarios."
            },
            {
                "semana": 3,
                "titulo": "Formularios Dinámicos y Calculadoras Web",
                "componente": "Captura de datos de campos de texto (`input`), validación en tiempo real y cálculo instantáneo.",
                "metodologia": "Construcción de una 'Calculadora de Presupuesto para Viajes' que suma gastos y muestra alertas según el monto.",
                "habilidad": "Crear herramientas web útiles que resuelven cálculos automáticos para los usuarios.",
                "justificacion": "Base para crear cotizadores web, calculadoras de préstamos y formularios de contacto interactivos."
            },
            {
                "semana": 4,
                "titulo": "Proyecto Modular 7: Mini-App Web Interactiva",
                "componente": "Integración de componentes interactivos, validaciones y diseño visual unificado.",
                "metodologia": "Publicación del avance en GitHub y demostración en vivo de la interactividad entre compañeros.",
                "habilidad": "Entregar una aplicación web funcional con retroalimentación visual inmediata.",
                "justificacion": "Demuestra la evolución de una web estática a una aplicación web interactiva real."
            }
        ]
    },
    {
        "id": "4-8",
        "mes": 8,
        "titulo": "Creación de Escenas 3D en la Web con PlayCanvas",
        "tagline": "Entornos tridimensionales, luces y modelos navegables en el navegador",
        "icono": "box",
        "color": "from-cyan-500 to-blue-600",
        "tag": "PlayCanvas 3D",
        "proyecto": "Showroom Virtual 3D Estético y Navegable en Tiempo Real",
        "semanas": [
            {
                "semana": 1,
                "titulo": "Bienvenido al Espacio 3D en la Nube",
                "componente": "Motor WebGL PlayCanvas: coordenadas espaciales (X, Y, Z), viewport 3D, rotación y escala de entidades.",
                "metodologia": "Recorrido guiado en la plataforma en la nube: los alumnos crean su cuenta gratuita y navegan por el editor 3D con el mouse.",
                "habilidad": "Moverse, transformar objetos y orientarse espacialmente en entornos tridimensionales digitales.",
                "justificacion": "Abre las puertas al metaverso, videojuegos web, arquitectura virtual y diseño industrial."
            },
            {
                "semana": 2,
                "titulo": "Importación de Modelos 3D de Alta Calidad",
                "componente": "Formatos 3D estándar (`.glb`, `.gltf`), optimización de polígonos y uso de bancos gratuitos como Sketchfab.",
                "metodologia": "Taller de curaduría 3D: cada estudiante descarga un modelo libre (vehículo, personaje o edificio) y lo importa en su escena.",
                "habilidad": "Importar y escalar assets 3D profesionales sin ralentizar el navegador web.",
                "justificacion": "Aprender a reutilizar recursos globales existentes en lugar de modelar todo desde cero."
            },
            {
                "semana": 3,
                "titulo": "Iluminación Cinematográfica y Materiales",
                "componente": "Luces direccionales, puntuales y de foco, sombras dinámicas, materiales PBR (metálico, rugosidad, emisión de luz).",
                "metodologia": "Práctica de estética visual: transformar una escena plana en un showroom nocturno con luces de neón y reflejos.",
                "habilidad": "Composición visual y manejo de la luz para generar impacto emocional y realismo en 3D.",
                "justificacion": "El renderizado visual de calidad es indispensable en la industria automotriz, inmobiliaria y publicitaria."
            },
            {
                "semana": 4,
                "titulo": "Proyecto Modular 8: Mi Showroom 3D",
                "componente": "Ajuste de cámaras, ángulo de visión (FOV), entorno de cielo (Skybox) y optimización de carga.",
                "metodologia": "Paseo virtual en vivo: cada estudiante comparte el enlace de su showroom 3D y los demás pueden explorarlo.",
                "habilidad": "Publicar un escenario tridimensional fluido y accesible desde cualquier navegador sin instalar nada.",
                "justificacion": "Crea una pieza de portafolio visualmente impactante que asombra a evaluadores y clientes."
            }
        ]
    },
    {
        "id": "4-9",
        "mes": 9,
        "titulo": "VIBE CODING 3D y Lanzamiento Web en Vivo (Vercel)",
        "tagline": "Interactividad 3D con IA, integración web completa y publicación mundial",
        "icono": "rocket",
        "color": "from-emerald-500 to-cyan-600",
        "tag": "Lanzamiento 3D",
        "proyecto": "Sitio Web Interactivo con Escena 3D Publicado en Vercel con Dominio Propio",
        "semanas": [
            {
                "semana": 1,
                "titulo": "Vibe Coding de Comportamientos 3D",
                "componente": "Scripts sencillos en JavaScript para PlayCanvas generados con IA: rotación continua, respuesta al mouse y cambios de color.",
                "metodologia": "Vibe coding asistido: 'Crea un script para que cuando el cursor toque el carro, gire y prendan los faros'.",
                "habilidad": "Programar interactividad en 3D describiendo el comportamiento deseado en lenguaje natural.",
                "justificacion": "Elimina la barrera matemática de las matrices de rotación 3D y permite centrarse en la experiencia de usuario."
            },
            {
                "semana": 2,
                "titulo": "Incrustando el Mundo 3D en la Página Web",
                "componente": "Integración web vía `iframe` y WebGL embebido dentro de la landing page creada en el Módulo 6.",
                "metodologia": "Montaje de página híbrida: la mitad de la pantalla tiene texto y botones de compra, y la otra mitad el producto 3D rotatorio.",
                "habilidad": "Unificar diseño web 2D con interactividad 3D en una sola experiencia fluida.",
                "justificacion": "Es exactamente la forma en que marcas como Apple, Tesla o Nike presentan sus productos en sus páginas oficiales."
            },
            {
                "semana": 3,
                "titulo": "Despliegue en la Nube con 1 Clic (Vercel)",
                "componente": "Plataforma de hosting moderna Vercel, vinculación con GitHub, certificado SSL automático y URL pública `.vercel.app`.",
                "metodologia": "Lanzamiento en vivo en 3 clics: conectar repositorio y obtener el enlace oficial accesible desde cualquier celular.",
                "habilidad": "Poner en producción un proyecto tecnológico en la infraestructura cloud más moderna del planeta.",
                "justificacion": "Cierra el ciclo completo de la ingeniería: concebir → diseñar → construir → publicar en internet."
            },
            {
                "semana": 4,
                "titulo": "Proyecto Final de 4to Grado: Demo Day 3D",
                "componente": "Presentación formal del proyecto, control de calidad final y documentación completa en el portafolio.",
                "metodologia": "Sesión de clausura con padres de familia o invitados: los estudiantes exponen sus webs 3D en vivo.",
                "habilidad": "Defensa pública de un proyecto tecnológico y satisfacción del logro anual cumplido sin estrés de exámenes.",
                "justificacion": "Culminación exitosa de 4to grado con un activo digital de alto valor para su futuro."
            }
        ]
    }
]

modules_5to = [
    {
        "id": "5-1",
        "mes": 1,
        "titulo": "Soporte Técnico Inteligente & Diagnóstico Express: Doctor PC",
        "tagline": "El rayo X visual de tu máquina, modo turbo para acelerar la PC y telepatía de soporte",
        "icono": "stethoscope",
        "color": "from-blue-600 to-indigo-600",
        "tag": "Soporte Gamer & Doctor PC",
        "proyecto": "El Botiquín Digital del Hogar: Guía Visual de Primeros Auxilios Técnicos",
        "semanas": [
            {
                "semana": 1,
                "titulo": "Doctor PC: El Rayo X de tu Computadora (Salud y Temperaturas)",
                "componente": "Diagnóstico visual con herramientas portables (CrystalDiskInfo y HWMonitor), salud del disco duro (SMART) y barras de vida del procesador.",
                "metodologia": "Misión de Chequeo Médico: cada alumno audita su propia computadora en 10 minutos con una app portable de 1 clic, midiendo 'temperatura cardíaca' y 'puntos de vida' de sus discos.",
                "habilidad": "Detectar en 60 segundos si un equipo sufre de calentamiento excesivo o riesgo inminente de perder información familiar sin desarmar piezas.",
                "justificacion": "Cero teoría aburrida; el chequeo visual en su propia máquina genera satisfacción inmediata, desmitifica el hardware y previene pérdidas costosas."
            },
            {
                "semana": 2,
                "titulo": "El Modo Turbo: ¡Acelera tu Computadora como un F1 en 15 Minutos!",
                "componente": "Administrador de tareas visual, aplicaciones vampiro de inicio, servicios en segundo plano y limpieza segura de caché y temporales.",
                "metodologia": "El Gran Reto del Cronómetro: miden con reloj en mano el tiempo de encendido antes y después de aplicar 3 trucos del 'Modo Turbo', celebrando en vivo los segundos ganados.",
                "habilidad": "Acelerar notablemente el rendimiento de cualquier computadora con Windows sin formatear, sin programas dudosos y sin gastar dinero.",
                "justificacion": "Sensación de victoria rápida (quick win): el alumno experimenta una mejora real y palpable en su herramienta diaria de estudio y juegos."
            },
            {
                "semana": 3,
                "titulo": "Misión Rescate Remoto: Telepatía Digital con AnyDesk / RustDesk",
                "componente": "Protocolos de soporte remoto seguro, códigos temporales de sesión, control compartido de mouse/pantalla y privacidad de datos.",
                "metodologia": "Simulacro de Rescate en Parejas: un alumno simula un problema gracioso en su pantalla y su compañero se conecta a distancia con código temporal para solucionarlo en vivo.",
                "habilidad": "Prestar asistencia técnica remota a distancia de forma profesional, ética y segura desde su propia casa.",
                "justificacion": "La dinámica cooperativa fomenta la camaradería, elimina el miedo a intervenir equipos y enseña una de las habilidades freelance más demandadas."
            },
            {
                "semana": 4,
                "titulo": "Proyecto Modular 1: Botiquín Digital del Hogar",
                "componente": "Sistematización visual de fallas comunes y diagramas interactivos de solución ('Sin internet', 'Pantalla congelada', 'Audio mudo').",
                "metodologia": "Elaboración de la Guía Geek de Supervivencia: usan plantillas en Canva o Docs para crear una infografía coleccionable tipo árbol de decisiones de videojuego.",
                "habilidad": "Traducir problemas técnicos complejos en pasos sencillos e intuitivos para que cualquier miembro de la familia pueda resolver emergencias.",
                "justificacion": "Valida al estudiante ante su familia como el referente tecnológico del hogar, fortaleciendo su autoestima y compromiso con el curso."
            }
        ]
    },
    {
        "id": "5-2",
        "mes": 2,
        "titulo": "Redes Prácticas, Trucos de Conectividad y Consumo de APIs Pop",
        "tagline": "Hacks legales de Wi-Fi, DNS gamer y conexión mágica a datos en vivo con IA",
        "icono": "wifi",
        "color": "from-teal-600 to-emerald-600",
        "tag": "Redes & APIs Pop",
        "proyecto": "Mi Tablero Widget Pop: Datos en Vivo Publicados en Internet",
        "semanas": [
            {
                "semana": 1,
                "titulo": "Cazadores de Señal: Optimización de Wi-Fi, Ping Bajo y DNS Gamer",
                "componente": "Frecuencias 2.4 GHz vs 5 GHz, canales de red, latencia (ping) y servidores DNS ultrarrápidos (Cloudflare 1.1.1.1 / Google 8.8.8.8).",
                "metodologia": "Misión 'Radar de Cobertura': usan una app visual en el celular/PC para encontrar la zona dorada de Wi-Fi en casa, configuran el DNS gamer y ven bajar su ping en vivo.",
                "habilidad": "Configurar y optimizar la conexión a internet doméstica para que no se caiga ni tenga lag durante clases virtuales o partidas online.",
                "justificacion": "Resuelve directamente la principal frustración del estudiante virtual (conexión lenta) con soluciones prácticas y medibles de aplicación inmediata."
            },
            {
                "semana": 2,
                "titulo": "La Máquina Expendedora de Datos: Explorando APIs Pop",
                "componente": "Concepto visual de APIs, formato de datos JSON, peticiones HTTP GET y comunicación entre aplicaciones de internet.",
                "metodologia": "El Safari de APIs: exploran APIs públicas divertidas desde el navegador (PokeAPI, chistes, memes, clima) y al cambiar parámetros en la URL ven cambiar los datos en tiempo real.",
                "habilidad": "Comprender de manera intuitiva cómo viajan y se comparten los datos entre servidores mundiales sin memorizar teoría abstracta.",
                "justificacion": "Aprender jugando con datos que les apasionan (Pokémon, memes) hace que un concepto complejo de ingeniería web se sienta como un juego."
            },
            {
                "semana": 3,
                "titulo": "Vibe Coding con Datos Vivos: Invocando la Magia de APIs con IA",
                "componente": "Integración de llamadas a APIs (`fetch`) con herramientas de Vibe Coding (v0.dev / Bolt.new) para generar interfaces dinámicas.",
                "metodologia": "Taller de Invocación Web: piden a la IA en lenguaje natural una tarjeta interactiva que muestre un Pokémon aleatorio, meme o clima al presionar un botón brillante.",
                "habilidad": "Conectar interfaces web interactivas con fuentes de datos externas en tiempo real con ayuda de inteligencia artificial.",
                "justificacion": "Cero fricción de sintaxis en JavaScript; la IA genera la estructura y el estudiante vive la emoción de ver su aplicación cobrando vida en minutos."
            },
            {
                "semana": 4,
                "titulo": "Proyecto Modular 2: Mi Tablero Widget Pop en Internet",
                "componente": "Maquetación final del widget temático, despliegue gratuito con 1 clic (Vercel / Netlify) y generación de código QR.",
                "metodologia": "Lanzamiento y Test Móvil: publican su widget dinámico en la nube, generan su QR y lo abren en su propio teléfono celular para compartirlo con el grupo.",
                "habilidad": "Desplegar un producto web dinámico en internet accesible desde cualquier smartphone del mundo.",
                "justificacion": "Ver su creación viva funcionando en su propio celular en el mes 2 genera una inyección monumental de motivación y orgullo para el resto del año."
            }
        ]
    },
    {
        "id": "5-3",
        "mes": 3,
        "titulo": "Ofimática Avanzada, Dashboards y Datos (TIC)",
        "tagline": "Fórmulas inteligentes, tablas dinámicas y captura automática de clientes",
        "icono": "bar-chart-3",
        "color": "from-amber-600 to-yellow-500",
        "tag": "Ofimática Pro",
        "proyecto": "Dashboard Financiero y Operativo Automatizado con Google Sheets y Forms",
        "semanas": [
            {
                "semana": 1,
                "titulo": "Fórmulas con Superpoderes en Sheets",
                "componente": "Búsqueda y cruce de datos (`BUSCARV / XLOOKUP`), condicionales compuestas (`SI`, `SI.CONJUNTO`, `CONTAR.SI`).",
                "metodologia": "Caso de negocio real: vincular una lista de clientes con una lista de precios para calcular totales automáticamente.",
                "habilidad": "Cruzar tablas complejas de información en segundos sin buscar datos a mano uno por uno.",
                "justificacion": "Es la habilidad número 1 exigida en puestos de administración, ventas y finanzas a nivel global."
            },
            {
                "semana": 2,
                "titulo": "Tablas Dinámicas y Limpieza de Datos",
                "componente": "Agrupación automática de datos, eliminación de duplicados, filtros avanzados y resumen por categorías.",
                "metodologia": "Taller con base de datos masiva (500 filas de prueba): generar un reporte de ventas en 3 clics usando tablas dinámicas.",
                "habilidad": "Sintetizar grandes volúmenes de datos desordenados en informes claros para la toma de decisiones.",
                "justificacion": "Ahorra jornadas completas de trabajo manual en cualquier empresa o proyecto personal."
            },
            {
                "semana": 3,
                "titulo": "Captura Automática con Google Forms",
                "componente": "Vinculación bidireccional entre Google Forms y Google Sheets para entrada de datos sin intervención manual.",
                "metodologia": "Creación de un formulario de cotización o pedidos que alimenta automáticamente una hoja de cálculo con gráficos en vivo.",
                "habilidad": "Automatizar la recolección de información de clientes o usuarios directamente a una base de datos.",
                "justificacion": "Base para cualquier sistema de registro, encuestas o pedidos de microempresas."
            },
            {
                "semana": 4,
                "titulo": "Proyecto Modular 3: Dashboard de Negocio",
                "componente": "Construcción de un panel de control con indicadores clave (KPIs), gráficos de velocímetro y alertas de meta.",
                "metodologia": "Presentación ejecutiva: cada estudiante demuestra cómo su dashboard se actualiza solo al enviar un nuevo formulario.",
                "habilidad": "Presentar datos con impacto visual ejecutivo listo para mostrar a socios o directores.",
                "justificacion": "Dota al estudiante de herramientas de gestión empresarial aplicadas."
            }
        ]
    },
    {
        "id": "5-4",
        "mes": 4,
        "titulo": "Creación Multimedia para Productos Digitales",
        "tagline": "Grabación profesional, edición ágil y storytelling para vender tecnología",
        "icono": "video",
        "color": "from-rose-600 to-pink-600",
        "tag": "Multimedia & Pitch",
        "proyecto": "Video Demo Profesional ('Product Pitch') de 60 Segundos con CapCut y OBS",
        "semanas": [
            {
                "semana": 1,
                "titulo": "El Guion de Producto en 3 Pasos",
                "componente": "Estructura de narrativa de ventas tecnológicas: Problema que resuelve → Cómo funciona la solución → Llamado a la acción (CTA).",
                "metodologia": "Taller de redacción rápida: cada estudiante escribe el guion de su producto digital ficticio o real en 15 minutos.",
                "habilidad": "Sintetizar en menos de 100 palabras por qué un producto tecnológico vale la pena y resuelve una necesidad.",
                "justificacion": "Los mejores productos fracasan si nadie entiende para qué sirven; el storytelling técnico es indispensable."
            },
            {
                "semana": 2,
                "titulo": "Grabación Limpia de Pantalla con OBS Studio",
                "componente": "Configuración de OBS Studio: fuentes de captura de ventana, filtros de micrófono para quitar ruido y resolución 1080p.",
                "metodologia": "Grabación en vivo: capturar un recorrido fluido por la pantalla sin que el ventilador de la PC ensucie el audio.",
                "habilidad": "Grabar tutoriales y demostraciones de software con calidad de estudio profesional sin pagar licencias.",
                "justificacion": "Habilidad esencial para crear cursos, presentaciones de software y contenido para redes sociales."
            },
            {
                "semana": 3,
                "titulo": "Edición Ágil y Subtítulos con CapCut",
                "componente": "Cortes dinámicos (Jump Cuts), subtítulos automáticos sincronizados, zooms a botones clave y música sin copyright.",
                "metodologia": "Taller de edición acelerada: convertir una grabación de pantalla cruda en un video publicitario de alto ritmo.",
                "habilidad": "Editar videos con ritmo moderno que retienen la atención en TikTok, YouTube Shorts o páginas de venta.",
                "justificacion": "El formato de video corto vertical y horizontal es el canal principal de marketing digital del mundo."
            },
            {
                "semana": 4,
                "titulo": "Proyecto Modular 4: Lanzamiento del Video Pitch",
                "componente": "Exportación optimizada para web (`.mp4` liviano) y derechos de autor bajo licencias Creative Commons.",
                "metodologia": "Festival de Pitch en vivo: proyección de los videos de 60 segundos de cada estudiante y retroalimentación positiva.",
                "habilidad": "Producir una pieza audiovisual de marketing completa que vende una solución tecnológica.",
                "justificacion": "Será el video principal de venta de su proyecto final de graduación."
            }
        ]
    },
    {
        "id": "5-5",
        "mes": 5,
        "titulo": "Base de Datos Visual en la Nube con Google Firebase",
        "tagline": "Almacenamiento en tiempo real, usuarios con Google Login y cero servidores difíciles",
        "icono": "database",
        "color": "from-amber-500 to-red-500",
        "tag": "Google Firebase",
        "proyecto": "Sistema de Usuarios con Google Login y Base de Datos Firestore en Vivo",
        "semanas": [
            {
                "semana": 1,
                "titulo": "Bienvenido a Google Firebase",
                "componente": "Concepto de Backend-as-a-Service (BaaS), consola visual de Firebase y configuración de proyecto gratuito.",
                "metodologia": "Creación paso a paso de su cuenta y proyecto en Firebase Console en 10 minutos desde el navegador.",
                "habilidad": "Aprender a usar la infraestructura en la nube de Google sin tener que pagar ni mantener servidores físicos.",
                "justificacion": "Firebase es utilizado por miles de startups y empresas como Duolingo, The New York Times y Gameloft."
            },
            {
                "semana": 2,
                "titulo": "Base de Datos en Tiempo Real: Cloud Firestore",
                "componente": "Colecciones, documentos y campos en Firestore (estructura visual tipo JSON no-SQL).",
                "metodologia": "Práctica visual: crear manualmente una colección de 'Productos' o 'Mensajes' desde la consola web con clics.",
                "habilidad": "Estructurar información en una base de datos moderna y flexible sin escribir código SQL engorroso.",
                "justificacion": "Las bases de datos documentales en tiempo real son el estándar para aplicaciones web y móviles actuales."
            },
            {
                "semana": 3,
                "titulo": "Google Login con 1 Clic (Firebase Auth)",
                "componente": "Autenticación segura de usuarios, proveedores OAuth (Google Sign-In) y gestión de sesiones activas.",
                "metodologia": "Vibe coding en vivo: conectar el botón 'Iniciar sesión con Google' a una página web usando la librería oficial de Firebase.",
                "habilidad": "Permitir que cualquier usuario inicie sesión de forma segura y profesional en su página con su cuenta de Google.",
                "justificacion": "Los usuarios odian crear contraseñas nuevas; el inicio de sesión social multiplica el registro de clientes."
            },
            {
                "semana": 4,
                "titulo": "Proyecto Modular 5: Portal con Acceso Seguro",
                "componente": "Rutas protegidas: mostrar el contenido y nombre del usuario solo si ha iniciado sesión con su cuenta.",
                "metodologia": "Cada alumno prueba el login de su compañero en vivo para confirmar que el registro queda guardado en Firebase.",
                "habilidad": "Crear un portal con área privada y personalizada para cada usuario registrado.",
                "justificacion": "Es la base fundamental de cualquier aplicación SaaS (Software as a Service) comercial."
            }
        ]
    },
    {
        "id": "5-6",
        "mes": 6,
        "titulo": "VIBE CODING Full-Stack con Firebase",
        "tagline": "Prototipado a la velocidad del pensamiento con persistencia de datos en vivo",
        "icono": "layers",
        "color": "from-purple-600 to-indigo-600",
        "tag": "Vibe Full-Stack",
        "proyecto": "Muro Colaborativo o Catálogo Interactivo en Tiempo Real con Firebase",
        "semanas": [
            {
                "semana": 1,
                "titulo": "Vibe Coding de la Interfaz Web",
                "componente": "Generación de interfaces full-stack con herramientas de Vibe Coding (v0 / Bolt.new) describiendo el flujo de usuario.",
                "metodologia": "Prompting en vivo: 'Crea un muro minimalista con modo oscuro donde la gente pueda publicar una foto, título y precio'.",
                "habilidad": "Diseñar la interfaz de una aplicación completa guiando a la IA con criterios de usabilidad claros.",
                "justificacion": "Ahorra semanas de maquetación manual para enfocarse en la experiencia del usuario y la lógica de negocio."
            },
            {
                "semana": 2,
                "titulo": "Guardando Datos en Firestore con IA",
                "componente": "Llamada a la función `addDoc()` de Firestore para insertar nuevos registros desde el formulario web.",
                "metodologia": "Sesión de Vibe Coding: pedirle a la IA el script exacto de conexión para guardar lo que el usuario escribe en la web.",
                "habilidad": "Conectar interfaces generadas por IA con bases de datos en la nube sin complicaciones.",
                "justificacion": "Une la capa visual con la capa de datos en minutos, la esencia del desarrollo Full-Stack moderno."
            },
            {
                "semana": 3,
                "titulo": "Carga de Imágenes con Firebase Storage",
                "componente": "Almacenamiento de archivos binarios en la nube (imágenes, fotos de productos) y obtención de URL pública segura.",
                "metodologia": "Incrustar un botón de subida de fotos que permite al usuario elegir una imagen desde su teléfono o PC.",
                "habilidad": "Manejar archivos multimedia de usuarios en la nube de forma segura y optimizada.",
                "justificacion": "Imprescindible para marketplaces, redes sociales o sistemas de catálogos comerciales."
            },
            {
                "semana": 4,
                "titulo": "Proyecto Modular 6: App en Tiempo Real",
                "componente": "Lectura en tiempo real con `onSnapshot()` de Firestore: si un usuario publica algo, le aparece a todos al instante.",
                "metodologia": "Prueba en vivo en clase: todos los estudiantes abren la app de un compañero y publican notas en tiempo real simultáneamente.",
                "habilidad": "Crear experiencias colaborativas sincrónicas en tiempo real en la web.",
                "justificacion": "La magia de las aplicaciones modernas (como WhatsApp o Trello) radica en la reactividad en tiempo real."
            }
        ]
    },
    {
        "id": "5-7",
        "mes": 7,
        "titulo": "VIBE CODING con Inteligencia Artificial Integrada",
        "tagline": "Conexión a modelos de lenguaje (LLMs) y asistentes temáticos en la web",
        "icono": "bot",
        "color": "from-cyan-600 to-blue-600",
        "tag": "Vibe AI",
        "proyecto": "Asistente Web Inteligente Temático Impulsado por IA",
        "semanas": [
            {
                "semana": 1,
                "titulo": "Dándole un Cerebro a Nuestras Aplicaciones",
                "componente": "Concepto de APIs de IA generativa (Gemini / OpenAI), tokens, parámetros de temperatura y seguridad de API Keys.",
                "metodologia": "Demostración de conexión: enviar un mensaje de texto por código y recibir la respuesta inteligente de la IA en la consola.",
                "habilidad": "Aprender a invocar modelos de Inteligencia Artificial de vanguardia dentro de cualquier proyecto web.",
                "justificacion": "Las empresas ya no buscan aplicaciones estáticas; buscan software inteligente que procesa lenguaje natural."
            },
            {
                "semana": 2,
                "titulo": "Vibe Coding de una Interfaz de Chat Inteligente",
                "componente": "Diseño de ventana de chat flotante, burbujas de conversación tipo WhatsApp y estado de carga mientras la IA piensa.",
                "metodologia": "Vibe coding guiado: pedirle a la IA que genere un widget de chat estético en la esquina inferior con animación suave.",
                "habilidad": "Construir experiencias conversacionales atractivas que guían al usuario en su navegación web.",
                "justificacion": "El chat conversacional es la interfaz del futuro para el comercio electrónico y la atención al cliente."
            },
            {
                "semana": 3,
                "titulo": "Personalidad y Reglas del Sistema (System Prompts)",
                "componente": "Ingeniería de Prompts a nivel de sistema: definir el rol, tono, restricciones y conocimientos específicos de la IA.",
                "metodologia": "Taller de roles: cada alumno crea un asistente con un rol único (ej. 'Experto en nutrición de mascotas' o 'Asesor de ventas de tenis').",
                "habilidad": "Controlar el comportamiento de una IA para que responda solo sobre un tema específico sin alucinar.",
                "justificacion": "Habilidad altamente cotizada para implementar chatbots corporativos especializados."
            },
            {
                "semana": 4,
                "titulo": "Proyecto Modular 7: Asistente Temático en Vivo",
                "componente": "Integración del asistente temático dentro de la aplicación web y pruebas de respuesta con usuarios reales.",
                "metodologia": "Ronda de preguntas entre alumnos para poner a prueba los límites y la precisión de sus asistentes temáticos.",
                "habilidad": "Desplegar una herramienta impulsada por IA que ofrece valor y resuelve dudas reales a los visitantes.",
                "justificacion": "Transforma al estudiante de simple consumidor de ChatGPT a creador de soluciones de IA."
            }
        ]
    },
    {
        "id": "5-8",
        "mes": 8,
        "titulo": "VIBE CODING de Agentes Autónomos y Automatizaciones",
        "tagline": "Inteligencias que no solo hablan, sino que ejecutan tareas y guardan datos",
        "icono": "cpu",
        "color": "from-emerald-600 to-teal-600",
        "tag": "Agentes IA",
        "proyecto": "Agente de Atención y Gestión Automatizada Conectado a Firebase",
        "semanas": [
            {
                "semana": 1,
                "titulo": "¿Qué es un Agente de IA y cómo actúa?",
                "componente": "Diferencia entre chatbots pasivos y Agentes Autónomos: ciclo de Percepción → Decisión → Ejecución de Acción.",
                "metodologia": "Explicación visual con diagramas animados: cómo un agente recibe un mensaje de un cliente y decide qué acción tomar.",
                "habilidad": "Entender la arquitectura del software autónomo que está revolucionando la automatización empresarial.",
                "justificacion": "Los agentes autónomos representan el salto evolutivo más importante en el desarrollo de software en 2026."
            },
            {
                "semana": 2,
                "titulo": "Vibe Coding del Agente Conectado a Datos",
                "componente": "Conexión lógica entre el prompt del asistente y la base de datos de Firebase: consultar disponibilidad o precios.",
                "metodologia": "Vibe coding en vivo: instruir al agente: 'Si el usuario pregunta por el precio de X producto, búscalo en Firestore y responde amablemente'.",
                "habilidad": "Hacer que una inteligencia artificial consulte datos reales y actualizados de una empresa para responder a clientes.",
                "justificacion": "Soluciona el problema de las alucinaciones de la IA y permite brindar soporte comercial 24/7 sin humanos."
            },
            {
                "semana": 3,
                "titulo": "Automatizaciones Rápidas y Alertas",
                "componente": "Envío automático de confirmaciones por correo electrónico o notificaciones cuando un cliente realiza una solicitud.",
                "metodologia": "Conexión de eventos en la nube: cuando el usuario presiona 'Confirmar pedido', se dispara una alerta automática.",
                "habilidad": "Diseñar flujos de trabajo automatizados que ahorran horas de gestión manual a cualquier negocio.",
                "justificacion": "La automatización de procesos digitales es una de las habilidades mejor pagadas en el mercado laboral."
            },
            {
                "semana": 4,
                "titulo": "Proyecto Modular 8: Agente de Negocios en Vivo",
                "componente": "Integración del agente completo atendiendo pedidos o consultas simuladas en la web.",
                "metodologia": "Prueba de estrés en vivo: los compañeros simulan ser clientes difíciles y el agente gestiona las respuestas de forma autónoma.",
                "habilidad": "Validar y afinar un sistema automatizado para garantizar una atención al cliente impecable.",
                "justificacion": "Demuestra capacidad de ingeniería aplicada a problemas comerciales del mundo real."
            }
        ]
    },
    {
        "id": "5-9",
        "mes": 9,
        "titulo": "Seminario Final: Vibe Coding de un Producto Listo para Vender",
        "tagline": "Monetización, pasarelas de pago, lanzamiento comercial y graduación",
        "icono": "award",
        "color": "from-amber-500 to-emerald-500",
        "tag": "Graduación & Ventas",
        "proyecto": "Lanzamiento Comercial de un Micro-SaaS o Herramienta Web con Pasarela de Pago",
        "semanas": [
            {
                "semana": 1,
                "titulo": "Empaquetando una Solución para Vender",
                "componente": "Modelos de negocio digitales: Micro-SaaS, herramientas de pago único, plantillas premium y servicios por suscripción.",
                "metodologia": "Taller de definición de oferta: cada estudiante empaqueta su solución técnica con un precio y propuesta de valor clara.",
                "habilidad": "Pensar como emprendedor digital: transformar código y diseño en un producto comercialmente viable.",
                "justificacion": "Cierra la brecha entre saber programar y saber generar ingresos con la tecnología."
            },
            {
                "semana": 2,
                "titulo": "Integrando Pasarelas de Pago con 1 Clic",
                "componente": "Configuración de pasarelas de cobro globales: botones de pago de Gumroad, Lemon Squeezy o PayPal en la web.",
                "metodologia": "Conexión de botón de compra: insertar el checkout seguro en la página para que cualquier persona en el mundo pueda pagar con tarjeta.",
                "habilidad": "Habilitar transacciones financieras seguras en internet sin lidiar con trámites bancarios complejos.",
                "justificacion": "Permite al estudiante monetizar sus habilidades inmediatamente desde cualquier país."
            },
            {
                "semana": 3,
                "titulo": "Hosting en Producción y Auditoría Final",
                "componente": "Despliegue definitivo con Firebase Hosting o Vercel, auditoría de seguridad y pruebas de compra en modo prueba (sandbox).",
                "metodologia": "Checklist de calidad: verificar que los enlaces, la base de datos, el agente de IA y el botón de pago funcionen al 100%.",
                "habilidad": "Auditar y garantizar la calidad técnica de un producto digital antes de abrirlo al público.",
                "justificacion": "Estándar de calidad profesional que distingue a un graduado competente."
            },
            {
                "semana": 4,
                "titulo": "Proyecto de Grado / Seminario Final: Demo Day Comercial",
                "componente": "Defensa del Seminario: exposición de la propuesta de valor, funcionamiento técnico, base de datos y pasarela de pago activa.",
                "metodologia": "Presentación formal ante jurado, padres de familia y directores: cada alumno presenta su producto en vivo y abre ventas.",
                "habilidad": "Graduarse no con un trabajo monográfico en papel, sino con un negocio digital operativo en internet.",
                "justificacion": "El mejor hito de graduación posible para un Bachiller en Computación del siglo XXI."
            }
        ]
    }
]

html_template = """<!DOCTYPE html>
<html lang="es" class="scroll-smooth">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Pensum Home School | Bachillerato en Computación & Vibe Coding</title>
    <!-- Tailwind CSS CDN -->
    <script src="https://cdn.tailwindcss.com"></script>
    <script>
        tailwind.config = {
            darkMode: 'class',
            theme: {
                extend: {
                    colors: {
                        brand: {
                            50: '#f0fdf4',
                            500: '#10b981',
                            600: '#059669',
                            700: '#047857',
                        },
                        dark: {
                            900: '#0B0F19',
                            800: '#111827',
                            700: '#1F2937',
                        }
                    },
                    fontFamily: {
                        sans: ['Plus Jakarta Sans', 'Inter', 'sans-serif'],
                    }
                }
            }
        }
    </script>
    <!-- Google Fonts -->
    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
    <link href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@300;400;500;600;700;800&family=Space+Grotesk:wght@500;700&display=swap" rel="stylesheet">
    <!-- Lucide Icons -->
    <script src="https://unpkg.com/lucide@latest"></script>
    <style>
        body {
            font-family: 'Plus Jakarta Sans', sans-serif;
            background-color: #07090E;
            color: #F3F4F6;
        }
        .heading-font {
            font-family: 'Space Grotesk', sans-serif;
        }
        /* Custom scrollbars */
        ::-webkit-scrollbar {
            width: 8px;
            height: 8px;
        }
        ::-webkit-scrollbar-track {
            background: #0B0F19;
        }
        ::-webkit-scrollbar-thumb {
            background: #1F2937;
            border-radius: 4px;
        }
        ::-webkit-scrollbar-thumb:hover {
            background: #374151;
        }
        /* Glowing effects */
        .glass-panel {
            background: rgba(17, 24, 39, 0.7);
            backdrop-filter: blur(16px);
            border: 1px solid rgba(255, 255, 255, 0.08);
        }
        .glass-card {
            background: rgba(15, 23, 42, 0.6);
            backdrop-filter: blur(12px);
            border: 1px solid rgba(255, 255, 255, 0.06);
            transition: all 0.3s cubic-bezier(0.16, 1, 0.3, 1);
        }
        .glass-card:hover {
            border-color: rgba(99, 102, 241, 0.4);
            transform: translateY(-4px);
            box-shadow: 0 20px 40px -15px rgba(99, 102, 241, 0.15);
        }
        .badge-glow {
            box-shadow: 0 0 15px rgba(16, 185, 129, 0.2);
        }
    </style>
</head>
<body class="min-h-screen text-slate-100 selection:bg-emerald-500 selection:text-white relative overflow-x-hidden">

    <!-- Ambient Gradient Blobs -->
    <div class="fixed top-0 left-1/4 w-[600px] h-[600px] bg-emerald-500/10 rounded-full blur-[140px] pointer-events-none -z-10 animate-pulse"></div>
    <div class="fixed bottom-10 right-1/4 w-[500px] h-[500px] bg-indigo-500/10 rounded-full blur-[140px] pointer-events-none -z-10"></div>
    <div class="fixed top-1/2 left-1/2 -translate-x-1/2 -translate-y-1/2 w-[800px] h-[800px] bg-blue-600/5 rounded-full blur-[180px] pointer-events-none -z-10"></div>

    <!-- Header / Navbar -->
    <header class="sticky top-0 z-40 glass-panel border-b border-slate-800/80">
        <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 h-20 flex items-center justify-between">
            <div class="flex items-center space-x-3">
                <div class="w-10 h-10 rounded-xl bg-gradient-to-tr from-emerald-500 to-cyan-500 flex items-center justify-center shadow-lg shadow-emerald-500/20">
                    <i data-lucide="sparkles" class="w-5 h-5 text-slate-950 font-bold"></i>
                </div>
                <div>
                    <h1 class="text-xl font-bold heading-font tracking-tight text-white flex items-center gap-2">
                        PENSUM HOME SCHOOL
                        <span class="text-xs font-semibold px-2.5 py-0.5 rounded-full bg-emerald-500/20 text-emerald-400 border border-emerald-500/30">2026 Ready</span>
                    </h1>
                    <p class="text-xs text-slate-400">Bachillerato en Computación • 40 min/día • Vibe Coding</p>
                </div>
            </div>

            <!-- Global Quick Stats -->
            <div class="hidden md:flex items-center space-x-6 text-xs text-slate-300">
                <div class="flex items-center gap-2">
                    <i data-lucide="clock" class="w-4 h-4 text-emerald-400"></i>
                    <span><strong>40 Min</strong> / Día (7:00-7:40 AM)</span>
                </div>
                <div class="w-px h-4 bg-slate-700"></div>
                <div class="flex items-center gap-2">
                    <i data-lucide="check-circle-2" class="w-4 h-4 text-cyan-400"></i>
                    <span><strong>0 Tareas</strong> para Casa</span>
                </div>
                <div class="w-px h-4 bg-slate-700"></div>
                <div class="flex items-center gap-2">
                    <i data-lucide="calendar" class="w-4 h-4 text-purple-400"></i>
                    <span><strong>9 Meses</strong> / 9 Módulos</span>
                </div>
            </div>

            <!-- Action Button -->
            <div>
                <a href="#modal-cronograma" onclick="openCronogramaModal()" class="inline-flex items-center gap-2 px-4 py-2 rounded-xl bg-slate-800 hover:bg-slate-700 text-xs font-semibold text-slate-200 border border-slate-700 transition">
                    <i data-lucide="info" class="w-4 h-4 text-emerald-400"></i>
                    <span>Dinámica 40 Min</span>
                </a>
            </div>
        </div>
    </header>

    <!-- Hero Section -->
    <section class="relative pt-12 pb-10 px-4 sm:px-6 lg:px-8 max-w-7xl mx-auto text-center">
        <div class="inline-flex items-center gap-2 px-4 py-1.5 rounded-full bg-slate-800/80 border border-slate-700 text-xs text-slate-300 mb-6 badge-glow">
            <span class="w-2 h-2 rounded-full bg-emerald-400 animate-ping"></span>
            <span>Programa Adaptativo de Vanguardia para Bachillerato</span>
        </div>
        <h2 class="text-3xl sm:text-5xl lg:text-6xl font-extrabold heading-font text-transparent bg-clip-text bg-gradient-to-r from-white via-slate-100 to-slate-400 tracking-tight leading-tight max-w-4xl mx-auto">
            Aprende Tecnología Creando Productos Reales con <span class="text-transparent bg-clip-text bg-gradient-to-r from-emerald-400 via-cyan-400 to-indigo-400">Vibe Coding</span>
        </h2>
        <p class="mt-4 text-base sm:text-lg text-slate-400 max-w-3xl mx-auto font-normal leading-relaxed">
            Explora cada módulo y cada lección con su <strong>componente técnico</strong>, su <strong>metodología en 40 minutos</strong>, la <strong>habilidad adquirida</strong> y la <strong>justificación para el mundo real</strong>.
        </p>

        <!-- Grade Selector Switch (Pills) -->
        <div class="mt-10 flex justify-center">
            <div class="p-1.5 rounded-2xl glass-panel inline-flex items-center space-x-2 border border-slate-700/80 shadow-2xl">
                <button id="btn-grade-4" onclick="switchGrade(4)" class="px-6 py-3 rounded-xl text-sm font-bold transition-all duration-300 flex items-center gap-2.5 bg-gradient-to-r from-emerald-500 to-cyan-500 text-slate-950 shadow-lg shadow-emerald-500/20">
                    <i data-lucide="layers" class="w-4 h-4"></i>
                    <span>4to Grado: Web, PlayCanvas 3D & Vibe Coding</span>
                    <span class="px-2 py-0.5 rounded-full bg-slate-950/20 text-slate-950 text-xs">9 Módulos</span>
                </button>
                <button id="btn-grade-5" onclick="switchGrade(5)" class="px-6 py-3 rounded-xl text-sm font-semibold text-slate-400 hover:text-white transition-all duration-300 flex items-center gap-2.5">
                    <i data-lucide="cpu" class="w-4 h-4"></i>
                    <span>5to Grado: Firebase, Agentes IA & Micro-SaaS</span>
                    <span class="px-2 py-0.5 rounded-full bg-slate-800 text-slate-400 text-xs">9 Módulos</span>
                </button>
            </div>
        </div>

        <!-- Search and Quick Filter Bar -->
        <div class="mt-8 max-w-2xl mx-auto flex flex-col sm:flex-row items-center gap-3">
            <div class="relative w-full">
                <i data-lucide="search" class="w-5 h-5 text-slate-400 absolute left-4 top-1/2 -translate-y-1/2 pointer-events-none"></i>
                <input type="text" id="searchInput" oninput="handleSearch()" placeholder="Buscar temas (ej: 3D, Firebase, Vibe Coding, Sheets, IA)..." class="w-full pl-11 pr-4 py-3 rounded-xl bg-slate-900/90 border border-slate-700/80 text-sm text-slate-100 placeholder-slate-500 focus:outline-none focus:border-emerald-500 transition">
            </div>
            <div class="flex items-center gap-2 w-full sm:w-auto shrink-0 justify-center">
                <span class="text-xs text-slate-400 font-medium">Ver:</span>
                <span id="modules-counter" class="text-xs font-bold text-emerald-400 bg-emerald-500/10 border border-emerald-500/20 px-3 py-1.5 rounded-lg">9 Módulos</span>
            </div>
        </div>
    </section>

    <!-- Main Content Container: Modules Grid -->
    <main class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8">

        <!-- Grade Header Banner -->
        <div id="grade-header-banner" class="mb-8 p-6 rounded-2xl glass-panel border border-slate-700/60 relative overflow-hidden flex flex-col md:flex-row items-start md:items-center justify-between gap-4">
            <div class="space-y-1">
                <div class="flex items-center gap-2">
                    <span id="grade-badge" class="px-3 py-1 rounded-full text-xs font-bold bg-emerald-500/20 text-emerald-400 border border-emerald-500/30">CUARTO GRADO DE BACHILLERATO</span>
                    <span class="text-xs text-slate-400">• 36 Semanas de Clase • 9 Proyectos Reales</span>
                </div>
                <h3 id="grade-title" class="text-2xl font-bold heading-font text-white">Fundamentos Digitales, Vibe Coding y Experiencias 3D Web</h3>
                <p id="grade-desc" class="text-sm text-slate-400 max-w-3xl">Desde la arquitectura de hardware y la ofimática en la nube hasta la creación de escenas 3D interactivas con PlayCanvas y despliegue en Vercel.</p>
            </div>
            <div class="shrink-0 flex items-center gap-2">
                <button onclick="expandAllModules()" class="px-3.5 py-2 rounded-xl bg-slate-800 hover:bg-slate-700 text-xs font-semibold text-slate-300 border border-slate-700 transition flex items-center gap-1.5">
                    <i data-lucide="chevrons-up-down" class="w-4 h-4"></i>
                    <span>Expandir Todos</span>
                </button>
            </div>
        </div>

        <!-- Modules Grid List -->
        <div id="modules-container" class="space-y-6">
            <!-- JavaScript will render the modules dynamically here -->
        </div>

    </main>

    <!-- Modal: Detalle de Lección / Semana -->
    <div id="lesson-modal" class="fixed inset-0 z-50 bg-black/80 backdrop-blur-md hidden flex items-center justify-center p-4 overflow-y-auto">
        <div class="glass-panel border border-slate-700 rounded-3xl max-w-3xl w-full p-6 sm:p-8 relative shadow-2xl animate-in fade-in zoom-in-95 duration-200 max-h-[90vh] overflow-y-auto">
            <button onclick="closeLessonModal()" class="absolute top-5 right-5 p-2 rounded-full bg-slate-800 hover:bg-slate-700 text-slate-400 hover:text-white transition">
                <i data-lucide="x" class="w-5 h-5"></i>
            </button>
            <div id="modal-content">
                <!-- Dynamically loaded -->
            </div>
        </div>
    </div>

    <!-- Modal: Dinámica 40 Minutos -->
    <div id="cronograma-modal" class="fixed inset-0 z-50 bg-black/80 backdrop-blur-md hidden flex items-center justify-center p-4">
        <div class="glass-panel border border-slate-700 rounded-3xl max-w-2xl w-full p-6 sm:p-8 relative shadow-2xl">
            <button onclick="closeCronogramaModal()" class="absolute top-5 right-5 p-2 rounded-full bg-slate-800 hover:bg-slate-700 text-slate-400 hover:text-white transition">
                <i data-lucide="x" class="w-5 h-5"></i>
            </button>
            <div class="flex items-center gap-3 mb-6">
                <div class="w-10 h-10 rounded-xl bg-emerald-500/20 text-emerald-400 flex items-center justify-center">
                    <i data-lucide="clock" class="w-6 h-6"></i>
                </div>
                <div>
                    <h3 class="text-xl font-bold heading-font text-white">Estructura de la Clase de 40 Minutos</h3>
                    <p class="text-xs text-slate-400">Lunes a Viernes • 07:00 a 07:40 AM (Hora de Guatemala)</p>
                </div>
            </div>

            <div class="space-y-4">
                <div class="p-4 rounded-xl bg-slate-900/80 border border-slate-800 flex items-start gap-4">
                    <span class="px-2.5 py-1 rounded-lg bg-emerald-500/20 text-emerald-400 text-xs font-bold font-mono shrink-0">07:00 - 07:05</span>
                    <div>
                        <h4 class="text-sm font-bold text-white">1. El Vibe del Día (5 min)</h4>
                        <p class="text-xs text-slate-400 mt-1">Activación de la sesión, planteamiento del reto técnico y visualización del objetivo que lograremos hoy.</p>
                    </div>
                </div>

                <div class="p-4 rounded-xl bg-slate-900/80 border border-slate-800 flex items-start gap-4">
                    <span class="px-2.5 py-1 rounded-lg bg-cyan-500/20 text-cyan-400 text-xs font-bold font-mono shrink-0">07:05 - 07:20</span>
                    <div>
                        <h4 class="text-sm font-bold text-white">2. Live Vibe Coding / Demo Guiada (15 min)</h4>
                        <p class="text-xs text-slate-400 mt-1">El docente comparte pantalla y demuestra clic a clic cómo solicitar el código a la IA, configurar herramientas o conectar servicios sin rodeos.</p>
                    </div>
                </div>

                <div class="p-4 rounded-xl bg-slate-900/80 border border-slate-800 flex items-start gap-4">
                    <span class="px-2.5 py-1 rounded-lg bg-purple-500/20 text-purple-400 text-xs font-bold font-mono shrink-0">07:20 - 07:35</span>
                    <div>
                        <h4 class="text-sm font-bold text-white">3. Personalización & Hands-on (15 min)</h4>
                        <p class="text-xs text-slate-400 mt-1">Los alumnos replican la práctica en sus computadoras, modifican estilos, cambian parámetros y resuelven dudas en tiempo real con el profesor.</p>
                    </div>
                </div>

                <div class="p-4 rounded-xl bg-slate-900/80 border border-slate-800 flex items-start gap-4">
                    <span class="px-2.5 py-1 rounded-lg bg-amber-500/20 text-amber-400 text-xs font-bold font-mono shrink-0">07:35 - 07:40</span>
                    <div>
                        <h4 class="text-sm font-bold text-white">4. Deploy & Guardado Automático (5 min)</h4>
                        <p class="text-xs text-slate-400 mt-1">Guardado en la nube (GitHub/Firebase/Google Drive) y verificación de avance. <strong>Cero tareas para la tarde.</strong></p>
                    </div>
                </div>
            </div>

            <div class="mt-6 pt-4 border-t border-slate-800 flex items-center justify-between text-xs text-slate-400">
                <span>¿Faltó a clase?</span>
                <span class="text-emerald-400 font-semibold flex items-center gap-1">
                    <i data-lucide="video" class="w-3.5 h-3.5"></i> Grabación de 40 min + Guía de 1 página
                </span>
            </div>
        </div>
    </div>

    <!-- Footer -->
    <footer class="mt-20 border-t border-slate-800/80 py-12 glass-panel">
        <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 flex flex-col md:flex-row items-center justify-between gap-6">
            <div class="flex items-center space-x-3">
                <div class="w-8 h-8 rounded-lg bg-emerald-500/20 text-emerald-400 flex items-center justify-center font-bold">
                    <i data-lucide="code-2" class="w-4 h-4"></i>
                </div>
                <div>
                    <p class="text-sm font-bold text-white">Pensum Home School • Bachillerato en Computación</p>
                    <p class="text-xs text-slate-400">Diseñado con estándares de la industria tecnológica 2026</p>
                </div>
            </div>
            <div class="flex flex-wrap items-center justify-center gap-6 text-xs text-slate-400">
                <span class="flex items-center gap-1.5"><i data-lucide="check" class="w-3.5 h-3.5 text-emerald-400"></i> Basado en Mallas MINEDUC</span>
                <span class="flex items-center gap-1.5"><i data-lucide="zap" class="w-3.5 h-3.5 text-cyan-400"></i> Metodología Vibe Coding</span>
                <span class="flex items-center gap-1.5"><i data-lucide="cloud" class="w-3.5 h-3.5 text-indigo-400"></i> Google Firebase & PlayCanvas</span>
                <span class="flex items-center gap-1.5"><i data-lucide="shield" class="w-3.5 h-3.5 text-amber-400"></i> 100% Sin Tareas en Casa</span>
            </div>
        </div>
    </footer>

    <!-- Application Logic (Vanilla JS) -->
    <script>
        const data4to = """ + json.dumps(modules_4to, ensure_ascii=False) + """;
        const data5to = """ + json.dumps(modules_5to, ensure_ascii=False) + """;

        let currentGrade = 4;
        let expandedModules = new Set();

        function switchGrade(grade) {
            currentGrade = grade;
            const btn4 = document.getElementById('btn-grade-4');
            const btn5 = document.getElementById('btn-grade-5');
            const banner = document.getElementById('grade-header-banner');
            const badge = document.getElementById('grade-badge');
            const title = document.getElementById('grade-title');
            const desc = document.getElementById('grade-desc');

            if (grade === 4) {
                btn4.className = "px-6 py-3 rounded-xl text-sm font-bold transition-all duration-300 flex items-center gap-2.5 bg-gradient-to-r from-emerald-500 to-cyan-500 text-slate-950 shadow-lg shadow-emerald-500/20";
                btn5.className = "px-6 py-3 rounded-xl text-sm font-semibold text-slate-400 hover:text-white transition-all duration-300 flex items-center gap-2.5";
                badge.innerText = "CUARTO GRADO DE BACHILLERATO";
                badge.className = "px-3 py-1 rounded-full text-xs font-bold bg-emerald-500/20 text-emerald-400 border border-emerald-500/30";
                title.innerText = "Fundamentos Digitales, Vibe Coding y Experiencias 3D Web";
                desc.innerText = "Desde la arquitectura de hardware y la ofimática en la nube hasta la creación de escenas 3D interactivas con PlayCanvas y despliegue en Vercel.";
            } else {
                btn5.className = "px-6 py-3 rounded-xl text-sm font-bold transition-all duration-300 flex items-center gap-2.5 bg-gradient-to-r from-purple-500 to-indigo-500 text-white shadow-lg shadow-purple-500/20";
                btn4.className = "px-6 py-3 rounded-xl text-sm font-semibold text-slate-400 hover:text-white transition-all duration-300 flex items-center gap-2.5";
                badge.innerText = "QUINTO GRADO DE BACHILLERATO";
                badge.className = "px-3 py-1 rounded-full text-xs font-bold bg-purple-500/20 text-purple-400 border border-purple-500/30";
                title.innerText = "Soluciones Digitales, Firebase, Agentes de IA y Productos Vendibles";
                desc.innerText = "Desarrollo full-stack asistido por IA, bases de datos en tiempo real con Google Firebase, agentes autónomos y lanzamiento comercial de micro-SaaS.";
            }

            expandedModules.clear();
            renderModules();
        }

        function getCurrentData() {
            return currentGrade === 4 ? data4to : data5to;
        }

        function toggleModule(moduleId) {
            if (expandedModules.has(moduleId)) {
                expandedModules.delete(moduleId);
            } else {
                expandedModules.add(moduleId);
            }
            renderModules();
        }

        function expandAllModules() {
            const data = getCurrentData();
            if (expandedModules.size === data.length) {
                expandedModules.clear();
            } else {
                data.forEach(m => expandedModules.add(m.id));
            }
            renderModules();
        }

        function handleSearch() {
            renderModules();
        }

        function renderModules() {
            const container = document.getElementById('modules-container');
            const query = document.getElementById('searchInput').value.toLowerCase().trim();
            const data = getCurrentData();

            const filtered = data.filter(m => {
                if (!query) return true;
                const matchModule = m.titulo.toLowerCase().includes(query) ||
                                    m.tagline.toLowerCase().includes(query) ||
                                    m.tag.toLowerCase().includes(query) ||
                                    m.proyecto.toLowerCase().includes(query);
                const matchWeek = m.semanas.some(w => 
                    w.titulo.toLowerCase().includes(query) ||
                    w.componente.toLowerCase().includes(query) ||
                    w.metodologia.toLowerCase().includes(query) ||
                    w.habilidad.toLowerCase().includes(query) ||
                    w.justificacion.toLowerCase().includes(query)
                );
                return matchModule || matchWeek;
            });

            document.getElementById('modules-counter').innerText = `${filtered.length} Módulos`;

            if (filtered.length === 0) {
                container.innerHTML = `
                    <div class="p-12 text-center rounded-2xl glass-panel border border-slate-800">
                        <i data-lucide="search-x" class="w-12 h-12 text-slate-500 mx-auto mb-3"></i>
                        <h4 class="text-lg font-bold text-slate-300">No se encontraron resultados</h4>
                        <p class="text-sm text-slate-500 mt-1">Intenta con otra palabra clave como "3D", "Firebase", "Ofimática" o "JavaScript".</p>
                    </div>
                `;
                lucide.createIcons();
                return;
            }

            container.innerHTML = filtered.map(m => {
                const isExpanded = expandedModules.has(m.id) || query.length > 0;
                return `
                    <div class="glass-card rounded-2xl border border-slate-800 overflow-hidden transition-all duration-300">
                        <!-- Module Header Bar -->
                        <div onclick="toggleModule('${m.id}')" class="p-5 sm:p-6 cursor-pointer flex flex-col md:flex-row items-start md:items-center justify-between gap-4 hover:bg-slate-800/40 transition">
                            <div class="flex items-start gap-4">
                                <div class="w-12 h-12 rounded-xl bg-gradient-to-br ${m.color} flex items-center justify-center text-slate-950 font-bold shrink-0 shadow-md">
                                    <span class="text-base font-black">M${m.mes}</span>
                                </div>
                                <div>
                                    <div class="flex items-center gap-2.5 flex-wrap">
                                        <span class="text-xs font-bold text-slate-400 uppercase tracking-wider">Mes ${m.mes} • 4 Semanas</span>
                                        <span class="px-2.5 py-0.5 rounded-full text-xs font-semibold bg-slate-800 text-slate-300 border border-slate-700">${m.tag}</span>
                                    </div>
                                    <h4 class="text-lg sm:text-xl font-bold text-white mt-1 heading-font">${m.titulo}</h4>
                                    <p class="text-xs sm:text-sm text-slate-400 mt-0.5">${m.tagline}</p>
                                </div>
                            </div>

                            <div class="flex items-center gap-4 w-full md:w-auto justify-between md:justify-end pt-2 md:pt-0 border-t md:border-t-0 border-slate-800">
                                <div class="text-left md:text-right">
                                    <span class="text-xs text-slate-500 block">Proyecto de Fin de Mes</span>
                                    <span class="text-xs font-semibold text-emerald-400 max-w-xs truncate block">${m.proyecto}</span>
                                </div>
                                <div class="w-8 h-8 rounded-full bg-slate-800 flex items-center justify-center text-slate-400 group-hover:text-white transition shrink-0">
                                    <i data-lucide="${isExpanded ? 'chevron-up' : 'chevron-down'}" class="w-4 h-4"></i>
                                </div>
                            </div>
                        </div>

                        <!-- Weeks / Lessons Content -->
                        ${isExpanded ? `
                            <div class="border-t border-slate-800/80 bg-slate-950/60 p-5 sm:p-6 space-y-4 animate-in fade-in duration-200">
                                <div class="grid grid-cols-1 md:grid-cols-2 gap-4">
                                    ${m.semanas.map(w => `
                                        <div class="p-4 rounded-xl bg-slate-900/90 border border-slate-800/80 hover:border-slate-700 transition flex flex-col justify-between">
                                            <div>
                                                <div class="flex items-center justify-between gap-2 mb-2">
                                                    <span class="px-2 py-0.5 rounded-md bg-emerald-500/10 text-emerald-400 text-xs font-mono font-bold">Semana ${w.semana}</span>
                                                    <span class="text-xs text-slate-500">40 min/día</span>
                                                </div>
                                                <h5 class="text-sm font-bold text-slate-100">${w.titulo}</h5>

                                                <!-- Detalle Cuádruple Solicitado -->
                                                <div class="mt-3 space-y-2 text-xs">
                                                    <div class="p-2 rounded-lg bg-slate-950/80 border border-slate-800/60">
                                                        <span class="font-bold text-cyan-400 block mb-0.5 flex items-center gap-1">
                                                            <i data-lucide="book-open" class="w-3.5 h-3.5"></i> Componente a Aprender:
                                                        </span>
                                                        <p class="text-slate-300">${w.componente}</p>
                                                    </div>

                                                    <div class="p-2 rounded-lg bg-slate-950/80 border border-slate-800/60">
                                                        <span class="font-bold text-purple-400 block mb-0.5 flex items-center gap-1">
                                                            <i data-lucide="zap" class="w-3.5 h-3.5"></i> Metodología (40 min):
                                                        </span>
                                                        <p class="text-slate-300">${w.metodologia}</p>
                                                    </div>

                                                    <div class="p-2 rounded-lg bg-slate-950/80 border border-slate-800/60">
                                                        <span class="font-bold text-emerald-400 block mb-0.5 flex items-center gap-1">
                                                            <i data-lucide="award" class="w-3.5 h-3.5"></i> Habilidad Adquirida:
                                                        </span>
                                                        <p class="text-slate-300">${w.habilidad}</p>
                                                    </div>

                                                    <div class="p-2 rounded-lg bg-slate-950/80 border border-slate-800/60">
                                                        <span class="font-bold text-amber-400 block mb-0.5 flex items-center gap-1">
                                                            <i data-lucide="help-circle" class="w-3.5 h-3.5"></i> Justificación de Valor:
                                                        </span>
                                                        <p class="text-slate-300">${w.justificacion}</p>
                                                    </div>
                                                </div>
                                            </div>

                                            <div class="mt-3 pt-2.5 border-t border-slate-800 flex items-center justify-between text-xs">
                                                <span class="text-slate-500">Avance Práctico:</span>
                                                <span class="text-slate-300 font-medium">Viernes en clase (Sin tareas)</span>
                                            </div>
                                        </div>
                                    `).join('')}
                                </div>

                                <!-- Monthly Project Callout -->
                                <div class="mt-4 p-4 rounded-xl bg-gradient-to-r from-emerald-500/10 via-cyan-500/10 to-indigo-500/10 border border-emerald-500/20 flex flex-col sm:flex-row items-start sm:items-center justify-between gap-3">
                                    <div class="flex items-center gap-3">
                                        <div class="w-8 h-8 rounded-lg bg-emerald-500/20 text-emerald-400 flex items-center justify-center shrink-0">
                                            <i data-lucide="trophy" class="w-4 h-4"></i>
                                        </div>
                                        <div>
                                            <span class="text-xs font-bold text-emerald-400 uppercase tracking-wide">Proyecto Calificable del Módulo ${m.mes}</span>
                                            <h6 class="text-sm font-bold text-white">${m.proyecto}</h6>
                                        </div>
                                    </div>
                                    <span class="px-3 py-1 rounded-full text-xs font-semibold bg-emerald-500/20 text-emerald-300 border border-emerald-500/30 shrink-0">
                                        Semana 4 en Vivo
                                    </span>
                                </div>
                            </div>
                        ` : ''}
                    </div>
                `;
            }).join('');

            lucide.createIcons();
        }

        function openCronogramaModal() {
            document.getElementById('cronograma-modal').classList.remove('hidden');
            lucide.createIcons();
        }

        function closeCronogramaModal() {
            document.getElementById('cronograma-modal').classList.add('hidden');
        }

        // Close modal on Escape
        window.addEventListener('keydown', (e) => {
            if (e.key === 'Escape') {
                closeCronogramaModal();
            }
        });

        // Initialize on load
        document.addEventListener('DOMContentLoaded', () => {
            renderModules();
            lucide.createIcons();
        });
    </script>
</body>
</html>
"""

if __name__ == '__main__':
    with open("index.html", "w", encoding="utf-8") as f:
        f.write(html_template)
    print("Website index.html generated successfully!")
