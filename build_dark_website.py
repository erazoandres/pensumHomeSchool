# -*- coding: utf-8 -*-
"""
Script to generate the Dark High-Contrast Pensum Website.
Avoids white or white-derivative backgrounds on all elements.
Maintains horizontal module layout and collapsible lesson accordions.
Maximizes readability, elegance, and visual clarity.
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
                        darkbg: '#070A13',
                        panelbg: '#0E1526',
                        cardbg: '#131C31',
                        cardhover: '#18243E',
                        detailbg: '#0B1220',
                        accentcyan: '#38BDF8',
                        accentindigo: '#6366F1',
                        accentamber: '#F59E0B',
                        accentemerald: '#10B981',
                        accentpurple: '#A855F7',
                        bordercolor: '#1E2D4A',
                        borderlight: '#283B60',
                    },
                    fontFamily: {
                        sans: ['Plus Jakarta Sans', 'Inter', 'sans-serif'],
                        display: ['Outfit', 'Space Grotesk', 'sans-serif'],
                        mono: ['JetBrains Mono', 'monospace'],
                    }
                }
            }
        }
    </script>
    <!-- Google Fonts -->
    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
    <link href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&family=Outfit:wght@600;700;800;900&family=JetBrains+Mono:wght@500;700&display=swap" rel="stylesheet">
    <!-- Lucide Icons -->
    <script src="https://unpkg.com/lucide@latest"></script>
    <style>
        body {
            background-color: #070A13;
            background-image: 
                radial-gradient(at 10% 20%, rgba(56, 189, 248, 0.06) 0px, transparent 50%),
                radial-gradient(at 90% 80%, rgba(99, 102, 241, 0.06) 0px, transparent 50%),
                radial-gradient(rgba(255, 255, 255, 0.05) 1px, transparent 1px);
            background-size: 100% 100%, 100% 100%, 28px 28px;
            color: #E2E8F0;
            font-family: 'Plus Jakarta Sans', sans-serif;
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
            background: #0A0F1C;
        }
        ::-webkit-scrollbar-thumb {
            background: #1E2D4A;
            border-radius: 4px;
        }
        ::-webkit-scrollbar-thumb:hover {
            background: #2D4166;
        }
        /* Active card glow animation */
        .active-module-glow {
            box-shadow: 0 0 0 2px #38BDF8, 0 8px 24px -4px rgba(56, 189, 248, 0.35);
        }
    </style>
</head>
<body class="min-h-screen py-6 px-3 sm:px-6 lg:px-8 flex flex-col items-center">

    <!-- Main Outer Container (No white, rich midnight slate frame) -->
    <div class="max-w-6xl w-full bg-panelbg rounded-2xl sm:rounded-3xl border border-bordercolor shadow-2xl p-4 sm:p-7 flex flex-col space-y-6">

        <!-- Top Header Navigation -->
        <header class="flex flex-col sm:flex-row items-center justify-between pb-5 border-b border-bordercolor gap-4">
            
            <!-- Brand / Logo Area -->
            <div class="flex items-center space-x-3.5">
                <div class="w-11 h-11 rounded-xl bg-gradient-to-br from-indigo-500/20 to-cyan-500/20 border border-cyan-500/40 flex items-center justify-center shadow-lg shadow-cyan-500/10">
                    <span class="text-2xl">🚀</span>
                </div>
                <div>
                    <div class="flex items-center gap-2">
                        <h1 class="text-lg sm:text-2xl font-black text-white heading-font tracking-tight">
                            PENSUM HOME SCHOOL
                        </h1>
                        <span class="px-2 py-0.5 rounded-full text-[10px] font-mono font-bold bg-cyan-500/15 border border-cyan-500/30 text-cyan-300">
                            2026
                        </span>
                    </div>
                    <p class="text-xs font-medium text-slate-400 mt-0.5">
                        Bachillerato en Computación • <span class="text-cyan-300 font-semibold">40 min diarios en vivo</span> • <span class="text-amber-300 font-semibold">Cero tareas diarias</span>
                    </p>
                </div>
            </div>

            <!-- Grade Toggle Buttons (Dark Segmented Control) -->
            <div class="flex items-center gap-1.5 p-1.5 rounded-xl bg-darkbg border border-bordercolor">
                <button id="btn-grade-4" onclick="setGrade(4)" class="px-4 py-2 rounded-lg text-xs sm:text-sm font-bold border border-cyan-500/40 bg-gradient-to-r from-blue-600 to-indigo-600 text-white shadow-md shadow-blue-500/20 transition-all">
                    4to Grado: Web & 3D
                </button>
                <button id="btn-grade-5" onclick="setGrade(5)" class="px-4 py-2 rounded-lg text-xs sm:text-sm font-semibold border border-transparent text-slate-400 hover:text-white transition-all">
                    5to Grado: Firebase & IA
                </button>
            </div>
        </header>

        <!-- Main Heading Banner -->
        <div class="flex flex-col sm:flex-row items-center justify-between gap-3 bg-cardbg/80 border border-bordercolor rounded-xl px-4 py-3">
            <div class="flex items-center gap-3">
                <span id="grade-badge" class="px-3 py-1 rounded-lg text-xs font-black tracking-wider uppercase bg-cyan-500/15 border border-cyan-500/40 text-cyan-300 font-mono">
                    CUARTO GRADO DE BACHILLERATO
                </span>
                <span class="text-xs text-slate-300 font-medium hidden md:inline">
                    Enfoque práctico de ingeniería visual y desarrollo de proyectos reales
                </span>
            </div>
            
            <div class="flex items-center gap-2 text-xs font-mono text-slate-400">
                <i data-lucide="clock" class="w-3.5 h-3.5 text-cyan-400"></i>
                <span>7:00 a 7:40 AM (L-V)</span>
            </div>
        </div>

        <!-- 1. HORIZONTAL MODULE BOXES (CUADROS EN HORIZONTAL) -->
        <div class="space-y-2.5">
            <div class="flex items-center justify-between px-1">
                <div class="flex items-center gap-2">
                    <span class="w-2 h-2 rounded-full bg-cyan-400 animate-pulse"></span>
                    <span class="text-xs font-bold text-slate-200 uppercase tracking-wider font-mono">
                        Módulos del Año (9 Meses)
                    </span>
                    <span class="text-[11px] text-slate-400 font-mono hidden sm:inline">• Haz clic para explorar</span>
                </div>
                
                <!-- Scroll Controls & Hint -->
                <div class="flex items-center gap-2">
                    <button onclick="scrollModules(-1)" title="Módulo anterior" class="w-7 h-7 rounded-lg bg-cardbg border border-bordercolor text-slate-300 hover:text-white hover:border-cyan-500/50 flex items-center justify-center transition">
                        <i data-lucide="chevron-left" class="w-4 h-4"></i>
                    </button>
                    <button onclick="scrollModules(1)" title="Módulo siguiente" class="w-7 h-7 rounded-lg bg-cardbg border border-bordercolor text-slate-300 hover:text-white hover:border-cyan-500/50 flex items-center justify-center transition">
                        <i data-lucide="chevron-right" class="w-4 h-4"></i>
                    </button>
                    <span class="text-[11px] font-mono text-slate-400 hidden sm:inline ml-1">
                        ← Desliza horizontalmente →
                    </span>
                </div>
            </div>

            <!-- Scrollable Horizontal Row -->
            <div id="horizontal-modules-bar" class="flex gap-3 overflow-x-auto pb-3 pt-1 px-1 no-scrollbar scroll-smooth">
                <!-- Dynamically populated horizontal cards -->
            </div>
        </div>

        <!-- 2. SELECTED MODULE DETAILS & ACCORDION LESSONS LIST -->
        <div id="module-detail-panel" class="bg-detailbg border border-bordercolor rounded-2xl p-4 sm:p-5 space-y-4">
            
            <!-- Module Active Banner (Elevated dark card with crisp hierarchy) -->
            <div class="flex flex-col lg:flex-row items-start lg:items-center justify-between gap-4 bg-cardbg border border-borderlight p-4 rounded-xl shadow-lg">
                <div class="space-y-1.5 flex-1">
                    <div class="flex items-center gap-2 flex-wrap">
                        <span id="active-mod-num" class="px-2.5 py-0.5 rounded-md bg-gradient-to-r from-cyan-600 to-blue-600 text-white font-mono font-black text-xs shadow-sm">
                            Módulo 1
                        </span>
                        <span id="active-mod-tag" class="px-2.5 py-0.5 rounded-md bg-indigo-500/15 border border-indigo-500/30 text-indigo-300 font-mono text-xs font-semibold">
                            Mes 1 • 4 Semanas de Clase
                        </span>
                    </div>
                    <h3 id="active-mod-title" class="text-base sm:text-xl font-extrabold text-white heading-font tracking-tight">
                        Título del Módulo
                    </h3>
                    <p id="active-mod-tagline" class="text-xs text-slate-300 font-medium leading-relaxed">
                        Descripción breve del módulo
                    </p>
                </div>

                <!-- Monthly Project Badge (Amber High Contrast Card) -->
                <div class="bg-gradient-to-br from-[#23180D] to-[#171007] border border-amber-500/50 p-3.5 rounded-xl shadow-lg max-w-md w-full lg:w-auto shrink-0 text-left">
                    <div class="flex items-center gap-1.5 mb-1">
                        <span class="text-amber-400 text-xs">🏆</span>
                        <span class="text-[10px] font-black uppercase tracking-wider text-amber-400 font-mono">
                            Proyecto de Fin de Mes
                        </span>
                    </div>
                    <span id="active-mod-project" class="text-xs sm:text-sm font-bold text-amber-100 block leading-snug">
                        Nombre del Proyecto
                    </span>
                </div>
            </div>

            <!-- COLLAPSIBLE LESSONS LIST (LISTAS COLAPSADAS) -->
            <div class="space-y-3">
                <div class="flex items-center justify-between px-1">
                    <h4 class="text-xs font-bold uppercase tracking-wider text-slate-300 flex items-center gap-2 font-mono">
                        <i data-lucide="layers" class="w-4 h-4 text-cyan-400"></i>
                        <span>Las 4 Lecciones Semanales (Haz clic para ver detalles)</span>
                    </h4>
                    <span class="text-[11px] font-mono text-slate-400">40 min diarios en vivo</span>
                </div>

                <!-- Lessons Accordion Container -->
                <div id="lessons-accordion-container" class="space-y-3">
                    <!-- Dynamically populated accordion items -->
                </div>
            </div>

        </div>

        <!-- Bottom Footer with Friendly Info -->
        <footer class="pt-4 border-t border-bordercolor flex flex-col sm:flex-row items-center justify-between gap-3 text-xs text-slate-400">
            <div class="flex items-center gap-2 flex-wrap justify-center sm:justify-start">
                <span class="font-semibold text-slate-300">🎒 Bachillerato Home School 2026</span>
                <span class="text-slate-600">•</span>
                <span>Lunes a Viernes 7:00 a 7:40 AM</span>
                <span class="text-slate-600">•</span>
                <span class="text-emerald-400 font-bold">Cero tareas diarias</span>
            </div>
            <div class="flex items-center gap-3">
                <span class="px-3 py-1 rounded-lg bg-emerald-500/15 border border-emerald-500/30 text-emerald-300 text-[11px] font-bold">
                    ✓ Grabación + Guía de 1 pág si faltas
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

        // Module theme colors (Dark luminous badges and accents, avoiding any white)
        const moduleAccents = [
            { border: 'border-blue-500/40', badge: 'bg-blue-500/20 text-blue-300 border-blue-500/40', activeGlow: '0 0 0 2px #38BDF8, 0 8px 24px -4px rgba(56, 189, 248, 0.35)' },
            { border: 'border-emerald-500/40', badge: 'bg-emerald-500/20 text-emerald-300 border-emerald-500/40', activeGlow: '0 0 0 2px #34D399, 0 8px 24px -4px rgba(52, 211, 153, 0.35)' },
            { border: 'border-indigo-500/40', badge: 'bg-indigo-500/20 text-indigo-300 border-indigo-500/40', activeGlow: '0 0 0 2px #818CF8, 0 8px 24px -4px rgba(129, 140, 248, 0.35)' },
            { border: 'border-amber-500/40', badge: 'bg-amber-500/20 text-amber-300 border-amber-500/40', activeGlow: '0 0 0 2px #FBBF24, 0 8px 24px -4px rgba(251, 191, 36, 0.35)' },
            { border: 'border-purple-500/40', badge: 'bg-purple-500/20 text-purple-300 border-purple-500/40', activeGlow: '0 0 0 2px #C084FC, 0 8px 24px -4px rgba(192, 132, 252, 0.35)' },
            { border: 'border-cyan-500/40', badge: 'bg-cyan-500/20 text-cyan-300 border-cyan-500/40', activeGlow: '0 0 0 2px #22D3EE, 0 8px 24px -4px rgba(34, 211, 238, 0.35)' },
            { border: 'border-rose-500/40', badge: 'bg-rose-500/20 text-rose-300 border-rose-500/40', activeGlow: '0 0 0 2px #FB7185, 0 8px 24px -4px rgba(251, 113, 133, 0.35)' },
            { border: 'border-teal-500/40', badge: 'bg-teal-500/20 text-teal-300 border-teal-500/40', activeGlow: '0 0 0 2px #2DD4BF, 0 8px 24px -4px rgba(45, 212, 191, 0.35)' },
            { border: 'border-violet-500/40', badge: 'bg-violet-500/20 text-violet-300 border-violet-500/40', activeGlow: '0 0 0 2px #A78BFA, 0 8px 24px -4px rgba(167, 139, 250, 0.35)' },
        ];

        function setGrade(grade) {
            currentGrade = grade;
            selectedModuleIndex = 0;
            openLessonIndex = 0;

            const btn4 = document.getElementById('btn-grade-4');
            const btn5 = document.getElementById('btn-grade-5');
            const badge = document.getElementById('grade-badge');

            if (grade === 4) {
                btn4.className = "px-4 py-2 rounded-lg text-xs sm:text-sm font-bold border border-cyan-500/40 bg-gradient-to-r from-blue-600 to-indigo-600 text-white shadow-md shadow-blue-500/20 transition-all";
                btn5.className = "px-4 py-2 rounded-lg text-xs sm:text-sm font-semibold border border-transparent text-slate-400 hover:text-white transition-all";
                badge.innerText = "CUARTO GRADO DE BACHILLERATO";
                badge.className = "px-3 py-1 rounded-lg text-xs font-black tracking-wider uppercase bg-cyan-500/15 border border-cyan-500/40 text-cyan-300 font-mono";
            } else {
                btn5.className = "px-4 py-2 rounded-lg text-xs sm:text-sm font-bold border border-emerald-500/40 bg-gradient-to-r from-emerald-600 to-teal-600 text-white shadow-md shadow-emerald-500/20 transition-all";
                btn4.className = "px-4 py-2 rounded-lg text-xs sm:text-sm font-semibold border border-transparent text-slate-400 hover:text-white transition-all";
                badge.innerText = "QUINTO GRADO DE BACHILLERATO";
                badge.className = "px-3 py-1 rounded-lg text-xs font-black tracking-wider uppercase bg-emerald-500/15 border border-emerald-500/40 text-emerald-300 font-mono";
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

        function scrollModules(direction) {
            const bar = document.getElementById('horizontal-modules-bar');
            if (bar) {
                bar.scrollBy({ left: direction * 280, behavior: 'smooth' });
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
                const accent = moduleAccents[idx % moduleAccents.length];
                
                return `
                    <div onclick="selectModule(${idx})" 
                         style="${isSelected ? `box-shadow: ${accent.activeGlow};` : ''}"
                         class="cursor-pointer shrink-0 w-60 sm:w-64 p-4 rounded-xl border transition-all duration-200 transform ${
                            isSelected 
                            ? `bg-gradient-to-b from-[#1C2C4E] to-[#121B30] border-cyan-400 scale-[1.02] translate-y-[-2px]` 
                            : `bg-cardbg border-bordercolor hover:border-borderlight hover:bg-cardhover shadow-sm`
                         } flex flex-col justify-between">
                        <div>
                            <div class="flex items-center justify-between mb-2.5">
                                <span class="px-2 py-0.5 rounded text-xs font-black border font-mono ${accent.badge}">
                                    Módulo ${m.mes}
                                </span>
                                <span class="text-[11px] font-mono text-slate-400 font-semibold">Mes ${m.mes}</span>
                            </div>
                            <h4 class="text-sm font-bold text-white heading-font leading-snug line-clamp-2">${m.titulo}</h4>
                        </div>

                        <div class="mt-3.5 pt-2.5 border-t border-bordercolor/80 flex items-center justify-between text-[11px] font-semibold text-slate-400">
                            <span class="flex items-center gap-1.5">
                                <span class="w-1.5 h-1.5 rounded-full ${isSelected ? 'bg-cyan-400' : 'bg-slate-500'}"></span>
                                4 Lecciones
                            </span>
                            <span class="font-mono font-bold ${isSelected ? 'text-cyan-300' : 'text-slate-400'}">
                                ${isSelected ? '● Seleccionado' : 'Ver detalle →'}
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
                    <div class="bg-cardbg rounded-xl border border-bordercolor overflow-hidden transition-all shadow-sm">
                        
                        <!-- Collapsible Header (Click to Open/Close) -->
                        <div onclick="toggleLesson(${wIdx})" class="p-3.5 sm:p-4 cursor-pointer flex items-center justify-between hover:bg-cardhover transition select-none">
                            <div class="flex items-center gap-3">
                                <span class="w-8 h-8 rounded-lg bg-indigo-500/20 border border-indigo-500/40 flex items-center justify-center font-mono font-black text-xs text-indigo-300 shrink-0">
                                    S${w.semana}
                                </span>
                                <div>
                                    <span class="text-[10px] font-mono font-bold uppercase text-slate-400 block tracking-wide">
                                        Semana ${w.semana} • 40 Minutos Diarios en Vivo
                                    </span>
                                    <h5 class="text-sm sm:text-base font-bold text-white heading-font">${w.titulo}</h5>
                                </div>
                            </div>

                            <div class="flex items-center gap-2.5 shrink-0">
                                <span class="hidden sm:inline-block text-[11px] font-mono font-semibold text-slate-400">
                                    ${isOpen ? 'Ocultar detalles' : 'Ver desglose'}
                                </span>
                                <div class="w-7 h-7 rounded-lg bg-darkbg border border-bordercolor flex items-center justify-center font-bold text-cyan-400 text-sm">
                                    ${isOpen ? '−' : '+'}
                                </div>
                            </div>
                        </div>

                        <!-- Collapsed Content Body (Shows when open) -->
                        ${isOpen ? `
                            <div class="p-3 sm:p-4 border-t border-bordercolor bg-darkbg/90 space-y-3">
                                
                                <div class="grid grid-cols-1 md:grid-cols-2 gap-3 text-xs">
                                    
                                    <!-- Pillar 1: Componente Temático (Deep Blue Tinted Surface) -->
                                    <div class="p-3.5 rounded-xl bg-[#0B1528] border border-blue-500/30 space-y-1.5 shadow-sm">
                                        <div class="flex items-center gap-2 font-mono font-bold text-blue-300 text-[11px] uppercase tracking-wide">
                                            <span class="w-2 h-2 rounded-full bg-blue-400"></span>
                                            <span>Contenido & Componente Temático:</span>
                                        </div>
                                        <p class="text-slate-200 font-medium leading-relaxed">${w.componente}</p>
                                    </div>

                                    <!-- Pillar 2: Metodología Práctica (Deep Purple Tinted Surface) -->
                                    <div class="p-3.5 rounded-xl bg-[#170E28] border border-purple-500/30 space-y-1.5 shadow-sm">
                                        <div class="flex items-center gap-2 font-mono font-bold text-purple-300 text-[11px] uppercase tracking-wide">
                                            <span class="w-2 h-2 rounded-full bg-purple-400"></span>
                                            <span>Metodología en Clase (40 Minutos):</span>
                                        </div>
                                        <p class="text-slate-200 font-medium leading-relaxed">${w.metodologia}</p>
                                    </div>

                                    <!-- Pillar 3: Habilidad Adquirida (Deep Emerald Tinted Surface) -->
                                    <div class="p-3.5 rounded-xl bg-[#0B1E19] border border-emerald-500/30 space-y-1.5 shadow-sm">
                                        <div class="flex items-center gap-2 font-mono font-bold text-emerald-300 text-[11px] uppercase tracking-wide">
                                            <span class="w-2 h-2 rounded-full bg-emerald-400"></span>
                                            <span>Habilidad que Queda en el Estudiante:</span>
                                        </div>
                                        <p class="text-slate-200 font-medium leading-relaxed">${w.habilidad}</p>
                                    </div>

                                    <!-- Pillar 4: Justificación de Valor (Deep Amber Tinted Surface) -->
                                    <div class="p-3.5 rounded-xl bg-[#20160B] border border-amber-500/30 space-y-1.5 shadow-sm">
                                        <div class="flex items-center gap-2 font-mono font-bold text-amber-300 text-[11px] uppercase tracking-wide">
                                            <span class="w-2 h-2 rounded-full bg-amber-400"></span>
                                            <span>Justificación de ese Conocimiento:</span>
                                        </div>
                                        <p class="text-slate-200 font-medium leading-relaxed">${w.justificacion}</p>
                                    </div>

                                </div>

                                <!-- Evaluation Footer Banner (Teal / Cyan High Contrast) -->
                                <div class="p-3 rounded-lg bg-gradient-to-r from-[#0C1E26] to-[#0A1620] border border-cyan-500/30 flex flex-col sm:flex-row items-start sm:items-center justify-between gap-2 text-xs text-slate-300">
                                    <span class="flex items-center gap-2">
                                        <span class="text-cyan-400 font-bold">📅 Avance Semanal:</span>
                                        <span class="text-slate-300">Se evalúa el viernes en los últimos 10 min de la clase en vivo.</span>
                                    </span>
                                    <span class="font-mono font-bold px-2.5 py-0.5 rounded bg-emerald-500/20 border border-emerald-400/40 text-emerald-300 text-[11px] shrink-0">
                                        ✓ Cero Tareas Diarias
                                    </span>
                                </div>

                            </div>
                        ` : ''}

                    </div>
                `;
            }).join('');

            lucide.createIcons();
        }

        // Auto-scroll when hovering over the first or last visible module card
        function setupEdgeScrolling() {
            const bar = document.getElementById('horizontal-modules-bar');
            if (!bar) return;

            let scrollDirection = 0; // -1: scroll left, 1: scroll right, 0: idle
            let scrollSpeed = 0;
            let animId = null;

            function step() {
                if (scrollDirection !== 0 && scrollSpeed > 0) {
                    const maxScroll = bar.scrollWidth - bar.clientWidth;
                    if (scrollDirection === -1 && bar.scrollLeft <= 0) {
                        scrollDirection = 0;
                    } else if (scrollDirection === 1 && bar.scrollLeft >= maxScroll) {
                        scrollDirection = 0;
                    } else {
                        bar.scrollLeft += scrollDirection * scrollSpeed;
                        animId = requestAnimationFrame(step);
                        return;
                    }
                }
                animId = null;
            }

            bar.addEventListener('mousemove', (e) => {
                const rect = bar.getBoundingClientRect();
                const mouseX = e.clientX;
                const barLeft = rect.left;
                const barRight = rect.right;
                const barWidth = rect.width;

                const edgeZone = Math.min(200, barWidth * 0.3);

                const distFromLeft = mouseX - barLeft;
                const distFromRight = barRight - mouseX;

                if (distFromLeft >= 0 && distFromLeft < edgeZone) {
                    scrollDirection = -1;
                    const intensity = Math.max(0.15, 1 - (distFromLeft / edgeZone));
                    scrollSpeed = intensity * 15;
                    if (!animId) animId = requestAnimationFrame(step);
                } else if (distFromRight >= 0 && distFromRight < edgeZone) {
                    scrollDirection = 1;
                    const intensity = Math.max(0.15, 1 - (distFromRight / edgeZone));
                    scrollSpeed = intensity * 15;
                    if (!animId) animId = requestAnimationFrame(step);
                } else {
                    scrollDirection = 0;
                    scrollSpeed = 0;
                }
            });

            bar.addEventListener('mouseleave', () => {
                scrollDirection = 0;
                scrollSpeed = 0;
                if (animId) {
                    cancelAnimationFrame(animId);
                    animId = null;
                }
            });

            // Smooth mouse wheel horizontal scrolling support
            bar.addEventListener('wheel', (e) => {
                if (Math.abs(e.deltaY) > 0) {
                    e.preventDefault();
                    bar.scrollLeft += e.deltaY * 0.85;
                }
            }, { passive: false });
        }

        // Initialize on load
        document.addEventListener('DOMContentLoaded', () => {
            renderHorizontalModules();
            renderActiveModule();
            setupEdgeScrolling();
        });
    </script>
</body>
</html>
"""

with open("index.html", "w", encoding="utf-8") as f:
    f.write(html_template)

print("Dark high-contrast website generated successfully in index.html!")
