# -*- coding: utf-8 -*-
"""
Script to generate a minimalist, compact, hyper-professional Pensum Website.
Eliminates all 'AI slop' (no neon purple/cyan blobs, no glowing gradients).
Uses refined typography, crisp borders, compact split-view sidebar layout.
"""
import json

# Import the existing curriculum data from build_website.py
import build_website

modules_4to = build_website.modules_4to
modules_5to = build_website.modules_5to

html_template = """<!DOCTYPE html>
<html lang="es" class="dark">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Pensum Académico | Bachillerato en Computación</title>
    <!-- Tailwind CSS CDN -->
    <script src="https://cdn.tailwindcss.com"></script>
    <script>
        tailwind.config = {
            darkMode: 'class',
            theme: {
                extend: {
                    fontFamily: {
                        sans: ['Inter', '-apple-system', 'BlinkMacSystemFont', 'Segoe UI', 'Roboto', 'sans-serif'],
                        mono: ['JetBrains Mono', 'ui-monospace', 'monospace']
                    },
                    colors: {
                        surface: {
                            50: '#f8fafc',
                            100: '#f1f5f9',
                            800: '#1e293b',
                            900: '#0f172a',
                            950: '#090d16'
                        }
                    }
                }
            }
        }
    </script>
    <!-- Google Fonts: Inter -->
    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
    <link href="https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&family=JetBrains+Mono:wght@400;500;600&display=swap" rel="stylesheet">
    <!-- Lucide Icons -->
    <script src="https://unpkg.com/lucide@latest"></script>
    <style>
        body {
            font-family: 'Inter', sans-serif;
            -webkit-font-smoothing: antialiased;
        }
        /* Refined compact scrollbars */
        ::-webkit-scrollbar {
            width: 5px;
            height: 5px;
        }
        ::-webkit-scrollbar-track {
            background: transparent;
        }
        ::-webkit-scrollbar-thumb {
            background: #27272a;
            border-radius: 3px;
        }
        ::-webkit-scrollbar-thumb:hover {
            background: #3f3f46;
        }
    </style>
</head>
<body class="bg-[#0c0e14] text-zinc-200 min-h-screen flex flex-col selection:bg-zinc-800 selection:text-white">

    <!-- Top Navigation Bar -->
    <header class="h-14 border-b border-zinc-800/80 bg-[#0c0e14]/90 backdrop-blur sticky top-0 z-30 px-4 lg:px-6 flex items-center justify-between">
        <div class="flex items-center space-x-3">
            <div class="w-6 h-6 rounded bg-zinc-800 border border-zinc-700 flex items-center justify-center text-xs font-bold text-zinc-300 font-mono">
                P
            </div>
            <div class="flex items-center space-x-2 text-xs">
                <span class="font-semibold text-white tracking-tight">PENSUM HOME SCHOOL</span>
                <span class="text-zinc-600">/</span>
                <span class="text-zinc-400">Bachillerato en Computación</span>
            </div>
        </div>

        <!-- Grade Toggle (Segmented control) -->
        <div class="flex items-center bg-zinc-900 border border-zinc-800 p-0.5 rounded-lg text-xs font-medium">
            <button id="btn-grade-4" onclick="setGrade(4)" class="px-3.5 py-1.5 rounded-md transition text-white bg-zinc-800 font-semibold shadow-sm">
                4to Grado
            </button>
            <button id="btn-grade-5" onclick="setGrade(5)" class="px-3.5 py-1.5 rounded-md transition text-zinc-400 hover:text-white">
                5to Grado
            </button>
        </div>

        <!-- Key specs -->
        <div class="hidden sm:flex items-center space-x-4 text-[11px] text-zinc-400 font-mono">
            <span>7:00 - 7:40 AM (40m)</span>
            <span class="text-zinc-700">•</span>
            <span>9 Meses / 9 Módulos</span>
            <span class="text-zinc-700">•</span>
            <span class="text-zinc-300">0 Tareas Diarias</span>
        </div>
    </header>

    <!-- Main Workspace (Sidebar + Content View) -->
    <div class="flex-1 flex max-w-[1600px] w-full mx-auto overflow-hidden">

        <!-- Left Navigation Sidebar (Modules List) -->
        <aside class="w-72 lg:w-80 border-r border-zinc-800/80 bg-[#090b10] flex flex-col shrink-0 h-[calc(100vh-3.5rem)] sticky top-14">
            
            <!-- Sidebar Header & Search -->
            <div class="p-3 border-b border-zinc-800/80 space-y-2">
                <div class="flex items-center justify-between text-xs px-1">
                    <span id="sidebar-grade-label" class="font-semibold text-zinc-300 uppercase tracking-wider text-[10px]">Módulos de 4to Grado</span>
                    <span id="sidebar-module-count" class="text-[10px] text-zinc-500 font-mono">9 MÓDULOS</span>
                </div>
                <div class="relative">
                    <i data-lucide="search" class="w-3.5 h-3.5 text-zinc-500 absolute left-2.5 top-1/2 -translate-y-1/2"></i>
                    <input type="text" id="filterInput" oninput="applyFilter()" placeholder="Filtrar temas o conceptos..." class="w-full bg-zinc-900 border border-zinc-800 rounded-md pl-8 pr-3 py-1.5 text-xs text-zinc-200 placeholder-zinc-500 focus:outline-none focus:border-zinc-700 transition">
                </div>
            </div>

            <!-- Modules List Scrollable -->
            <nav id="modules-list" class="flex-1 overflow-y-auto p-2 space-y-1">
                <!-- Dynamically populated -->
            </nav>

            <!-- Sidebar Footer: 40-Min Dynamic Indicator -->
            <div class="p-3 border-t border-zinc-800/80 bg-zinc-950/40 text-[11px] space-y-1.5">
                <div class="flex items-center justify-between text-zinc-400">
                    <span class="font-medium text-zinc-300">Formato Diario:</span>
                    <span class="font-mono text-zinc-400">40 min netos</span>
                </div>
                <div class="grid grid-cols-4 gap-1 text-[9px] text-center font-mono">
                    <div class="bg-zinc-900 border border-zinc-800 py-1 rounded text-zinc-400" title="Activación">5m Act.</div>
                    <div class="bg-zinc-900 border border-zinc-800 py-1 rounded text-zinc-400" title="Demo / Vibe">15m Demo</div>
                    <div class="bg-zinc-900 border border-zinc-800 py-1 rounded text-zinc-400" title="Práctica">15m Prác.</div>
                    <div class="bg-zinc-900 border border-zinc-800 py-1 rounded text-zinc-400" title="Guardado">5m Fin</div>
                </div>
            </div>
        </aside>

        <!-- Right Main Panel: Module & Lessons Detail View -->
        <main class="flex-1 h-[calc(100vh-3.5rem)] overflow-y-auto bg-[#0c0e14] p-4 lg:p-8">
            <div id="module-detail-container" class="max-w-5xl mx-auto space-y-6">
                <!-- Dynamically loaded module detail -->
            </div>
        </main>

    </div>

    <!-- Script Application -->
    <script>
        const data4to = """ + json.dumps(modules_4to, ensure_ascii=False) + """;
        const data5to = """ + json.dumps(modules_5to, ensure_ascii=False) + """;

        let currentGrade = 4;
        let selectedModuleIndex = 0;
        let filterText = '';

        function setGrade(grade) {
            currentGrade = grade;
            selectedModuleIndex = 0;

            const btn4 = document.getElementById('btn-grade-4');
            const btn5 = document.getElementById('btn-grade-5');
            const label = document.getElementById('sidebar-grade-label');

            if (grade === 4) {
                btn4.className = "px-3.5 py-1.5 rounded-md transition text-white bg-zinc-800 font-semibold shadow-sm";
                btn5.className = "px-3.5 py-1.5 rounded-md transition text-zinc-400 hover:text-white";
                label.innerText = "Módulos de 4to Grado";
            } else {
                btn5.className = "px-3.5 py-1.5 rounded-md transition text-white bg-zinc-800 font-semibold shadow-sm";
                btn4.className = "px-3.5 py-1.5 rounded-md transition text-zinc-400 hover:text-white";
                label.innerText = "Módulos de 5to Grado";
            }

            renderSidebar();
            renderModuleDetail();
        }

        function getCurrentData() {
            return currentGrade === 4 ? data4to : data5to;
        }

        function selectModule(index) {
            selectedModuleIndex = index;
            renderSidebar();
            renderModuleDetail();
            // Scroll right container to top smoothly
            document.querySelector('main').scrollTo({ top: 0, behavior: 'smooth' });
        }

        function applyFilter() {
            filterText = document.getElementById('filterInput').value.toLowerCase().trim();
            renderSidebar();
            renderModuleDetail();
        }

        function renderSidebar() {
            const list = document.getElementById('modules-list');
            const data = getCurrentData();

            list.innerHTML = data.map((m, idx) => {
                const isSelected = idx === selectedModuleIndex;
                const matchesFilter = !filterText || 
                    m.titulo.toLowerCase().includes(filterText) ||
                    m.tagline.toLowerCase().includes(filterText) ||
                    m.semanas.some(w => 
                        w.titulo.toLowerCase().includes(filterText) || 
                        w.componente.toLowerCase().includes(filterText) ||
                        w.habilidad.toLowerCase().includes(filterText)
                    );

                if (!matchesFilter) return '';

                return `
                    <button onclick="selectModule(${idx})" class="w-full text-left p-2.5 rounded-md text-xs transition flex items-start gap-2.5 ${isSelected ? 'bg-zinc-800 text-white font-medium border border-zinc-700/80 shadow-sm' : 'text-zinc-400 hover:text-zinc-200 hover:bg-zinc-900 border border-transparent'}">
                        <span class="font-mono text-[10px] px-1.5 py-0.5 rounded ${isSelected ? 'bg-zinc-950 text-zinc-200' : 'bg-zinc-900 text-zinc-500'} shrink-0 mt-0.5">
                            M${m.mes < 10 ? '0' + m.mes : m.mes}
                        </span>
                        <div class="truncate">
                            <span class="block truncate leading-snug">${m.titulo}</span>
                            <span class="text-[10px] text-zinc-500 font-mono block">Mes ${m.mes} • 4 Semanas</span>
                        </div>
                    </button>
                `;
            }).join('');

            lucide.createIcons();
        }

        function renderModuleDetail() {
            const container = document.getElementById('module-detail-container');
            const data = getCurrentData();
            const m = data[selectedModuleIndex];

            if (!m) {
                container.innerHTML = `<div class="p-8 text-center text-zinc-500 text-xs">Módulo no disponible.</div>`;
                return;
            }

            container.innerHTML = `
                <!-- Breadcrumbs & Module Header -->
                <div class="border-b border-zinc-800 pb-5">
                    <div class="flex items-center gap-2 text-xs text-zinc-500 font-mono mb-2">
                        <span>Bachillerato</span>
                        <span>/</span>
                        <span>${currentGrade === 4 ? '4to Grado' : '5to Grado'}</span>
                        <span>/</span>
                        <span class="text-zinc-300">Mes ${m.mes}</span>
                        <span class="px-2 py-0.5 rounded text-[10px] bg-zinc-800 text-zinc-400 ml-auto">${m.tag}</span>
                    </div>

                    <div class="flex flex-col md:flex-row md:items-center justify-between gap-4 mt-2">
                        <div>
                            <h2 class="text-xl sm:text-2xl font-bold text-white tracking-tight">${m.titulo}</h2>
                            <p class="text-xs sm:text-sm text-zinc-400 mt-1 max-w-2xl">${m.tagline}</p>
                        </div>

                        <!-- Project Banner Callout -->
                        <div class="bg-zinc-900/90 border border-zinc-800 p-3 rounded-lg max-w-xs shrink-0 text-xs">
                            <div class="flex items-center gap-1.5 text-zinc-400 font-mono text-[10px] uppercase tracking-wider mb-1">
                                <i data-lucide="folder-check" class="w-3.5 h-3.5 text-zinc-300"></i>
                                <span>Proyecto Calificable:</span>
                            </div>
                            <span class="font-medium text-white block leading-snug">${m.proyecto}</span>
                            <span class="text-[10px] text-zinc-500 block mt-1 font-mono">Semana 4 en clase (0 tareas en casa)</span>
                        </div>
                    </div>
                </div>

                <!-- 4 Weeks Grid Layout (Compact, Dense, High-Readability) -->
                <div class="space-y-4">
                    <div class="flex items-center justify-between">
                        <h3 class="text-xs font-semibold text-zinc-400 uppercase tracking-wider font-mono">Desglose de las 4 Semanas (40 Minutos Diarios)</h3>
                        <span class="text-[11px] text-zinc-500 font-mono">Lunes a Viernes 7:00 - 7:40 AM</span>
                    </div>

                    <div class="grid grid-cols-1 gap-3.5">
                        ${m.semanas.map(w => `
                            <div class="p-4 rounded-lg bg-zinc-900/70 border border-zinc-800/80 hover:border-zinc-700 transition space-y-3">
                                <!-- Week header -->
                                <div class="flex items-center justify-between border-b border-zinc-800/60 pb-2">
                                    <div class="flex items-center gap-2">
                                        <span class="px-2 py-0.5 rounded text-[10px] font-mono font-bold bg-zinc-800 text-zinc-300">Semana ${w.semana}</span>
                                        <h4 class="text-sm font-semibold text-white tracking-tight">${w.titulo}</h4>
                                    </div>
                                    <span class="text-[10px] text-zinc-500 font-mono">Avance práctico: Viernes</span>
                                </div>

                                <!-- 4 Core Pillars in a structured compact grid -->
                                <div class="grid grid-cols-1 md:grid-cols-2 gap-2.5 text-xs">
                                    <!-- Pillar 1: Componente -->
                                    <div class="p-2.5 rounded bg-[#090b10] border border-zinc-800/80">
                                        <div class="flex items-center gap-1.5 text-[10px] font-mono font-semibold text-zinc-400 uppercase tracking-wider mb-1">
                                            <i data-lucide="layers" class="w-3 h-3 text-zinc-400"></i>
                                            <span>Componente a Aprender</span>
                                        </div>
                                        <p class="text-zinc-300 text-[11px] leading-relaxed">${w.componente}</p>
                                    </div>

                                    <!-- Pillar 2: Metodología 40 min -->
                                    <div class="p-2.5 rounded bg-[#090b10] border border-zinc-800/80">
                                        <div class="flex items-center gap-1.5 text-[10px] font-mono font-semibold text-zinc-400 uppercase tracking-wider mb-1">
                                            <i data-lucide="clock" class="w-3 h-3 text-zinc-400"></i>
                                            <span>Metodología (40 min)</span>
                                        </div>
                                        <p class="text-zinc-300 text-[11px] leading-relaxed">${w.metodologia}</p>
                                    </div>

                                    <!-- Pillar 3: Habilidad Adquirida -->
                                    <div class="p-2.5 rounded bg-[#090b10] border border-zinc-800/80">
                                        <div class="flex items-center gap-1.5 text-[10px] font-mono font-semibold text-zinc-300 uppercase tracking-wider mb-1">
                                            <i data-lucide="check-circle" class="w-3 h-3 text-zinc-400"></i>
                                            <span>Habilidad Adquirida</span>
                                        </div>
                                        <p class="text-zinc-300 text-[11px] leading-relaxed">${w.habilidad}</p>
                                    </div>

                                    <!-- Pillar 4: Justificación de Valor -->
                                    <div class="p-2.5 rounded bg-[#090b10] border border-zinc-800/80">
                                        <div class="flex items-center gap-1.5 text-[10px] font-mono font-semibold text-zinc-400 uppercase tracking-wider mb-1">
                                            <i data-lucide="help-circle" class="w-3 h-3 text-zinc-400"></i>
                                            <span>Justificación de Valor</span>
                                        </div>
                                        <p class="text-zinc-300 text-[11px] leading-relaxed">${w.justificacion}</p>
                                    </div>
                                </div>
                            </div>
                        `).join('')}
                    </div>
                </div>

                <!-- Pagination Footer between modules -->
                <div class="pt-6 border-t border-zinc-800 flex items-center justify-between text-xs font-mono">
                    <button onclick="navigateModule(-1)" ${selectedModuleIndex === 0 ? 'disabled class="text-zinc-700 cursor-not-allowed"' : 'class="text-zinc-400 hover:text-white transition flex items-center gap-1"'}>
                        ← Módulo Anterior
                    </button>
                    <span class="text-zinc-500">Módulo ${m.mes} de 9</span>
                    <button onclick="navigateModule(1)" ${selectedModuleIndex === 8 ? 'disabled class="text-zinc-700 cursor-not-allowed"' : 'class="text-zinc-400 hover:text-white transition flex items-center gap-1"'}>
                        Siguiente Módulo →
                    </button>
                </div>
            `;

            lucide.createIcons();
        }

        function navigateModule(delta) {
            const data = getCurrentData();
            const newIndex = selectedModuleIndex + delta;
            if (newIndex >= 0 && newIndex < data.length) {
                selectModule(newIndex);
            }
        }

        // Initialize on load
        document.addEventListener('DOMContentLoaded', () => {
            renderSidebar();
            renderModuleDetail();
        });
    </script>
</body>
</html>
"""

with open("index.html", "w", encoding="utf-8") as f:
    f.write(html_template)

print("Minimalist index.html built successfully!")
