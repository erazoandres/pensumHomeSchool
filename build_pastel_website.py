# -*- coding: utf-8 -*-
"""
Script to generate the playful, pastel, friendly Home School website
matching the user's reference image (soft baby blue background, white cards,
deep navy outlines, pastel coral/yellow/blue buttons, horizontal module boxes,
and collapsible accordion lesson lists).
"""
import json
import build_website

modules_4to = build_website.modules_4to
modules_5to = build_website.modules_5to

html_template = """<!DOCTYPE html>
<html lang="es">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Pensum Home School | Bachillerato en Computación</title>
    <!-- Tailwind CSS CDN -->
    <script src="https://cdn.tailwindcss.com"></script>
    <script>
        tailwind.config = {
            theme: {
                extend: {
                    colors: {
                        skybg: '#DDE9F8',
                        navydark: '#1B2456',
                        coral: '#FF9B9B',
                        butter: '#FDE080',
                        babyblue: '#A5C9F6',
                        mint: '#A2E8DD',
                        cardbg: '#FFFFFF',
                    },
                    fontFamily: {
                        sans: ['Nunito', 'Plus Jakarta Sans', 'sans-serif'],
                        display: ['Outfit', 'Nunito', 'sans-serif'],
                        mono: ['JetBrains Mono', 'monospace'],
                    },
                    boxShadow: {
                        'fun': '0 4px 0 0 #1B2456',
                        'fun-lg': '0 6px 0 0 #1B2456',
                        'fun-sm': '0 2px 0 0 #1B2456',
                        'fun-active': '0 1px 0 0 #1B2456',
                    }
                }
            }
        }
    </script>
    <!-- Google Fonts: Nunito & Outfit -->
    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
    <link href="https://fonts.googleapis.com/css2?family=Nunito:wght@400;600;700;800;900&family=Outfit:wght@600;700;800&family=JetBrains+Mono:wght@500;700&display=swap" rel="stylesheet">
    <!-- Lucide Icons -->
    <script src="https://unpkg.com/lucide@latest"></script>
    <style>
        body {
            background-color: #DDE9F8;
            color: #1B2456;
            font-family: 'Nunito', sans-serif;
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
        /* Smooth transitions */
        .accordion-content {
            transition: max-height 0.3s ease-in-out, opacity 0.3s ease-in-out;
        }
    </style>
</head>
<body class="min-h-screen py-6 px-3 sm:px-6 lg:px-8 flex flex-col items-center">

    <!-- Main Outer Container with Navy Border (Matching Reference Frame) -->
    <div class="max-w-6xl w-full bg-white rounded-[28px] border-[3.5px] border-navydark shadow-fun-lg p-5 sm:p-8 flex flex-col space-y-6">

        <!-- Top Header Navigation -->
        <header class="flex flex-col sm:flex-row items-center justify-between pb-5 border-b-[2.5px] border-navydark/20 gap-4">
            
            <!-- Brand / Logo Area -->
            <div class="flex items-center space-x-3.5">
                <div class="w-12 h-12 rounded-2xl bg-butter border-[2.5px] border-navydark flex items-center justify-center shadow-fun-sm rotate-[-3deg]">
                    <span class="text-2xl">🚀</span>
                </div>
                <div>
                    <h1 class="text-xl sm:text-2xl font-black text-navydark heading-font tracking-tight">
                        PENSUM HOME SCHOOL
                    </h1>
                    <p class="text-xs font-bold text-navydark/70">Bachillerato en Computación • 40 min diarios • 0 tareas</p>
                </div>
            </div>

            <!-- Grade Toggle Buttons (Pastel Pill Style) -->
            <div class="flex items-center gap-2.5 p-1.5 rounded-2xl bg-skybg/60 border-[2.5px] border-navydark">
                <button id="btn-grade-4" onclick="setGrade(4)" class="px-5 py-2 rounded-xl text-xs sm:text-sm font-extrabold border-[2px] border-navydark bg-coral text-navydark shadow-fun-sm transition-all transform active:translate-y-0.5 active:shadow-fun-active">
                    4to Grado: Web & 3D
                </button>
                <button id="btn-grade-5" onclick="setGrade(5)" class="px-5 py-2 rounded-xl text-xs sm:text-sm font-extrabold border-[2px] border-transparent text-navydark/70 hover:text-navydark transition-all">
                    5to Grado: Firebase & IA
                </button>
            </div>

            <!-- Info Badge -->
            <div class="hidden lg:flex items-center gap-3 text-xs font-bold font-mono">
                <span class="px-3 py-1.5 rounded-xl bg-butter border-[2px] border-navydark shadow-fun-sm">
                    ⏰ 7:00 - 7:40 AM
                </span>
                <span class="px-3 py-1.5 rounded-xl bg-mint border-[2px] border-navydark shadow-fun-sm">
                    ✨ Vibe Coding
                </span>
            </div>
        </header>

        <!-- Main Heading Banner -->
        <div class="text-center py-2 space-y-2">
            <span id="grade-badge" class="inline-block px-4 py-1 rounded-full text-xs font-black tracking-wider uppercase bg-butter border-[2px] border-navydark shadow-fun-sm">
                CUARTO GRADO DE BACHILLERATO
            </span>
            <h2 id="grade-title" class="text-2xl sm:text-4xl font-black text-navydark heading-font">
                ¡Hola! ¿Listos para crear software y mundos 3D?
            </h2>
            <p id="grade-desc" class="text-xs sm:text-sm text-navydark/70 max-w-2xl mx-auto font-bold">
                Haz clic en cualquier módulo horizontal para explorar sus 4 lecciones semanales en listas colapsables.
            </p>
        </div>

        <!-- 1. HORIZONTAL MODULE BOXES (CUADROS EN HORIZONTAL) -->
        <div class="space-y-2">
            <div class="flex items-center justify-between px-1">
                <span class="text-xs font-black text-navydark uppercase tracking-wider flex items-center gap-1.5">
                    <i data-lucide="layout-grid" class="w-4 h-4 text-coral"></i>
                    <span>Módulos del Año (9 Meses)</span>
                </span>
                <span class="text-[11px] font-bold text-navydark/60 font-mono">
                    ← Desliza en horizontal para ver los 9 →
                </span>
            </div>

            <!-- Scrollable Horizontal Row -->
            <div id="horizontal-modules-bar" class="flex gap-3.5 overflow-x-auto pb-3 pt-1 px-1 no-scrollbar scroll-smooth">
                <!-- Dynamically populated horizontal cards -->
            </div>
        </div>

        <!-- 2. SELECTED MODULE DETAILS & ACCORDION LESSONS LIST -->
        <div id="module-detail-panel" class="bg-skybg/40 border-[2.5px] border-navydark rounded-2xl p-4 sm:p-6 space-y-5">
            
            <!-- Module Active Banner -->
            <div class="flex flex-col sm:flex-row items-start sm:items-center justify-between gap-3 bg-white p-4 rounded-xl border-[2px] border-navydark shadow-fun-sm">
                <div>
                    <div class="flex items-center gap-2">
                        <span id="active-mod-num" class="px-2.5 py-0.5 rounded-lg bg-coral text-navydark font-black text-xs border-[1.5px] border-navydark font-mono">Módulo 1</span>
                        <span id="active-mod-tag" class="text-xs font-bold text-navydark/70 font-mono">Mes 1 • 4 Semanas</span>
                    </div>
                    <h3 id="active-mod-title" class="text-lg sm:text-xl font-black text-navydark heading-font mt-1">Título del Módulo</h3>
                    <p id="active-mod-tagline" class="text-xs text-navydark/80 font-bold mt-0.5">Descripción breve del módulo</p>
                </div>

                <div class="bg-butter p-3 rounded-xl border-[2px] border-navydark shadow-fun-sm max-w-sm w-full sm:w-auto shrink-0 text-left">
                    <span class="text-[10px] font-black uppercase tracking-wider text-navydark block">🏆 Proyecto de Fin de Mes:</span>
                    <span id="active-mod-project" class="text-xs font-extrabold text-navydark block leading-tight">Nombre del Proyecto</span>
                </div>
            </div>

            <!-- COLLAPSIBLE LESSONS LIST (LISTAS COLAPSADAS) -->
            <div class="space-y-2.5">
                <div class="flex items-center justify-between px-1">
                    <h4 class="text-xs font-black uppercase tracking-wider text-navydark flex items-center gap-1.5">
                        <i data-lucide="list-collapse" class="w-4 h-4 text-navydark"></i>
                        <span>Las 4 Lecciones del Módulo (Haz clic para abrir cada una)</span>
                    </h4>
                    <span class="text-[11px] font-bold text-navydark/60 font-mono">40 min diarios en vivo</span>
                </div>

                <!-- Lessons Accordion Container -->
                <div id="lessons-accordion-container" class="space-y-3">
                    <!-- Dynamically populated accordion items -->
                </div>
            </div>

        </div>

        <!-- Bottom Footer with Friendly Info -->
        <footer class="pt-3 border-t-[2px] border-navydark/15 flex flex-col sm:flex-row items-center justify-between gap-3 text-xs font-bold text-navydark/70">
            <div class="flex items-center gap-2">
                <span>🎒 Home School 2026</span>
                <span>•</span>
                <span>Lunes a Viernes 7:00 a 7:40 AM</span>
                <span>•</span>
                <span class="text-coral font-black">Cero tareas diarias</span>
            </div>
            <div class="flex items-center gap-3">
                <span class="px-2.5 py-1 rounded-lg bg-mint border-[1.5px] border-navydark text-[11px] font-black">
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

        // Color palettes for modules to alternate in pastel style
        const pastelColors = [
            { bg: 'bg-coral', border: 'border-navydark', tagBg: 'bg-white' },
            { bg: 'bg-butter', border: 'border-navydark', tagBg: 'bg-white' },
            { bg: 'bg-mint', border: 'border-navydark', tagBg: 'bg-white' },
            { bg: 'bg-babyblue', border: 'border-navydark', tagBg: 'bg-white' },
            { bg: 'bg-[#FED7AA]', border: 'border-navydark', tagBg: 'bg-white' }, // peach
            { bg: 'bg-[#DDD6FE]', border: 'border-navydark', tagBg: 'bg-white' }, // lavender
            { bg: 'bg-[#FBCFE8]', border: 'border-navydark', tagBg: 'bg-white' }, // pink
            { bg: 'bg-[#BAE6FD]', border: 'border-navydark', tagBg: 'bg-white' }, // sky
            { bg: 'bg-mint', border: 'border-navydark', tagBg: 'bg-white' },
        ];

        function setGrade(grade) {
            currentGrade = grade;
            selectedModuleIndex = 0;
            openLessonIndex = 0;

            const btn4 = document.getElementById('btn-grade-4');
            const btn5 = document.getElementById('btn-grade-5');
            const badge = document.getElementById('grade-badge');
            const title = document.getElementById('grade-title');
            const desc = document.getElementById('grade-desc');

            if (grade === 4) {
                btn4.className = "px-5 py-2 rounded-xl text-xs sm:text-sm font-extrabold border-[2px] border-navydark bg-coral text-navydark shadow-fun-sm transition-all transform active:translate-y-0.5 active:shadow-fun-active";
                btn5.className = "px-5 py-2 rounded-xl text-xs sm:text-sm font-extrabold border-[2px] border-transparent text-navydark/70 hover:text-navydark transition-all";
                badge.innerText = "CUARTO GRADO DE BACHILLERATO";
                badge.className = "inline-block px-4 py-1 rounded-full text-xs font-black tracking-wider uppercase bg-butter border-[2px] border-navydark shadow-fun-sm";
                title.innerText = "¡Hola! ¿Listos para crear software y mundos 3D?";
                desc.innerText = "Haz clic en cualquier módulo horizontal para explorar sus 4 lecciones semanales en listas colapsables.";
            } else {
                btn5.className = "px-5 py-2 rounded-xl text-xs sm:text-sm font-extrabold border-[2px] border-navydark bg-babyblue text-navydark shadow-fun-sm transition-all transform active:translate-y-0.5 active:shadow-fun-active";
                btn4.className = "px-5 py-2 rounded-xl text-xs sm:text-sm font-extrabold border-[2px] border-transparent text-navydark/70 hover:text-navydark transition-all";
                badge.innerText = "QUINTO GRADO DE BACHILLERATO";
                badge.className = "inline-block px-4 py-1 rounded-full text-xs font-black tracking-wider uppercase bg-mint border-[2px] border-navydark shadow-fun-sm";
                title.innerText = "¡Hola! ¿Listos para crear con Firebase y Agentes de IA?";
                desc.innerText = "Haz clic en cualquier módulo horizontal para explorar sus 4 lecciones semanales en listas colapsables.";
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
                    <div onclick="selectModule(${idx})" class="cursor-pointer shrink-0 w-52 sm:w-60 p-4 rounded-2xl border-[2.5px] border-navydark transition-all transform ${isSelected ? `${pastel.bg} shadow-fun scale-[1.02] translate-y-[-2px]` : 'bg-white hover:bg-skybg/40 shadow-sm'} flex flex-col justify-between">
                        <div>
                            <div class="flex items-center justify-between mb-2">
                                <span class="px-2 py-0.5 rounded-lg text-xs font-black border-[1.5px] border-navydark ${isSelected ? 'bg-white' : pastel.bg} font-mono">
                                    Módulo ${m.mes}
                                </span>
                                <span class="text-[10px] font-bold text-navydark/60 font-mono">Mes ${m.mes}</span>
                            </div>
                            <h4 class="text-sm font-black text-navydark heading-font leading-snug line-clamp-2">${m.titulo}</h4>
                        </div>

                        <div class="mt-3 pt-2 border-t-[1.5px] border-navydark/20 flex items-center justify-between text-[11px] font-bold text-navydark/70">
                            <span>4 Lecciones</span>
                            <span class="text-xs font-black ${isSelected ? 'text-navydark' : 'text-navydark/50'}">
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
                    <div class="bg-white rounded-xl border-[2px] border-navydark shadow-fun-sm overflow-hidden transition-all">
                        
                        <!-- Collapsible Header (Click to Open/Close) -->
                        <div onclick="toggleLesson(${wIdx})" class="p-3.5 sm:p-4 cursor-pointer flex items-center justify-between hover:bg-skybg/30 transition select-none">
                            <div class="flex items-center gap-3">
                                <span class="w-8 h-8 rounded-lg bg-butter border-[1.5px] border-navydark flex items-center justify-center font-mono font-black text-xs text-navydark shrink-0">
                                    S${w.semana}
                                </span>
                                <div>
                                    <span class="text-[10px] font-black uppercase text-navydark/60 font-mono block">Lección ${w.semana} • 40 Minutos Diarios</span>
                                    <h5 class="text-sm sm:text-base font-black text-navydark heading-font">${w.titulo}</h5>
                                </div>
                            </div>

                            <div class="flex items-center gap-2 shrink-0">
                                <span class="hidden sm:inline-block text-[11px] font-bold text-navydark/60">
                                    ${isOpen ? 'Cerrar detalle' : 'Ver detalle'}
                                </span>
                                <div class="w-7 h-7 rounded-lg bg-skybg border-[1.5px] border-navydark flex items-center justify-center font-bold text-navydark text-sm">
                                    ${isOpen ? '−' : '+'}
                                </div>
                            </div>
                        </div>

                        <!-- Collapsed Content Body (Shows when open) -->
                        ${isOpen ? `
                            <div class="p-4 sm:p-5 border-t-[2px] border-navydark/20 bg-skybg/20 space-y-3.5 animate-in fade-in duration-200">
                                
                                <div class="grid grid-cols-1 md:grid-cols-2 gap-3 text-xs">
                                    
                                    <!-- Pillar 1: Componente a Aprender -->
                                    <div class="p-3 rounded-xl bg-white border-[1.5px] border-navydark space-y-1 shadow-sm">
                                        <div class="flex items-center gap-1.5 font-black text-navydark text-[11px] uppercase tracking-wide">
                                            <span class="w-2 h-2 rounded-full bg-coral"></span>
                                            <span>Componente a Aprender:</span>
                                        </div>
                                        <p class="text-navydark/80 font-bold leading-relaxed">${w.componente}</p>
                                    </div>

                                    <!-- Pillar 2: Metodología (40 min) -->
                                    <div class="p-3 rounded-xl bg-white border-[1.5px] border-navydark space-y-1 shadow-sm">
                                        <div class="flex items-center gap-1.5 font-black text-navydark text-[11px] uppercase tracking-wide">
                                            <span class="w-2 h-2 rounded-full bg-butter"></span>
                                            <span>Metodología (40 Minutos):</span>
                                        </div>
                                        <p class="text-navydark/80 font-bold leading-relaxed">${w.metodologia}</p>
                                    </div>

                                    <!-- Pillar 3: Habilidad Adquirida -->
                                    <div class="p-3 rounded-xl bg-white border-[1.5px] border-navydark space-y-1 shadow-sm">
                                        <div class="flex items-center gap-1.5 font-black text-navydark text-[11px] uppercase tracking-wide">
                                            <span class="w-2 h-2 rounded-full bg-mint"></span>
                                            <span>Habilidad que Queda en el Estudiante:</span>
                                        </div>
                                        <p class="text-navydark/80 font-bold leading-relaxed">${w.habilidad}</p>
                                    </div>

                                    <!-- Pillar 4: Justificación de Valor -->
                                    <div class="p-3 rounded-xl bg-white border-[1.5px] border-navydark space-y-1 shadow-sm">
                                        <div class="flex items-center gap-1.5 font-black text-navydark text-[11px] uppercase tracking-wide">
                                            <span class="w-2 h-2 rounded-full bg-babyblue"></span>
                                            <span>Justificación de ese Conocimiento:</span>
                                        </div>
                                        <p class="text-navydark/80 font-bold leading-relaxed">${w.justificacion}</p>
                                    </div>

                                </div>

                                <div class="p-2.5 rounded-lg bg-mint/50 border-[1.5px] border-navydark flex items-center justify-between text-xs font-bold text-navydark">
                                    <span class="flex items-center gap-1.5">
                                        <span>📅 Avance Semanal:</span>
                                        <span class="font-normal text-navydark/80">Se califica el viernes en los últimos 10 min de clase.</span>
                                    </span>
                                    <span class="font-black px-2 py-0.5 rounded bg-white border border-navydark text-[10px]">Cero Tareas</span>
                                </div>

                            </div>
                        ` : ''}

                    </div>
                `;
            }).join('');

            lucide.createIcons();
        }

        // Initialize on load
        document.addEventListener('DOMContentLoaded', () => {
            renderHorizontalModules();
            renderActiveModule();
        });
    </script>
</body>
</html>
"""

with open("index.html", "w", encoding="utf-8") as f:
    f.write(html_template)

print("Pastel interactive website generated successfully in index.html!")
