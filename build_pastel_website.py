# -*- coding: utf-8 -*-
"""
Script to generate the Pensum Home School website with the EXACT SAME MAQUETADO
as the playful/pastel layout (same components, header, greeting, horizontal cards,
arrow scroll buttons, active module banner, collapsible accordion, 4-pillar cards, footer),
BUT completely eliminating white and white-derived backgrounds on all elements.
"""
import json
import build_website

modules_4to = build_website.modules_4to
modules_5to = build_website.modules_5to

html_template = """<!DOCTYPE html>
<html lang="es" class="dark">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Pensum Home School | Bachillerato en Computación</title>
    <!-- Tailwind CSS CDN -->
    <script src="https://cdn.tailwindcss.com"></script>
    <script>
        tailwind.config = {
            darkMode: 'class',
            theme: {
                extend: {
                    colors: {
                        pagebg: '#0A0F1D',
                        mainpanel: '#121A2D',
                        carddark: '#162238',
                        carddarkhover: '#1D2B46',
                        paneldark: '#0C1322',
                        subcard1: '#101B2E',
                        subcard2: '#1C162A',
                        subcard3: '#0D211B',
                        subcard4: '#20180E',
                        inkborder: '#283858',
                        coral: '#FF7575',
                        butter: '#FDE080',
                        babyblue: '#7AB3F7',
                        mint: '#5EEAD4',
                    },
                    fontFamily: {
                        sans: ['Nunito', 'Plus Jakarta Sans', 'sans-serif'],
                        display: ['Outfit', 'Nunito', 'sans-serif'],
                        mono: ['JetBrains Mono', 'monospace'],
                    },
                    boxShadow: {
                        'fun': '0 4px 0 0 #060912',
                        'fun-lg': '0 6px 0 0 #060912',
                        'fun-sm': '0 2px 0 0 #060912',
                        'fun-active': '0 1px 0 0 #060912',
                    }
                }
            }
        }
    </script>
    <!-- Google Fonts: Nunito & Outfit -->
    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
    <link href="https://fonts.googleapis.com/css2?family=Nunito:wght@400;600;700;800;900&family=Outfit:wght@600;700;800;900&family=JetBrains+Mono:wght@500;700&display=swap" rel="stylesheet">
    <!-- Lucide Icons -->
    <script src="https://unpkg.com/lucide@latest"></script>
    <style>
        body {
            background-color: #0A0F1D;
            background-image: radial-gradient(rgba(255, 255, 255, 0.05) 1px, transparent 1px);
            background-size: 28px 28px;
            color: #FFFFFF;
            font-family: 'Nunito', sans-serif;
            -webkit-font-smoothing: antialiased;
        }
        .heading-font {
            font-family: 'Outfit', sans-serif;
        }
        /* Hide scrollbars for clean horizontal slider */
        .no-scrollbar::-webkit-scrollbar {
            display: none;
        }
        .no-scrollbar {
            -ms-overflow-style: none;
            scrollbar-width: none;
        }
        /* Custom scrollbar for inner contents */
        ::-webkit-scrollbar {
            width: 6px;
            height: 6px;
        }
        ::-webkit-scrollbar-track {
            background: #0C1322;
        }
        ::-webkit-scrollbar-thumb {
            background: #283858;
            border-radius: 4px;
        }
        ::-webkit-scrollbar-thumb:hover {
            background: #394E7A;
        }
        /* Smooth transitions */
        .accordion-content {
            transition: max-height 0.3s ease-in-out, opacity 0.3s ease-in-out;
        }
    </style>
</head>
<body class="min-h-screen py-6 px-3 sm:px-6 lg:px-8 flex flex-col items-center">

    <!-- Main Outer Container (Same maquetado, avoiding white) -->
    <div class="max-w-6xl w-full bg-mainpanel rounded-[28px] border-[3.5px] border-inkborder shadow-fun-lg p-5 sm:p-8 flex flex-col space-y-6">

        <!-- Top Header Navigation -->
        <header class="flex flex-col sm:flex-row items-center justify-between pb-5 border-b-[2.5px] border-inkborder/50 gap-4">
            
            <!-- Brand / Logo Area -->
            <div class="flex items-center space-x-3.5">
                <div class="w-12 h-12 rounded-2xl bg-butter border-[2.5px] border-inkborder flex items-center justify-center shadow-fun-sm rotate-[-3deg]">
                    <span class="text-2xl">🚀</span>
                </div>
                <div>
                    <h1 class="text-xl sm:text-2xl font-black text-white heading-font tracking-tight">
                        PENSUM HOME SCHOOL
                    </h1>
                    <p class="text-xs font-bold text-slate-300">
                        Bachillerato en Computación
                    </p>
                </div>
            </div>

            <!-- Actions Area: Grade Toggle Buttons & Link to Tutor Portal -->
            <div class="flex flex-wrap items-center gap-2.5">
                <div class="flex items-center gap-2.5 p-1.5 rounded-2xl bg-paneldark border-[2.5px] border-inkborder">
                    <button id="btn-grade-4" onclick="setGrade(4)" class="px-5 py-2 rounded-xl text-xs sm:text-sm font-extrabold border-[2px] border-inkborder bg-coral text-[#0A0F1D] shadow-fun-sm transition-all transform active:translate-y-0.5 active:shadow-fun-active">
                        4to Grado: Web & 3D
                    </button>
                    <button id="btn-grade-5" onclick="setGrade(5)" class="px-5 py-2 rounded-xl text-xs sm:text-sm font-extrabold border-[2px] border-transparent text-slate-300 hover:text-white transition-all">
                        5to Grado: Firebase & IA
                    </button>
                </div>

                <!-- Tutor Guide Portal Link -->
                <a href="guia_tutor.html" class="px-4 py-2.5 rounded-2xl text-xs sm:text-sm font-black border-[2.5px] border-inkborder bg-butter hover:bg-butter/90 text-[#0A0F1D] shadow-fun-sm flex items-center gap-2 transition-all transform active:translate-y-0.5" title="Abrir la Guía del Tutor y Recursos de Clase">
                    <span>👨‍🏫</span>
                    <span>Portal del Tutor</span>
                </a>
            </div>

        </header>

        <!-- Main Heading Banner -->
        <div class="text-center py-2 space-y-2">
            <span id="grade-badge" class="inline-block px-4 py-1 rounded-full text-xs font-black tracking-wider uppercase bg-butter text-[#0A0F1D] border-[2px] border-inkborder shadow-fun-sm">
                CUARTO GRADO DE BACHILLERATO
            </span>
            <h2 id="grade-title" class="text-2xl sm:text-4xl font-black text-white heading-font">
                ¡Hola! ¿Listos para crear software y mundos 3D?
            </h2>
        </div>

        <!-- 1. HORIZONTAL MODULE BOXES (CUADROS EN HORIZONTAL) -->
        <div class="space-y-2.5">
            <div class="flex items-center justify-between px-1">
                <span class="text-xs font-black text-slate-200 uppercase tracking-wider flex items-center gap-1.5">
                    <i data-lucide="layout-grid" class="w-4 h-4 text-coral"></i>
                    <span>Módulos del Año (9 Meses)</span>
                </span>
                
                <!-- Controles Tipo Flecha para Desplazamiento Horizontal -->
                <div class="flex items-center gap-2">
                    <button id="btn-scroll-left" onclick="scrollModules('left')" title="Desplazar hacia la izquierda" class="px-3 py-1.5 rounded-xl bg-carddark hover:bg-butter hover:text-[#0A0F1D] text-slate-200 border-[2px] border-inkborder shadow-fun-sm flex items-center gap-1.5 font-black text-xs transition-all active:translate-y-0.5 active:shadow-fun-active">
                        <i data-lucide="arrow-left" class="w-4 h-4 text-current"></i>
                        <span class="hidden sm:inline">Anterior</span>
                    </button>
                    <button id="btn-scroll-right" onclick="scrollModules('right')" title="Desplazar hacia la derecha" class="px-3 py-1.5 rounded-xl bg-carddark hover:bg-butter hover:text-[#0A0F1D] text-slate-200 border-[2px] border-inkborder shadow-fun-sm flex items-center gap-1.5 font-black text-xs transition-all active:translate-y-0.5 active:shadow-fun-active">
                        <span class="hidden sm:inline">Siguiente</span>
                        <i data-lucide="arrow-right" class="w-4 h-4 text-current"></i>
                    </button>
                </div>
            </div>

            <!-- Scrollable Horizontal Row -->
            <div id="horizontal-modules-bar" class="flex gap-3.5 overflow-x-auto pb-3 pt-1 px-1 no-scrollbar scroll-smooth">
                <!-- Dynamically populated horizontal cards -->
            </div>
        </div>

        <!-- 2. SELECTED MODULE DETAILS & ACCORDION LESSONS LIST -->
        <div id="module-detail-panel" class="bg-paneldark border-[2.5px] border-inkborder rounded-2xl p-4 sm:p-6 space-y-5">
            
            <!-- Module Active Banner -->
            <div class="flex flex-col sm:flex-row items-start sm:items-center justify-between gap-3 bg-carddark p-4 rounded-xl border-[2px] border-inkborder shadow-fun-sm">
                <div>
                    <div class="flex items-center gap-2">
                        <span id="active-mod-num" class="px-2.5 py-0.5 rounded-lg bg-coral text-[#0A0F1D] font-black text-xs border-[1.5px] border-inkborder font-mono">Módulo 1</span>
                        <span id="active-mod-tag" class="text-xs font-bold text-slate-300 font-mono">Mes 1 • 4 Semanas</span>
                    </div>
                    <h3 id="active-mod-title" class="text-lg sm:text-xl font-black text-white heading-font mt-1">Título del Módulo</h3>
                    <p id="active-mod-tagline" class="text-xs text-slate-300 font-bold mt-0.5">Descripción breve del módulo</p>
                </div>

                <div class="bg-butter p-3 rounded-xl border-[2px] border-inkborder shadow-fun-sm max-w-sm w-full sm:w-auto shrink-0 text-left">
                    <span class="text-[10px] font-black uppercase tracking-wider text-[#0A0F1D] block">🏆 Proyecto de Fin de Mes:</span>
                    <span id="active-mod-project" class="text-xs font-extrabold text-[#0A0F1D] block leading-tight">Nombre del Proyecto</span>
                </div>
            </div>

            <!-- COLLAPSIBLE LESSONS LIST (LISTAS COLAPSADAS) -->
            <div class="space-y-2.5">
                <div class="flex items-center justify-between px-1">
                    <h4 class="text-xs font-black uppercase tracking-wider text-slate-200 flex items-center gap-1.5">
                        <i data-lucide="list-collapse" class="w-4 h-4 text-coral"></i>
                        <span>Las 4 Lecciones del Módulo (Haz clic para abrir cada una)</span>
                    </h4>
                    <span class="text-[11px] font-bold text-slate-400 font-mono">40 min diarios en vivo</span>
                </div>

                <!-- Lessons Accordion Container -->
                <div id="lessons-accordion-container" class="space-y-3">
                    <!-- Dynamically populated accordion items -->
                </div>
            </div>

        </div>

        <!-- Bottom Footer with Friendly Info -->
        <footer class="pt-3 border-t-[2px] border-inkborder/50 flex flex-col sm:flex-row items-center justify-between gap-3 text-xs font-bold text-slate-300">
            <div class="flex items-center gap-2">
                <span>🎒 Home School 2026</span>
                <span>•</span>
                <a href="guia_tutor.html" class="text-butter hover:underline flex items-center gap-1 font-black">
                    <span>👨‍🏫 Acceso a Guía del Tutor y Recursos</span>
                </a>
            </div>
            <div class="flex items-center gap-3">
                <span class="px-2.5 py-1 rounded-lg bg-mint text-[#0A0F1D] border-[1.5px] border-inkborder text-[11px] font-black">
                    Grabación + Guía de 1 pág si faltas
                </span>
            </div>
        </footer>

    </div>

    <!-- Application Logic -->
    <script>
        const data4to = """ + json.dumps(modules_4to, ensure_ascii=False) + """;
        const data5to = """ + json.dumps(modules_5to, ensure_ascii=False) + """;

        let currentGrade = 4;
        let selectedModuleIndex = 0;
        let openLessonIndex = 0; // The first week is open by default

        // Saturated pastel colors for module badges (High contrast, non-white)
        const pastelColors = [
            { bg: 'bg-coral', text: 'text-[#0A0F1D]' },
            { bg: 'bg-butter', text: 'text-[#0A0F1D]' },
            { bg: 'bg-mint', text: 'text-[#0A0F1D]' },
            { bg: 'bg-babyblue', text: 'text-[#0A0F1D]' },
            { bg: 'bg-[#FED7AA]', text: 'text-[#0A0F1D]' }, // peach
            { bg: 'bg-[#DDD6FE]', text: 'text-[#0A0F1D]' }, // lavender
            { bg: 'bg-[#FBCFE8]', text: 'text-[#0A0F1D]' }, // pink
            { bg: 'bg-[#BAE6FD]', text: 'text-[#0A0F1D]' }, // sky
            { bg: 'bg-mint', text: 'text-[#0A0F1D]' },
        ];

        function setGrade(grade) {
            currentGrade = grade;
            selectedModuleIndex = 0;
            openLessonIndex = 0;

            const btn4 = document.getElementById('btn-grade-4');
            const btn5 = document.getElementById('btn-grade-5');
            const badge = document.getElementById('grade-badge');
            const title = document.getElementById('grade-title');

            if (grade === 4) {
                btn4.className = "px-5 py-2 rounded-xl text-xs sm:text-sm font-extrabold border-[2px] border-inkborder bg-coral text-[#0A0F1D] shadow-fun-sm transition-all transform active:translate-y-0.5 active:shadow-fun-active";
                btn5.className = "px-5 py-2 rounded-xl text-xs sm:text-sm font-extrabold border-[2px] border-transparent text-slate-300 hover:text-white transition-all";
                badge.innerText = "CUARTO GRADO DE BACHILLERATO";
                badge.className = "inline-block px-4 py-1 rounded-full text-xs font-black tracking-wider uppercase bg-butter text-[#0A0F1D] border-[2px] border-inkborder shadow-fun-sm";
                title.innerText = "¡Hola! ¿Listos para crear software y mundos 3D?";
            } else {
                btn5.className = "px-5 py-2 rounded-xl text-xs sm:text-sm font-extrabold border-[2px] border-inkborder bg-babyblue text-[#0A0F1D] shadow-fun-sm transition-all transform active:translate-y-0.5 active:shadow-fun-active";
                btn4.className = "px-5 py-2 rounded-xl text-xs sm:text-sm font-extrabold border-[2px] border-transparent text-slate-300 hover:text-white transition-all";
                badge.innerText = "QUINTO GRADO DE BACHILLERATO";
                badge.className = "inline-block px-4 py-1 rounded-full text-xs font-black tracking-wider uppercase bg-mint text-[#0A0F1D] border-[2px] border-inkborder shadow-fun-sm";
                title.innerText = "¡Hola! ¿Listos para crear con Firebase y Agentes de IA?";
            }

            renderHorizontalModules();
            renderActiveModule();
        }

        function getCurrentData() {
            return currentGrade === 4 ? data4to : data5to;
        }

        function selectModule(index) {
            selectedModuleIndex = index;
            openLessonIndex = 0; // open first week of newly selected module
            renderHorizontalModules();
            renderActiveModule();

            // Smoothly center the selected card
            const bar = document.getElementById('horizontal-modules-bar');
            if (bar && bar.children[index]) {
                bar.children[index].scrollIntoView({ behavior: 'smooth', inline: 'center', block: 'nearest' });
            }
        }

        function toggleLesson(weekIndex) {
            if (openLessonIndex === weekIndex) {
                openLessonIndex = -1; // collapse all if clicking open one
            } else {
                openLessonIndex = weekIndex;
            }
            renderActiveModule();
        }

        function renderHorizontalModules() {
            const bar = document.getElementById('horizontal-modules-bar');
            const data = getCurrentData();

            bar.innerHTML = data.map((m, idx) => {
                const isSelected = idx === selectedModuleIndex;
                const pastel = pastelColors[idx % pastelColors.length];
                
                return `
                    <div onclick="selectModule(${idx})" class="cursor-pointer shrink-0 w-52 sm:w-60 p-4 rounded-2xl border-[2.5px] transition-all transform ${
                        isSelected 
                        ? `bg-carddarkhover border-cyan-400 shadow-fun scale-[1.02] translate-y-[-2px]` 
                        : 'bg-carddark hover:bg-carddarkhover border-inkborder shadow-sm'
                    } flex flex-col justify-between">
                        <div>
                            <div class="flex items-center justify-between mb-2">
                                <span class="px-2 py-0.5 rounded-lg text-xs font-black border-[1.5px] border-inkborder ${isSelected ? 'bg-cyan-400 text-[#0A0F1D]' : `${pastel.bg} ${pastel.text}`} font-mono">
                                    Módulo ${m.mes}
                                </span>
                                <span class="text-[10px] font-bold text-slate-300 font-mono">Mes ${m.mes}</span>
                            </div>
                            <h4 class="text-sm font-black text-white heading-font leading-snug line-clamp-2">${m.titulo}</h4>
                        </div>

                        <div class="mt-3 pt-2 border-t-[1.5px] border-inkborder/50 flex items-center justify-between text-[11px] font-bold text-slate-300">
                            <span>4 Lecciones</span>
                            <span class="text-xs font-black ${isSelected ? 'text-cyan-300' : 'text-slate-400'}">
                                ${isSelected ? '● Activo' : 'Ver →'}
                            </span>
                        </div>
                    </div>
                `;
            }).join('');
        }

        function renderActiveModule() {
            const data = getCurrentData();
            const m = data[selectedModuleIndex];

            // Update Active Banner Info
            document.getElementById('active-mod-num').innerText = `Módulo ${m.mes}`;
            document.getElementById('active-mod-tag').innerText = `Mes ${m.mes} • 4 Semanas de Clase`;
            document.getElementById('active-mod-title').innerText = m.titulo;
            document.getElementById('active-mod-tagline').innerText = m.tagline;
            document.getElementById('active-mod-project').innerText = m.proyecto;

            // Render Collapsible Lessons (Accordion)
            const accordionContainer = document.getElementById('lessons-accordion-container');
            
            accordionContainer.innerHTML = m.semanas.map((w, wIdx) => {
                const isOpen = openLessonIndex === wIdx;
                
                return `
                    <div class="bg-carddark rounded-xl border-[2px] border-inkborder shadow-fun-sm overflow-hidden transition-all">
                        
                        <!-- Collapsible Header (Click to Open/Close) -->
                        <div onclick="toggleLesson(${wIdx})" class="p-3.5 sm:p-4 cursor-pointer flex items-center justify-between hover:bg-carddarkhover transition select-none">
                            <div class="flex items-center gap-3">
                                <span class="w-8 h-8 rounded-lg bg-butter border-[1.5px] border-inkborder flex items-center justify-center font-mono font-black text-xs text-[#0A0F1D] shrink-0">
                                    S${w.semana}
                                </span>
                                <div>
                                    <span class="text-[10px] font-black uppercase text-slate-400 font-mono block">Lección ${w.semana} • 40 Minutos Diarios</span>
                                    <h5 class="text-sm sm:text-base font-black text-white heading-font">${w.titulo}</h5>
                                </div>
                            </div>

                            <div class="flex items-center gap-2 shrink-0">
                                <span class="hidden sm:inline-block text-[11px] font-bold text-slate-300">
                                    ${isOpen ? 'Cerrar detalle' : 'Ver detalle'}
                                </span>
                                <div class="w-7 h-7 rounded-lg bg-paneldark border-[1.5px] border-inkborder flex items-center justify-center font-bold text-cyan-400 text-sm">
                                    ${isOpen ? '−' : '+'}
                                </div>
                            </div>
                        </div>

                        <!-- Collapsed Content Body (Shows when open) -->
                        ${isOpen ? `
                            <div class="p-4 sm:p-5 border-t-[2px] border-inkborder/60 bg-paneldark/90 space-y-3.5 animate-in fade-in duration-200">
                                
                                <div class="grid grid-cols-1 md:grid-cols-2 gap-3 text-xs">
                                    
                                    <!-- Pillar 1: Componente a Aprender -->
                                    <div class="p-3 rounded-xl bg-subcard1 border-[1.5px] border-coral/60 space-y-1 shadow-sm">
                                        <div class="flex items-center gap-1.5 font-black text-coral text-[11px] uppercase tracking-wide">
                                            <span class="w-2 h-2 rounded-full bg-coral"></span>
                                            <span>Componente a Aprender:</span>
                                        </div>
                                        <p class="text-slate-200 font-bold leading-relaxed">${w.componente}</p>
                                    </div>

                                    <!-- Pillar 2: Metodología (40 min) -->
                                    <div class="p-3 rounded-xl bg-subcard2 border-[1.5px] border-butter/60 space-y-1 shadow-sm">
                                        <div class="flex items-center gap-1.5 font-black text-butter text-[11px] uppercase tracking-wide">
                                            <span class="w-2 h-2 rounded-full bg-butter"></span>
                                            <span>Metodología (40 Minutos):</span>
                                        </div>
                                        <p class="text-slate-200 font-bold leading-relaxed">${w.metodologia}</p>
                                    </div>

                                    <!-- Pillar 3: Habilidad Adquirida -->
                                    <div class="p-3 rounded-xl bg-subcard3 border-[1.5px] border-mint/60 space-y-1 shadow-sm">
                                        <div class="flex items-center gap-1.5 font-black text-mint text-[11px] uppercase tracking-wide">
                                            <span class="w-2 h-2 rounded-full bg-mint"></span>
                                            <span>Habilidad que Queda en el Estudiante:</span>
                                        </div>
                                        <p class="text-slate-200 font-bold leading-relaxed">${w.habilidad}</p>
                                    </div>

                                    <!-- Pillar 4: Justificación de Valor -->
                                    <div class="p-3 rounded-xl bg-subcard4 border-[1.5px] border-babyblue/60 space-y-1 shadow-sm">
                                        <div class="flex items-center gap-1.5 font-black text-babyblue text-[11px] uppercase tracking-wide">
                                            <span class="w-2 h-2 rounded-full bg-babyblue"></span>
                                            <span>Justificación de ese Conocimiento:</span>
                                        </div>
                                        <p class="text-slate-200 font-bold leading-relaxed">${w.justificacion}</p>
                                    </div>

                                </div>

                                <div class="p-2.5 rounded-lg bg-mint/15 border-[1.5px] border-mint/40 flex items-center justify-between text-xs font-bold text-mint">
                                    <span class="flex items-center gap-1.5">
                                        <span>📅 Avance Semanal:</span>
                                        <span class="font-normal text-slate-300">Se califica el viernes en los últimos 10 min de clase.</span>
                                    </span>
                                </div>

                            </div>
                        ` : ''}

                    </div>
                `;
            }).join('');

            lucide.createIcons();
        }

        // Desplazamiento horizontal controlado por flechas
        function scrollModules(direction) {
            const bar = document.getElementById('horizontal-modules-bar');
            if (!bar) return;
            const scrollDistance = 260;
            if (direction === 'left') {
                bar.scrollBy({ left: -scrollDistance, behavior: 'smooth' });
            } else {
                bar.scrollBy({ left: scrollDistance, behavior: 'smooth' });
            }
        }

        function setupScrollControls() {
            const bar = document.getElementById('horizontal-modules-bar');
            if (!bar) return;

            // Soporte adicional para scroll con rueda de mouse sobre la barra
            bar.addEventListener('wheel', (e) => {
                if (Math.abs(e.deltaY) > 0) {
                    e.preventDefault();
                    bar.scrollBy({ left: e.deltaY * 0.9, behavior: 'smooth' });
                }
            }, { passive: false });
        }

        // Initialize on load
        document.addEventListener('DOMContentLoaded', () => {
            renderHorizontalModules();
            renderActiveModule();
            setupScrollControls();
        });
    </script>
</body>
</html>
"""

with open("index.html", "w", encoding="utf-8") as f:
    f.write(html_template)

print("Website generated successfully with original layout and zero white backgrounds in index.html!")
