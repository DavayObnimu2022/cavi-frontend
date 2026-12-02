# -*- coding: utf-8 -*-
"""Генерирует отчёт по лабораторной работе №7 в формате .docx."""

from pathlib import Path

from docx import Document
from docx.enum.section import WD_SECTION
from docx.enum.table import WD_ALIGN_VERTICAL, WD_ROW_HEIGHT_RULE, WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_BREAK
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt, RGBColor

ROOT = Path(__file__).resolve().parent.parent
ASSETS = ROOT / "docs" / "assets" / "lab7"
OUT = ROOT / "Лабораторная_7.docx"

BODY_FONT = "Times New Roman"
CODE_FONT = "Consolas"
DARK = RGBColor(0x1F, 0x38, 0x64)
BLUE = RGBColor(0x2E, 0x54, 0x96)
GRAY = RGBColor(0x6B, 0x7A, 0x8C)


def set_run_font(run, name, size=None, bold=None, color=None, italic=None):
    run.font.name = name
    if size is not None:
        run.font.size = Pt(size)
    if bold is not None:
        run.bold = bold
    if italic is not None:
        run.italic = italic
    if color is not None:
        run.font.color.rgb = color
    rpr = run._element.get_or_add_rPr()
    rfonts = rpr.find(qn("w:rFonts"))
    if rfonts is None:
        rfonts = OxmlElement("w:rFonts")
        rpr.append(rfonts)
    rfonts.set(qn("w:ascii"), name)
    rfonts.set(qn("w:hAnsi"), name)
    rfonts.set(qn("w:eastAsia"), name)
    rfonts.set(qn("w:cs"), name)


def style_document(doc):
    normal = doc.styles["Normal"]
    normal.font.name = BODY_FONT
    normal.font.size = Pt(12)
    normal.paragraph_format.line_spacing = 1.15
    normal.paragraph_format.space_after = Pt(6)
    normal.paragraph_format.first_line_indent = Cm(1.25)
    rpr = normal.element.get_or_add_rPr()
    rfonts = rpr.find(qn("w:rFonts"))
    if rfonts is None:
        rfonts = OxmlElement("w:rFonts")
        rpr.append(rfonts)
    for attr in ("w:ascii", "w:hAnsi", "w:eastAsia", "w:cs"):
        rfonts.set(qn(attr), BODY_FONT)

    for name, size, color in (
        ("Heading 1", 16, DARK),
        ("Heading 2", 14, BLUE),
        ("Heading 3", 12.5, BLUE),
    ):
        st = doc.styles[name]
        st.font.name = BODY_FONT
        st.font.size = Pt(size)
        st.font.bold = True
        st.font.color.rgb = color
        st.paragraph_format.space_before = Pt(12)
        st.paragraph_format.space_after = Pt(6)
        st.paragraph_format.keep_with_next = True
        st.paragraph_format.first_line_indent = Cm(0)

    for section in doc.sections:
        section.top_margin = Cm(2)
        section.bottom_margin = Cm(2)
        section.left_margin = Cm(2.5)
        section.right_margin = Cm(1.5)


def h1(doc, text):
    p = doc.add_heading(text, level=1)
    p.paragraph_format.first_line_indent = Cm(0)
    return p


def h2(doc, text):
    p = doc.add_heading(text, level=2)
    p.paragraph_format.first_line_indent = Cm(0)
    return p


def h3(doc, text):
    p = doc.add_heading(text, level=3)
    p.paragraph_format.first_line_indent = Cm(0)
    return p


def p(doc, text, bold_prefix=None, indent=True, align=None, space_after=6):
    par = doc.add_paragraph()
    if indent:
        par.paragraph_format.first_line_indent = Cm(1.25)
    else:
        par.paragraph_format.first_line_indent = Cm(0)
    par.paragraph_format.space_after = Pt(space_after)
    if align is not None:
        par.alignment = align
    if bold_prefix and text.startswith(bold_prefix):
        r1 = par.add_run(bold_prefix)
        set_run_font(r1, BODY_FONT, 12, bold=True, color=DARK)
        r2 = par.add_run(text[len(bold_prefix):])
        set_run_font(r2, BODY_FONT, 12)
    else:
        r = par.add_run(text)
        set_run_font(r, BODY_FONT, 12)
    return par


def bullet(doc, text):
    par = doc.add_paragraph(style="List Bullet")
    par.paragraph_format.space_after = Pt(3)
    r = par.add_run(text)
    set_run_font(r, BODY_FONT, 12)
    return par


def numbered(doc, text):
    par = doc.add_paragraph(style="List Number")
    par.paragraph_format.space_after = Pt(3)
    r = par.add_run(text)
    set_run_font(r, BODY_FONT, 12)
    return par


def shade_cell(cell, color):
    tc_pr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement("w:shd")
    shd.set(qn("w:val"), "clear")
    shd.set(qn("w:color"), "auto")
    shd.set(qn("w:fill"), color)
    tc_pr.append(shd)


def set_table_borders(table, color="C9D3E0", size="8"):
    tbl = table._tbl
    tbl_pr = tbl.tblPr
    borders = OxmlElement("w:tblBorders")
    for edge in ("top", "left", "bottom", "right", "insideH", "insideV"):
        el = OxmlElement(f"w:{edge}")
        el.set(qn("w:val"), "single")
        el.set(qn("w:sz"), size)
        el.set(qn("w:space"), "0")
        el.set(qn("w:color"), color)
        borders.append(el)
    tbl_pr.append(borders)


def info_table(doc, headers, rows, caption=None, widths=None, font_size=10.5):
    if caption:
        cp = doc.add_paragraph()
        cp.paragraph_format.first_line_indent = Cm(0)
        cp.paragraph_format.space_after = Pt(3)
        r = cp.add_run(caption)
        set_run_font(r, BODY_FONT, 10.5, bold=True, color=GRAY)

    table = doc.add_table(rows=1, cols=len(headers))
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    table.style = "Table Grid"
    table.autofit = True
    set_table_borders(table)

    header_cells = table.rows[0].cells
    for i, text in enumerate(headers):
        cell = header_cells[i]
        cell.vertical_alignment = WD_ALIGN_VERTICAL.CENTER
        shade_cell(cell, "1F3864")
        par = cell.paragraphs[0]
        par.alignment = WD_ALIGN_PARAGRAPH.CENTER
        par.paragraph_format.first_line_indent = Cm(0)
        run = par.add_run(text)
        set_run_font(run, BODY_FONT, font_size, bold=True, color=RGBColor(0xFF, 0xFF, 0xFF))

    for row_index, row in enumerate(rows):
        cells = table.add_row().cells
        for i, text in enumerate(row):
            cell = cells[i]
            cell.vertical_alignment = WD_ALIGN_VERTICAL.CENTER
            if row_index % 2 == 1:
                shade_cell(cell, "F3F7FB")
            par = cell.paragraphs[0]
            par.paragraph_format.first_line_indent = Cm(0)
            par.paragraph_format.space_after = Pt(2)
            run = par.add_run(str(text))
            set_run_font(run, BODY_FONT, font_size)

    if widths:
        for i, width in enumerate(widths):
            for row in table.rows:
                row.cells[i].width = Cm(width)

    doc.add_paragraph().paragraph_format.space_after = Pt(2)
    return table


def code_block(doc, code, caption=None):
    if caption:
        cp = doc.add_paragraph()
        cp.paragraph_format.first_line_indent = Cm(0)
        cp.paragraph_format.space_after = Pt(3)
        r = cp.add_run(caption)
        set_run_font(r, BODY_FONT, 10.5, bold=True, color=GRAY)

    table = doc.add_table(rows=1, cols=1)
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    table.autofit = True
    set_table_borders(table, "D5DCE6", "6")
    cell = table.cell(0, 0)
    shade_cell(cell, "F5F7FA")
    cell.paragraphs[0].text = ""
    par = cell.paragraphs[0]
    par.paragraph_format.first_line_indent = Cm(0)
    par.paragraph_format.space_before = Pt(4)
    par.paragraph_format.space_after = Pt(4)
    par.paragraph_format.line_spacing = 1.0
    run = par.add_run()
    set_run_font(run, CODE_FONT, 8.5)
    lines = code.strip("\n").split("\n")
    for index, line in enumerate(lines):
        if index:
            run.add_break()
        run.add_text(line)
    doc.add_paragraph().paragraph_format.space_after = Pt(2)


def placeholder(doc, number, caption, height_cm=6.5):
    table = doc.add_table(rows=1, cols=1)
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_table_borders(table, "9FB3C8", "12")
    row = table.rows[0]
    row.height = Cm(height_cm)
    row.height_rule = WD_ROW_HEIGHT_RULE.AT_LEAST
    cell = table.cell(0, 0)
    shade_cell(cell, "F8FAFC")
    par = cell.paragraphs[0]
    par.alignment = WD_ALIGN_PARAGRAPH.CENTER
    par.paragraph_format.first_line_indent = Cm(0)
    run = par.add_run(f"[ Место для скриншота {number} ]")
    set_run_font(run, BODY_FONT, 12, italic=True, color=GRAY)

    cap = doc.add_paragraph()
    cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
    cap.paragraph_format.first_line_indent = Cm(0)
    cap.paragraph_format.space_after = Pt(10)
    r = cap.add_run(f"Рисунок {number}. {caption}")
    set_run_font(r, BODY_FONT, 10.5, italic=True, color=GRAY)


def figure(doc, path, caption, width_cm=16.5):
    par = doc.add_paragraph()
    par.alignment = WD_ALIGN_PARAGRAPH.CENTER
    par.paragraph_format.first_line_indent = Cm(0)
    run = par.add_run()
    run.add_picture(str(path), width=Cm(width_cm))
    cap = doc.add_paragraph()
    cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
    cap.paragraph_format.first_line_indent = Cm(0)
    cap.paragraph_format.space_after = Pt(10)
    r = cap.add_run(caption)
    set_run_font(r, BODY_FONT, 10.5, italic=True, color=GRAY)


def add_page_number(paragraph):
    run = paragraph.add_run()
    fld_begin = OxmlElement("w:fldChar")
    fld_begin.set(qn("w:fldCharType"), "begin")
    instr = OxmlElement("w:instrText")
    instr.set(qn("xml:space"), "preserve")
    instr.text = "PAGE"
    fld_end = OxmlElement("w:fldChar")
    fld_end.set(qn("w:fldCharType"), "end")
    run._r.append(fld_begin)
    run._r.append(instr)
    run._r.append(fld_end)
    set_run_font(run, BODY_FONT, 9, color=GRAY)


def add_footer(doc):
    section = doc.sections[0]
    footer = section.footer
    par = footer.paragraphs[0]
    par.text = ""
    par.paragraph_format.first_line_indent = Cm(0)
    left = par.add_run("Лабораторная работа №7 — CAVI")
    set_run_font(left, BODY_FONT, 9, color=GRAY)
    par.add_run("\t")
    add_page_number(par)
    par.alignment = WD_ALIGN_PARAGRAPH.CENTER


def build():
    doc = Document()
    style_document(doc)
    add_footer(doc)

    # ------------------------------------------------------------------ титул
    for _ in range(2):
        doc.add_paragraph()
    tp = doc.add_paragraph()
    tp.alignment = WD_ALIGN_PARAGRAPH.CENTER
    tp.paragraph_format.first_line_indent = Cm(0)
    r = tp.add_run("МИНИСТЕРСТВО НАУКИ И ВЫСШЕГО ОБРАЗОВАНИЯ\nРОССИЙСКОЙ ФЕДЕРАЦИИ")
    set_run_font(r, BODY_FONT, 12, bold=True)
    tp2 = doc.add_paragraph()
    tp2.alignment = WD_ALIGN_PARAGRAPH.CENTER
    tp2.paragraph_format.first_line_indent = Cm(0)
    r = tp2.add_run("(наименование образовательной организации)")
    set_run_font(r, BODY_FONT, 10, italic=True, color=GRAY)

    for _ in range(4):
        doc.add_paragraph()

    title = doc.add_paragraph()
    title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    title.paragraph_format.first_line_indent = Cm(0)
    r = title.add_run("ЛАБОРАТОРНАЯ РАБОТА №7")
    set_run_font(r, BODY_FONT, 20, bold=True, color=DARK)

    subtitle = doc.add_paragraph()
    subtitle.alignment = WD_ALIGN_PARAGRAPH.CENTER
    subtitle.paragraph_format.first_line_indent = Cm(0)
    r = subtitle.add_run("Внедрение адаптивности и развертывание приложения")
    set_run_font(r, BODY_FONT, 15, bold=True, color=BLUE)

    variant = doc.add_paragraph()
    variant.alignment = WD_ALIGN_PARAGRAPH.CENTER
    variant.paragraph_format.first_line_indent = Cm(0)
    r = variant.add_run("Вариант: CAVI — мониторинг состояния пациентов")
    set_run_font(r, BODY_FONT, 12, italic=True, color=GRAY)

    for _ in range(3):
        doc.add_paragraph()

    info_table(
        doc,
        ["Поле", "Значение"],
        [
            ["Выполнил(а)", "____________________________"],
            ["Группа", "____________________________"],
            ["Проверил(а)", "____________________________"],
            ["Оценка", "____________________________"],
        ],
        widths=[5.0, 10.0],
        font_size=11,
    )

    for _ in range(2):
        doc.add_paragraph()
    year = doc.add_paragraph()
    year.alignment = WD_ALIGN_PARAGRAPH.CENTER
    year.paragraph_format.first_line_indent = Cm(0)
    r = year.add_run("2026")
    set_run_font(r, BODY_FONT, 12)
    doc.add_page_break()

    # ------------------------------------------------------------ содержание
    h1(doc, "Содержание")
    contents = [
        "1. Цель и задачи работы",
        "2. Краткие теоретические сведения",
        "3. Что изменено в проекте",
        "4. Progressive Web Application (PWA)",
        "5. Развертывание на GitHub Pages",
        "6. HTTPS, сертификаты и доступ по IP",
        "7. Адаптивный дизайн",
        "8. Порядок показа и скриншоты (1–17)",
        "9. Deployment-диаграмма",
        "10. Ответы на контрольные вопросы",
        "11. Пошаговая инструкция для телефона",
        "12. Вывод",
        "Приложение А. Шпаргалка команд",
    ]
    for item in contents:
        par = doc.add_paragraph()
        par.paragraph_format.first_line_indent = Cm(0)
        par.paragraph_format.space_after = Pt(3)
        r = par.add_run(item)
        set_run_font(r, BODY_FONT, 12)
    doc.add_page_break()

    # ------------------------------------------------------------ 1 цель
    h1(doc, "1. Цель и задачи работы")
    p(
        doc,
        "Цель работы — внедрить адаптивный дизайн для трёх страниц приложения "
        "(«Лента», «Плитка», «Добавление»), превратить SPA в Progressive Web "
        "Application (PWA), развернуть фронтенд на GitHub Pages и настроить HTTPS "
        "для локального доступа к бэкенду с телефона через Node.js реверс-прокси.",
    )
    h2(doc, "1.1. Задачи")
    tasks = [
        "Добавить manifest.webmanifest, иконки и зарегистрировать Service Worker.",
        "Настроить сборку Vite под GitHub Pages: base = /cavi-frontend/, basename роутера, 404.html.",
        "Добавить команды сборки и публикации (gh-pages), проверить работу mock-данных на Pages.",
        "Сделать адаптивную плитку: 2/3/4/5 колонок и разные размеры карточек на разных ширинах.",
        "Сделать адаптивными ленту и страницу добавления (ширина карточки и формы).",
        "Добавить HTTPS в Node.js/Vite-сервер (mkcert) и доступ по IP ноутбука из локальной сети.",
        "Подготовить deployment-диаграмму и ответы на контрольные вопросы.",
        "Оформить отчёт и порядок показа со скриншотами 1–17.",
    ]
    for task in tasks:
        bullet(doc, task)

    h2(doc, "1.2. Используемые технологии")
    info_table(
        doc,
        ["Технология", "Роль в работе"],
        [
            ["React + TypeScript + Vite", "SPA, сборка, dev-сервер и реверс-прокси"],
            ["React Router", "Маршруты /feed, /grid, /add, /login и basename для Pages"],
            ["Redux Toolkit", "Хранение фильтра, данных и пользователя"],
            ["React-Bootstrap", "Сетка Row/Col и адаптивные компоненты"],
            ["Service Worker + manifest", "Установка PWA и офлайн-оболочка"],
            ["GitHub Pages + gh-pages", "Публикация статической сборки"],
            ["mkcert", "Локальный доверенный сертификат для HTTPS"],
            ["FastAPI + PostgreSQL + Redis + MinIO", "Бэкенд, БД, сессии и медиа (внешний проект)"],
        ],
        widths=[6.0, 10.0],
    )

    # ------------------------------------------------------------ 2 теория
    h1(doc, "2. Краткие теоретические сведения")
    h2(doc, "2.1. Progressive Web Application")
    p(
        doc,
        "PWA — это веб-приложение, которое устанавливается на устройство и "
        "запускается в отдельном окне без адресной строки браузера. Для PWA "
        "нужны три условия: HTTPS (или localhost), файл manifest.webmanifest и "
        "зарегистрированный Service Worker. Manifest задаёт имя, иконки, стартовый "
        "URL, цвет темы и режим display: standalone. Service Worker — фоновый "
        "скрипт, который перехватывает запросы, кеширует оболочку приложения и "
        "позволяет открыть его без сети.",
    )
    p(
        doc,
        "В проекте реализован «ручной» вариант PWA: manifest и sw.js лежат в "
        "public/, а регистрация выполняется в src/main.tsx. Это не требует "
        "дополнительных плагинов и одинаково работает на GitHub Pages и локально.",
    )

    h2(doc, "2.2. GitHub Pages")
    p(
        doc,
        "GitHub Pages — бесплатный хостинг статических файлов из репозитория. Он "
        "отдаёт только HTML, CSS, JS и другие статические ресурсы, поэтому бэкенд "
        "там работать не будет. Приложение на Pages использует mock-данные: при "
        "недоступности API гость получает демонстрационный список групп пациентов. "
        "Сайт доступен по HTTPS, что важно для установки PWA.",
    )
    p(
        doc,
        "Для проекта с Vite требуется указать base, совпадающий с именем "
        "репозитория, и basename у BrowserRouter. Иначе JS/CSS и маршруты будут "
        "запрашиваться от корня домена и получат 404. Дополнительно создаётся "
        "404.html — копия index.html, чтобы прямые ссылки вида /cavi-frontend/grid "
        "открывались на Pages.",
    )

    h2(doc, "2.3. Адаптивный дизайн")
    p(
        doc,
        "Адаптивность — это подстройка интерфейса под ширину экрана. В работе "
        "используются: мобильная сетка Bootstrap (Row/Col с row-cols), media "
        "queries в CSS, ограничение максимальной ширины карточек и формы. "
        "Брейкпоинты Bootstrap: sm — 576 px, md — 768 px, lg — 992/1024 px, "
        "xl — 1200/1280 px. В проекте колонки заданы явно: xs=2, sm=2, md=3, "
        "lg=4, xl=5.",
    )

    h2(doc, "2.4. HTTPS и локальный сертификат")
    p(
        doc,
        "Service Worker и установка PWA работают только в защищённом контексте: "
        "HTTPS или localhost. При открытии приложения с телефона по IP ноутбука "
        "нужен HTTPS. Для локальной разработки используется пакет mkcert: он "
        "создаёт собственный центр сертификации (CA, в сертификате — Test CA) "
        "и сертификат с SAN localhost, 127.0.0.1 и IP ноутбука. Чтобы браузер "
        "доверял сертификату, ca.crt устанавливается в доверенные корневые "
        "центры на компьютере и телефоне. Приватные ключи (ca.key, cert.key) "
        "нельзя публиковать в репозитории — они добавлены в .gitignore.",
    )

    h2(doc, "2.5. Flux и Redux")
    p(
        doc,
        "Flux — архитектура однонаправленного потока данных: View инициирует "
        "Action, Action попадает в Dispatcher, Dispatcher передаёт его Store, "
        "Store обновляет состояние и уведомляет View. Redux упростил Flux: "
        "вместо Dispatcher используется dispatch(), Store один, а состояние "
        "меняют чистые функции-reducer'ы. В проекте Redux Toolkit применяется "
        "для фильтра, списка групп и пользователя.",
    )

    # ------------------------------------------------------------ 3 изменения
    h1(doc, "3. Что изменено в проекте")
    p(
        doc,
        "Ниже перечислены файлы, которые добавлены или изменены для лабораторной "
        "работы №7. Бэкенд FastAPI, PostgreSQL, Redis и MinIO находятся в "
        "отдельном проекте и не входят в этот репозиторий; фронтенд обращается к "
        "ним через Vite-прокси.",
    )
    info_table(
        doc,
        ["Файл", "Что сделано"],
        [
            ["index.html", "manifest, theme-color, apple-touch-icon, viewport-fit"],
            ["public/manifest.webmanifest", "имя, start_url, scope, display, иконки"],
            ["public/sw.js", "кеш оболочки, офлайн-навигация, стратегии fetch"],
            ["public/icons/*", "иконки 192, 512, maskable и apple-touch-icon"],
            ["src/main.tsx", "регистрация SW, basename роутера из BASE_URL"],
            ["src/pages/GridPage.tsx", "адаптивные колонки Row xs=2 sm=2 md=3 lg=4 xl=5"],
            ["src/App.css", "media queries, размеры карточек, ширина формы и ленты"],
            ["vite.config.ts", "base для Pages, host, HTTPS, прокси /api /static /media"],
            ["scripts/postbuild.mjs", "копия index.html в 404.html и .nojekyll"],
            ["package.json", "build с postbuild, deploy, certs, зависимости"],
            [".gitignore", "исключение ca.* и cert.* из репозитория"],
        ],
        widths=[5.2, 10.8],
    )

    # ------------------------------------------------------------ 4 PWA
    h1(doc, "4. Progressive Web Application (PWA)")
    h2(doc, "4.1. Manifest")
    p(
        doc,
        "Файл public/manifest.webmanifest описывает приложение. Относительные "
        "start_url и scope автоматически разрешаются относительно manifest, "
        "поэтому один и тот же файл работает и на Pages (/cavi-frontend/), и "
        "локально (/).",
    )
    code_block(
        doc,
        r'''{
  "name": "CAVI Мониторинг",
  "short_name": "CAVI",
  "start_url": "./",
  "scope": "./",
  "display": "standalone",
  "orientation": "portrait-primary",
  "background_color": "#f5f7fa",
  "theme_color": "#4fc3f7",
  "icons": [
    { "src": "icons/icon-192.png", "sizes": "192x192", "type": "image/png" },
    { "src": "icons/icon-512.png", "sizes": "512x512", "type": "image/png" },
    { "src": "icons/maskable-512.png", "sizes": "512x512",
      "type": "image/png", "purpose": "maskable" }
  ]
}''',
        caption="public/manifest.webmanifest (фрагмент)",
    )

    h2(doc, "4.2. Service Worker")
    p(
        doc,
        "Service Worker кеширует index.html, manifest, favicon и иконки. Для "
        "навигационных запросов используется стратегия «сеть, затем кеш»: если "
        "сети нет, открывается сохранённый index.html. Запросы /api, /media и "
        "/static не кешируются, потому что это динамические данные.",
    )
    code_block(
        doc,
        r'''const CACHE_NAME = 'cavi-app-v1'

self.addEventListener('install', (event) => {
  event.waitUntil(
    caches.open(CACHE_NAME).then((cache) =>
      cache.addAll([
        self.registration.scope,
        self.registration.scope + 'index.html',
        self.registration.scope + 'manifest.webmanifest',
      ]),
    ),
  )
  self.skipWaiting()
})

self.addEventListener('fetch', (event) => {
  const request = event.request
  if (request.method !== 'GET') return
  if (request.mode === 'navigate') {
    event.respondWith(
      fetch(request).catch(() =>
        caches.match(self.registration.scope + 'index.html'),
      ),
    )
  }
})''',
        caption="public/sw.js (сокращённо)",
    )

    h2(doc, "4.3. Регистрация и подключение")
    code_block(
        doc,
        r'''const baseUrl = import.meta.env.BASE_URL
const routerBasename = baseUrl === '/' ? undefined : baseUrl.replace(/\/$/, '')

createRoot(document.getElementById('root')!).render(
  <StrictMode>
    <Provider store={store}>
      <BrowserRouter basename={routerBasename}>
        <App />
      </BrowserRouter>
    </Provider>
  </StrictMode>,
)

if ('serviceWorker' in navigator) {
  window.addEventListener('load', () => {
    navigator.serviceWorker.register(`${baseUrl}sw.js`).catch((error) => {
      console.warn('Service worker not registered', error)
    })
  })
}''',
        caption="src/main.tsx",
    )
    code_block(
        doc,
        r'''<link rel="apple-touch-icon" href="%BASE_URL%icons/apple-touch-icon.png" />
<link rel="manifest" href="%BASE_URL%manifest.webmanifest" />
<meta name="theme-color" content="#4fc3f7" />
<meta name="viewport" content="width=device-width, initial-scale=1.0, viewport-fit=cover" />''',
        caption="index.html (фрагмент)",
    )
    p(
        doc,
        "Проверка: Chrome → DevTools → Application → Manifest и Service Workers. "
        "В Manifest не должно быть ошибок, а в Service Workers статус — activated. "
        "После установки приложение должно открываться в отдельном окне и "
        "работать в авиарежиме (кешированная оболочка).",
    )

    # ------------------------------------------------------------ 5 pages
    h1(doc, "5. Развертывание на GitHub Pages")
    h2(doc, "5.1. Настройка Vite")
    p(
        doc,
        "В production-сборке base равен /cavi-frontend/ — это имя репозитория. "
        "В режиме разработки base равен /, поэтому локально приложение "
        "открывается от корня. Режим preview использует production-сборку и "
        "поэтому также отдаёт приложение по /cavi-frontend/.",
    )
    code_block(
        doc,
        r'''const repoName = 'cavi-frontend'

export default defineConfig(({ mode }) => ({
  base: mode === 'production' ? `/${repoName}/` : '/',
  plugins: [react()],
  // ...
}))''',
        caption="vite.config.ts (фрагмент)",
    )
    p(
        doc,
        "Если репозиторий переименован, достаточно изменить repoName. "
        "BrowserRouter получает basename из import.meta.env.BASE_URL, поэтому "
        "маршруты автоматически совпадут с base.",
    )

    h2(doc, "5.2. SPA-фолбэк для Pages")
    p(
        doc,
        "GitHub Pages не умеет отдавать index.html для произвольных путей. "
        "Скрипт scripts/postbuild.mjs после сборки копирует index.html в "
        "404.html и создаёт .nojekyll. Теперь прямые ссылки на /feed, /grid, "
        "/add и /login не приводят к ошибке 404.",
    )
    code_block(
        doc,
        r'''copyFileSync(resolve(dist, 'index.html'), resolve(dist, '404.html'))
writeFileSync(resolve(dist, '.nojekyll'), '')''',
        caption="scripts/postbuild.mjs (фрагмент)",
    )

    h2(doc, "5.3. Команды публикации")
    code_block(
        doc,
        r'''npm run build     # tsc + vite build + 404.html + .nojekyll
npm run deploy    # gh-pages -d dist: публикация dist в ветку gh-pages''',
        caption="package.json (scripts)",
    )
    p(
        doc,
        "После первого деплоя в GitHub нужно открыть Settings → Pages и выбрать "
        "источник «Deploy from a branch», ветку gh-pages и папку / (root). Через "
        "1–2 минуты приложение будет доступно по адресу:",
    )
    p(
        doc,
        "https://davayobnimu2022.github.io/cavi-frontend/",
        indent=False,
        align=WD_ALIGN_PARAGRAPH.CENTER,
    )
    p(
        doc,
        "На Pages бэкенд недоступен, поэтому приложение автоматически работает "
        "на mock-данных. Предупреждение о mock показывается только в режиме "
        "разработки (import.meta.env.DEV), а в production-сборке для Pages оно "
        "скрыто, чтобы не выглядеть ошибкой. Это ожидаемое поведение и "
        "требуется по заданию: на GitHub Pages доступен только фронтенд.",
    )
    p(
        doc,
        "Если репозиторий приватный, GitHub Pages на бесплатном тарифе может "
        "быть недоступен — сделайте репозиторий публичным или используйте "
        "другой статический хостинг. Для gh-pages нужны права на push в "
        "репозиторий.",
    )

    # ------------------------------------------------------------ 6 https
    h1(doc, "6. HTTPS, сертификаты и доступ по IP")
    h2(doc, "6.1. Генерация сертификатов")
    p(
        doc,
        "В devDependencies добавлен пакет mkcert, а в package.json — команда "
        "certs. Она создаёт ca.crt, ca.key, cert.crt и cert.key в корне проекта.",
    )
    code_block(
        doc,
        r'''npm run certs
# эквивалентно:
# mkcert create-ca
# mkcert create-cert''',
        caption="Создание локального CA и сертификата",
    )

    h2(doc, "6.2. HTTPS и прокси в Vite")
    p(
        doc,
        "Vite-сервер — это Node.js-приложение. В vite.config.ts включены "
        "server.host = true (доступ из локальной сети) и HTTPS, если файлы "
        "сертификата существуют. Прокси перенаправляет запросы фронтенда на "
        "локальный бэкенд: /api и /static → FastAPI на 127.0.0.1:8000, "
        "/media → MinIO на 127.0.0.1:9000.",
    )
    code_block(
        doc,
        r'''const certKey = resolve(process.cwd(), 'cert.key')
const certCrt = resolve(process.cwd(), 'cert.crt')
const https =
  existsSync(certKey) && existsSync(certCrt)
    ? { key: readFileSync(certKey), cert: readFileSync(certCrt) }
    : undefined

export default defineConfig(({ mode }) => ({
  base: mode === 'production' ? '/cavi-frontend/' : '/',
  server: {
    host: true,
    https,
    proxy: {
      '/api':    { target: 'http://127.0.0.1:8000', changeOrigin: true },
      '/static': { target: 'http://127.0.0.1:8000', changeOrigin: true },
      '/media':  { target: 'http://127.0.0.1:9000', changeOrigin: true,
                   rewrite: (path) => path.replace(/^\/media/, '') },
    },
  },
}))''',
        caption="vite.config.ts (фрагмент)",
    )
    p(
        doc,
        "Если сертификатов нет, сервер запускается по HTTP. Это удобно для "
        "разработки, но PWA и Service Worker по IP работать не будут: нужен "
        "HTTPS. Для получения сертификатов выполните npm run certs и "
        "перезапустите npm run dev.",
    )

    h2(doc, "6.3. Доступ с телефона")
    p(
        doc,
        "Ноутбук и телефон должны быть в одной Wi-Fi-сети. IP ноутбука "
        "определяется командой ipconfig (нужен IPv4, например 192.168.31.118). "
        "На телефоне откройте https://192.168.31.118:5173/ — Vite-прокси "
        "передаст /api на FastAPI ноутбука. Чтобы не было ошибки "
        "ERR_SSL_PROTOCOL_ERROR или предупреждения о сертификате, установите "
        "ca.crt в доверенные корневые центры: на Windows — двойной щелчок по "
        "ca.crt → «Установить сертификат» → Current User → Trusted Root "
        "Certification Authorities; на телефоне — см. раздел 11.5. После "
        "установки полностью закройте и снова откройте браузер.",
    )
    p(
        doc,
        "Брандмауэр Windows должен разрешать Node.js входящие подключения в "
        "частной сети. При необходимости добавьте правило для порта 5173 "
        "(и 8000, если бэкенд открывается напрямую).",
    )

    # ------------------------------------------------------------ 7 адаптив
    h1(doc, "7. Адаптивный дизайн")
    h2(doc, "7.1. Колонки плитки")
    p(
        doc,
        "Количество колонок задаётся одним компонентом Row с row-cols-классами. "
        "Bootstrap сам пересчитывает ширину Col при изменении окна:",
    )
    code_block(
        doc,
        r'''<Row
  xs={2}   // телефоны: 2 колонки
  sm={2}   // от 576 px: 2 колонки
  md={3}   // от 768 px: 3 колонки
  lg={4}   // от 1024 px: 4 колонки
  xl={5}   // от 1280 px: 5 колонок
  className="g-3 grid-container"
>
  {items.map((group) => (
    <Col key={group.id}>
      <PatientGroupCard group={group} />
    </Col>
  ))}
</Row>''',
        caption="src/pages/GridPage.tsx",
    )

    h2(doc, "7.2. Размеры карточек и ширина макета")
    p(
        doc,
        "Размер изображения карточки и ширина «телефонной» рамки заданы через "
        "media queries. Значения подобраны так, чтобы при увеличении колонок "
        "карточки не становились слишком мелкими:",
    )
    info_table(
        doc,
        ["Ширина окна", "Колонок", "Высота изображения", "Ширина .phone", "Форма добавления"],
        [
            ["до 419 px", "2", "100 px", "100%", "до 350 px"],
            ["420–575 px", "2", "120 px", "390 px", "до 350 px"],
            ["576–767 px", "2", "130 px", "520 px", "до 420 px"],
            ["768–1023 px", "3", "140 px", "700 px", "до 520 px"],
            ["1024–1279 px", "4", "160 px", "960 px", "до 520 px"],
            ["1280 px и больше", "5", "180 px", "1120 px", "до 520 px"],
        ],
        caption="Таблица 1. Значения адаптивности",
        widths=[3.2, 2.0, 3.2, 3.2, 3.4],
        font_size=10,
    )
    code_block(
        doc,
        r'''@media (max-width: 420px) {
  .phone { width: 100%; height: 100dvh; border-radius: 0; }
  .grid-card .service-media-image { height: 100px; }
}

@media (min-width: 576px) {
  .phone { width: 520px; }
  .add-form { max-width: 420px; }
  .grid-card .service-media-image { height: 130px; }
}

@media (min-width: 768px) {
  .phone { width: 700px; height: min(860px, calc(100dvh - 32px)); }
  .add-form { max-width: 520px; }
  .feed-card { max-width: 520px; margin: 0 auto; }
  .grid-card .service-media-image { height: 140px; }
}

@media (min-width: 1024px) {
  .phone { width: 960px; }
  .grid-card .service-media-image { height: 160px; }
}

@media (min-width: 1280px) {
  .phone { width: 1120px; }
  .grid-card .service-media-image { height: 180px; }
}''',
        caption="src/App.css (фрагмент)",
    )
    p(
        doc,
        "Дополнительно на широких экранах лента ограничена шириной 520 px и "
        "центрируется, а форма добавления расширяется до 520 px. Это сохраняет "
        "читаемость и не растягивает контент на весь монитор.",
    )
    figure(
        doc,
        ASSETS / "responsive-grid-example.png",
        "Рисунок 7. Пример адаптивности плитки: 2, 3, 4 и 5 колонок "
        "при ширине окна 500/768/1024/1280 px.",
    )
    p(
        doc,
        "На рисунке 7 приведён автоматический пример из собранной версии. Для "
        "показа можно дополнительно снять собственный скриншот в режиме "
        "адаптивности браузера (Ctrl+Shift+M в Chrome/Edge).",
        indent=True,
    )

    # ------------------------------------------------------------ 8 порядок
    h1(doc, "8. Порядок показа и скриншоты (1–17)")
    p(
        doc,
        "Показ выполняется строго в указанном порядке. Для каждого скриншота "
        "ниже описано, что именно должно быть видно и как это получить. "
        "Пустые рамки — места для вставки ваших скриншотов; их можно заменить "
        "изображением в Word (Вставка → Рисунок).",
    )

    # 1-2
    h2(doc, "Скриншоты 1–2. GitHub Pages на телефоне и установка PWA")
    h3(doc, "Скриншот 1 — GitHub Pages с mock на телефоне")
    p(
        doc,
        "Что показать: открытый на телефоне адрес "
        "https://davayobnimu2022.github.io/cavi-frontend/ и mock-карточки групп "
        "пациентов. На Pages бэкенда нет, поэтому приложение работает на mock; "
        "в production-сборке предупреждение о mock скрыто, чтобы не выглядеть "
        "ошибкой. Это доказывает, что фронтенд развёрнут и работает без бэкенда.",
    )
    p(doc, "Как получить:", indent=False)
    for step in [
        "На ноутбуке выполните npm run build и npm run deploy.",
        "В GitHub: Settings → Pages → Source: ветка gh-pages, папка / (root).",
        "Дождитесь публикации и откройте ссылку в Chrome на телефоне.",
        "Перейдите на «Плитка» или «Лента» — появятся mock-карточки.",
        "Сделайте скриншот экрана телефона.",
    ]:
        numbered(doc, step)
    placeholder(doc, 1, "GitHub Pages на телефоне: mock-карточки без предупреждения (production-сборка).")

    h3(doc, "Скриншот 2 — сохранение PWA")
    p(
        doc,
        "Что показать: иконку CAVI на домашнем экране телефона или приложение, "
        "открытое в отдельном окне без адресной строки (standalone). Это "
        "подтверждает установку PWA.",
    )
    p(doc, "Как получить:", indent=False)
    for step in [
        "Откройте GitHub Pages в Chrome на телефоне (обязательно HTTPS).",
        "Меню Chrome (⋮) → «Установить приложение» / «Добавить на главный экран».",
        "Подтвердите установку и дождитесь появления иконки CAVI.",
        "Сделайте скриншот домашнего экрана с иконкой или уже открытого PWA.",
    ]:
        numbered(doc, step)
    if True:
        pass
    placeholder(doc, 2, "Иконка CAVI на рабочем столе телефона или PWA в режиме standalone.")

    # 3-6
    h2(doc, "Скриншоты 3–6. Фильтрация и сохранение значения фильтра")
    p(
        doc,
        "Смысл демонстрации: фильтр хранится в Redux (filterSlice), а не в "
        "локальном состоянии страницы. При переходе на «Подробнее» и возврате "
        "значения возраста не сбрасываются. Сброс происходит только при выходе "
        "из аккаунта (resetFilter в AppLayout).",
    )
    h3(doc, "Скриншот 3 — открыть PWA и применить фильтр")
    p(
        doc,
        "Что показать: открытое PWA, страница «Плитка», слайдеры «От» и «До» "
        "установлены, например, в 40 и 60, нажата кнопка «Применить».",
    )
    for step in [
        "Откройте установленное PWA CAVI.",
        "Перейдите на вкладку «Плитка».",
        "Двиньте слайдер «От» на 40, «До» — на 60.",
        "Нажмите «Применить» и сделайте скриншот.",
    ]:
        numbered(doc, step)
    placeholder(doc, 3, "PWA, страница «Плитка», фильтр возраста 40–60 до применения/после нажатия.")

    h3(doc, "Скриншот 4 — результат фильтрации")
    p(
        doc,
        "Что показать: список карточек после фильтрации. Количество групп "
        "уменьшилось, отображаются только пациенты с возрастом в диапазоне "
        "40–60.",
    )
    placeholder(doc, 4, "Отфильтрованная плитка: видны только карточки с возрастом 40–60.")

    h3(doc, "Скриншот 5 — переход на «Подробнее»")
    p(
        doc,
        "Что показать: нажатие на карточку и открывшуюся ленту с выбранной "
        "группой (URL вида /feed?service=<id>). Это и есть «Подробнее».",
    )
    for step in [
        "На отфильтрованной плитке нажмите на любую карточку.",
        "Откроется страница «Лента» с этой группой.",
        "Сделайте скриншот.",
    ]:
        numbered(doc, step)
    placeholder(doc, 5, "Переход на «Подробнее»: лента с выбранной группой пациентов.")

    h3(doc, "Скриншот 6 — возврат и сохранённый фильтр")
    p(
        doc,
        "Что показать: после возврата на «Плитку» значения фильтра остались "
        "40–60. Это главный результат: состояние фильтра не потерялось при "
        "навигации.",
    )
    for step in [
        "Нажмите «Назад» в браузере или перейдите на вкладку «Плитка».",
        "Убедитесь, что слайдеры показывают 40 и 60.",
        "Сделайте скриншот, на котором видны и значения фильтра, и карточки.",
    ]:
        numbered(doc, step)
    placeholder(doc, 6, "Возврат на «Плитку»: фильтр 40–60 сохранился (Redux filterSlice).")

    # 7
    h2(doc, "Скриншот 7. Адаптивный режим браузера")
    p(
        doc,
        "Что показать: изменение ширины окна и перестройку сетки. На рисунке 7 "
        "показан реальный пример: при 500 px — 2 колонки, при 768 px — 3, при "
        "1024 px — 4, при 1280 px — 5. Можно дополнительно открыть DevTools "
        "(F12) → Ctrl+Shift+M и выбрать iPhone/iPad/Desktop.",
    )
    figure(
        doc,
        ASSETS / "responsive-grid-example.png",
        "Рисунок 7. Адаптивность плитки при ширине 500, 768, 1024 и 1280 px.",
        width_cm=16.5,
    )

    # 8-12
    h2(doc, "Скриншоты 8–12. Телефон по IP ноутбука и работа с бэкендом")
    p(
        doc,
        "Перед этим запустите бэкенд (FastAPI, PostgreSQL, Redis, MinIO) и "
        "npm run dev на ноутбуке. Телефон и ноутбук — в одной Wi-Fi-сети. "
        "Vite-прокси на ноутбуке перенаправляет /api на 127.0.0.1:8000, поэтому "
        "телефон работает с бэкендом ноутбука.",
    )
    h3(doc, "Скриншот 8 — IP-адрес ноутбука")
    p(
        doc,
        "Что показать: вывод ipconfig с IPv4-адресом ноутбука (например, "
        "192.168.31.118). Это адрес, который вводится на телефоне.",
    )
    code_block(
        doc,
        r'''ipconfig
# Найдите раздел беспроводной сети:
# IPv4-адрес . . . . . . . . . . . . : 192.168.31.118''',
        caption="Команда на ноутбуке",
    )
    placeholder(doc, 8, "Вывод ipconfig с IPv4-адресом ноутбука (пример: 192.168.31.118).")

    h3(doc, "Скриншот 9 — открытие по IP на телефоне")
    p(
        doc,
        "Что показать: адресную строку телефона с https://<IP>:5173/ и "
        "страницу входа. Если появилось предупреждение о сертификате — "
        "показать его и переход «Дополнительно → Перейти на сайт».",
    )
    p(
        doc,
        "Адрес: https://192.168.31.118:5173/ (замените IP на ваш).",
        indent=False,
    )
    placeholder(doc, 9, "Телефон открыл https://<IP>:5173/ — страница входа (HTTPS).")

    h3(doc, "Скриншот 10 — вход и «Плитка» с бэкендом")
    p(
        doc,
        "Что показать: успешный вход и страницу «Плитка» без предупреждения о "
        "mock. Данные пришли из FastAPI/PostgreSQL через прокси.",
    )
    p(
        doc,
        "Если аккаунта ещё нет, создайте его в Swagger: откройте "
        "http://127.0.0.1:8000/docs, найдите POST /api/auth/register, нажмите "
        "Try it out, введите username и password, затем Execute. Для проверки "
        "можно использовать демо-аккаунт student7 / student123, созданный при "
        "подготовке отчёта. На GitHub Pages вход невозможен: там нет бэкенда.",
    )
    for step in [
        "Откройте локальный адрес https://<IP>:5173/ (не GitHub Pages).",
        "Введите логин и пароль пользователя бэкенда.",
        "Нажмите «Войти» — откроется «Плитка».",
        "Убедитесь, что предупреждения о mock нет.",
        "Сделайте скриншот.",
    ]:
        numbered(doc, step)
    placeholder(doc, 10, "После входа: «Плитка» с реальными данными бэкенда (без mock).")

    h3(doc, "Скриншот 11 — «Лента» с бэкендом")
    p(
        doc,
        "Что показать: страницу «Лента» с данными бэкенда и, желательно, "
        "поставленный лайк (сердце изменилось, счётчик увеличился).",
    )
    placeholder(doc, 11, "«Лента» с реальными данными и лайком (бэкенд ноутбука).")

    h3(doc, "Скриншот 12 — «Добавление» с бэкендом")
    p(
        doc,
        "Что показать: страницу «Добавление» (создание черновика) под "
        "авторизованным пользователем — форма доступна, данные уходят на "
        "бэкенд.",
    )
    placeholder(doc, 12, "«Добавление» под авторизованным пользователем (бэкенд доступен).")

    # 13-14
    h2(doc, "Скриншоты 13–14. Сертификаты и HTTPS")
    h3(doc, "Скриншот 13 — настройка сертификатов")
    p(
        doc,
        "Что показать: терминал с результатом npm run certs и появившиеся "
        "файлы ca.crt, ca.key, cert.crt, cert.key, а также фрагмент "
        "vite.config.ts с блоком https. Приватные ключи в отчёт не вставляйте.",
    )
    code_block(
        doc,
        r'''npm run certs
# ca.crt  ca.key  cert.crt  cert.key

// vite.config.ts
const https =
  existsSync(certKey) && existsSync(certCrt)
    ? { key: readFileSync(certKey), cert: readFileSync(certCrt) }
    : undefined

server: { host: true, https }''',
        caption="Генерация и подключение сертификата",
    )
    placeholder(doc, 13, "Терминал: npm run certs и файлы сертификатов; фрагмент vite.config.ts с https.")

    h3(doc, "Скриншот 14 — HTTPS в браузере")
    p(
        doc,
        "Что показать: адрес https://<IP>:5173/, значок замка и сведения о "
        "сертификате (Issued by: Test CA, SAN: localhost, 127.0.0.1, "
        "192.168.31.118). Если CA не установлен на телефоне, показать "
        "предупреждение и объяснить, что оно снимается установкой ca.crt.",
    )
    p(doc, "Как посмотреть сертификат:", indent=False)
    for step in [
        "Откройте сайт по HTTPS.",
        "Нажмите на значок замка (или «Не защищено») слева от адреса.",
        "Выберите «Сертификат» / «Подключение защищено».",
        "Сделайте скриншот вкладки с издателем и сроком действия.",
    ]:
        numbered(doc, step)
    placeholder(doc, 14, "HTTPS в браузере: замок и сведения о сертификате Test CA.")

    # 15-17
    h2(doc, "Скриншоты 15–17. Настройки размера карточек и количества колонок")
    h3(doc, "Скриншот 15 — количество колонок")
    p(
        doc,
        "Показать в коде GridPage.tsx конкретные значения: xs=2, sm=2, md=3, "
        "lg=4, xl=5. Пояснить: до 768 px — 2 колонки, 768–1023 — 3, "
        "1024–1279 — 4, от 1280 — 5.",
    )
    code_block(
        doc,
        r'''<Row xs={2} sm={2} md={3} lg={4} xl={5} className="g-3 grid-container">''',
        caption="Скриншот 15 — src/pages/GridPage.tsx",
    )

    h3(doc, "Скриншот 16 — размер карточек и брейкпоинты")
    p(
        doc,
        "Показать media queries и конкретные значения высоты изображения: "
        "100 px (до 420), 120 px (базовое), 130 px (от 576), 140 px (от 768), "
        "160 px (от 1024), 180 px (от 1280). Также показать ширину .phone: "
        "390/520/700/960/1120 px.",
    )
    code_block(
        doc,
        r'''.grid-card .service-media-image { height: 120px; } /* базовое */

@media (max-width: 420px) { .grid-card .service-media-image { height: 100px; } }
@media (min-width: 576px)  { .grid-card .service-media-image { height: 130px; } }
@media (min-width: 768px)  { .grid-card .service-media-image { height: 140px; } }
@media (min-width: 1024px) { .grid-card .service-media-image { height: 160px; } }
@media (min-width: 1280px) { .grid-card .service-media-image { height: 180px; } }

/* ширина макета */
@media (min-width: 576px)  { .phone { width: 520px; } }
@media (min-width: 768px)  { .phone { width: 700px; } }
@media (min-width: 1024px) { .phone { width: 960px; } }
@media (min-width: 1280px) { .phone { width: 1120px; } }''',
        caption="Скриншот 16 — src/App.css",
    )

    h3(doc, "Скриншот 17 — настройки PWA, Pages и HTTPS")
    p(
        doc,
        "Показать manifest (start_url, display, icons), base в vite.config.ts, "
        "basename в main.tsx, команды build/deploy/certs в package.json. "
        "Назвать конкретные значения: base = /cavi-frontend/, display = "
        "standalone, порт dev-сервера 5173, бэкенд 8000, MinIO 9000.",
    )
    code_block(
        doc,
        r'''// package.json
"build":  "tsc -b && vite build && node scripts/postbuild.mjs",
"deploy": "gh-pages -d dist",
"certs":  "mkcert create-ca && mkcert create-cert"

// vite.config.ts
base: mode === 'production' ? '/cavi-frontend/' : '/'
server: { host: true, https, proxy: { '/api': 'http://127.0.0.1:8000', ... } }

// public/manifest.webmanifest
"start_url": "./", "scope": "./", "display": "standalone"''',
        caption="Скриншот 17 — package.json, vite.config.ts, manifest",
    )

    # ------------------------------------------------------------ 9 диаграмма
    h1(doc, "9. Deployment-диаграмма")
    p(
        doc,
        "На диаграмме показаны все узлы системы: клиент (телефон/ноутбук), "
        "GitHub Pages со статикой, Node.js реверс-прокси с HTTPS, веб-сервис "
        "FastAPI, PostgreSQL, Redis и MinIO. Компоненты фронтенда и бэкенда "
        "помещены внутрь узлов, стрелки показывают протоколы взаимодействия.",
    )
    figure(
        doc,
        ASSETS / "deployment.png",
        "Рисунок 8. Deployment-диаграмма системы CAVI.",
        width_cm=16.5,
    )
    info_table(
        doc,
        ["Узел", "Компоненты", "Протоколы / порты", "Назначение"],
        [
            [
                "Клиент",
                "Браузер, PWA (manifest + SW), SPA React",
                "HTTPS",
                "Просмотр ленты, плитки, добавление, установка PWA",
            ],
            [
                "GitHub Pages",
                "dist/, index.html, JS/CSS, manifest, sw.js",
                "HTTPS",
                "Статический хостинг фронтенда, mock-данные",
            ],
            [
                "Node.js реверс-прокси",
                "Vite dev/preview, HTTPS-терминация, прокси",
                "HTTPS :5173, HTTP к API",
                "Отдаёт SPA и проксирует /api, /static, /media",
            ],
            [
                "FastAPI",
                "REST API, auth, CRUD, лайки",
                "HTTP :8000, OpenAPI",
                "Бизнес-логика и работа с хранилищами",
            ],
            [
                "PostgreSQL",
                "patient_groups, users, likes",
                "SQL, TCP :5432",
                "Основная база данных",
            ],
            [
                "Redis",
                "session:<id>",
                "RESP, TCP :6379",
                "Сессии пользователей, TTL 24 ч",
            ],
            [
                "MinIO",
                "изображения и видео",
                "S3/HTTP :9000",
                "Объектное хранилище медиа",
            ],
        ],
        widths=[3.2, 4.6, 3.6, 4.6],
        font_size=9.5,
    )
    h2(doc, "9.1. API между фронтендом и бэкендом")
    info_table(
        doc,
        ["Метод", "Endpoint", "Назначение"],
        [
            ["POST", "/api/auth/login", "Вход, установка cookie session_id"],
            ["POST", "/api/auth/logout", "Выход, удаление сессии"],
            ["GET", "/api/patient_groups", "Список групп с фильтром age_min/age_max"],
            ["GET", "/api/patient_groups/feed", "Лента: id, next"],
            ["GET", "/api/patient_groups/draft", "Текущий черновик пользователя"],
            ["POST", "/api/patient_groups", "Создание черновика (multipart)"],
            ["PUT", "/api/patient_groups/{id}", "Публикация черновика"],
            ["DELETE", "/api/patient_groups/{id}", "Удаление группы"],
            ["POST", "/api/patient_groups/{id}/like", "Поставить/убрать лайк"],
        ],
        widths=[2.2, 7.0, 6.8],
        font_size=9.5,
    )
    p(
        doc,
        "Фронтенд использует axios с baseURL = '/', поэтому все запросы идут на "
        "тот же origin, что и приложение. В dev/preview их принимает "
        "Node.js-прокси и перенаправляет на FastAPI. На GitHub Pages бэкенда "
        "нет, поэтому для гостя срабатывает mock-фолбэк.",
    )

    # ------------------------------------------------------------ 10 вопросы
    h1(doc, "10. Ответы на контрольные вопросы")
    h2(doc, "10.1. Flux")
    p(
        doc,
        "Flux — это архитектурный шаблон для управления состоянием, "
        "предложенный Facebook. Основная идея — однонаправленный поток данных. "
        "Компоненты:",
    )
    for item in [
        "Action — объект с типом и данными, описывающий событие.",
        "Dispatcher — центральный узел, который принимает action и передаёт его store.",
        "Store — хранит состояние и бизнес-логику, подписывает view на изменения.",
        "View — React-компоненты, которые отображают состояние и создают action.",
    ]:
        bullet(doc, item)
    p(
        doc,
        "Поток: View → Action → Dispatcher → Store → View. В отличие от MVC, "
        "данные не ходят в обе стороны, поэтому поведение проще предсказать. "
        "Redux — упрощённая реализация Flux: один store, вместо dispatcher — "
        "dispatch(), состояние меняют чистые reducer'ы.",
    )

    h2(doc, "10.2. Схема Redux: store, reducer, dispatch, action")
    for item in [
        "Store — единственный источник истины. В проекте создаётся через configureStore({ reducer: { filter, patientGroups, user } }) в src/store/store.ts.",
        "Action — простой объект { type, payload }. В Redux Toolkit actions создаются автоматически в createSlice (например, setAgeRange, resetFilter).",
        "Reducer — чистая функция (state, action) => newState. В toolkit мутации разрешены благодаря Immer, но снаружи состояние неизменяемое.",
        "Dispatch — функция отправки action в store: dispatch(setAgeRange({ ageMin: 40, ageMax: 60 })).",
        "Selector — функция чтения состояния: useAppSelector((state) => state.filter).",
        "Middleware — расширяет dispatch; в проекте используется redux-thunk (createAsyncThunk) для запросов к API.",
    ]:
        bullet(doc, item)
    code_block(
        doc,
        r'''UI event
  └─ dispatch(action)            // setAgeRange({ ageMin: 40, ageMax: 60 })
       └─ reducer(state, action) // filterSlice.reducer
            └─ new store state   // { filter: { ageMin: 40, ageMax: 60 } }
                 └─ useSelector  // компонент перерисовывается''',
        caption="Однонаправленный поток Redux",
    )
    p(
        doc,
        "В проекте: filterSlice хранит ageMin/ageMax; GridPage читает их через "
        "useAppSelector и отправляет setAgeRange; fetchPatientGroups — это "
        "createAsyncThunk, который берёт фильтр из getState() и делает запрос. "
        "Поэтому значения фильтра сохраняются при переходах между страницами.",
    )

    h2(doc, "10.3. Виды нативных приложений")
    info_table(
        doc,
        ["Тип", "Технологии", "Плюсы", "Минусы"],
        [
            [
                "PWA",
                "Web, manifest, Service Worker",
                "Один код, установка, офлайн, HTTPS",
                "Ограниченный доступ к железу, зависимость от браузера",
            ],
            [
                "Tauri",
                "Rust + WebView",
                "Малый размер, безопасность, доступ к ОС",
                "Нужен Rust, WebView зависит от ОС",
            ],
            [
                "Electron",
                "Chromium + Node.js",
                "Зрелость, огромная экосистема",
                "Большой размер, высокое потребление памяти",
            ],
            [
                "Capacitor / Cordova",
                "Web + нативная оболочка",
                "Быстрый перенос веб-приложения на iOS/Android",
                "Плагины, производительность, размер",
            ],
            [
                "React Native",
                "JS/TS + нативные компоненты",
                "Нативная производительность, общий код",
                "Своя экосистема, настройка нативного окружения",
            ],
            [
                "Flutter",
                "Dart + Skia",
                "Единый UI, высокая производительность",
                "Dart, размер приложения",
            ],
            [
                "Нативные (Kotlin/Swift)",
                "Android/iOS SDK",
                "Максимальный доступ к железу и скорости",
                "Дорого, две кодовые базы",
            ],
            [
                ".NET MAUI / Qt",
                "C#/C++",
                "Кроссплатформенность, нативные API",
                "Свой стек, размер и сложность",
            ],
        ],
        widths=[3.0, 3.8, 4.6, 4.6],
        font_size=9,
    )
    p(
        doc,
        "В лабораторной используется PWA: оно не требует магазинов "
        "приложений, устанавливается с сайта, работает офлайн и использует "
        "тот же React-код. Для доступа к специфичному железу (Bluetooth, "
        "файловая система) PWA может уступать Tauri/Electron/нативным "
        "приложениям.",
    )

    h2(doc, "10.4. GitHub Pages")
    p(
        doc,
        "GitHub Pages — сервис статического хостинга из репозитория GitHub. "
        "Публикация возможна из ветки (например, gh-pages) или через GitHub "
        "Actions. Сайт доступен по HTTPS, поддерживает свой домен. Ограничения: "
        "нет серверного кода и БД, только статика; для SPA нужен base path и "
        "404.html; размер репозитория и трафик ограничены. В работе Pages "
        "используется для показа фронтенда с mock-данными, а бэкенд остаётся "
        "локальным.",
    )

    # ------------------------------------------------------------ 11 инструкция
    h1(doc, "11. Пошаговая инструкция для телефона")
    h2(doc, "11.1. Публикация на GitHub Pages")
    for step in [
        "Откройте терминал в папке проекта: cd C:\\code\\cavi-frontend.",
        "Соберите проект: npm run build. В dist появятся 404.html и .nojekyll.",
        "Опубликуйте: npm run deploy. gh-pages создаст/обновит ветку gh-pages.",
        "В GitHub откройте Settings → Pages. Source: Deploy from a branch, Branch: gh-pages, Folder: / (root). Save.",
        "Через 1–3 минуты откройте https://davayobnimu2022.github.io/cavi-frontend/ на ноутбуке.",
        "Если репозиторий форкнут, замените имя в vite.config.ts (repoName) и опубликуйте заново.",
    ]:
        numbered(doc, step)
    p(
        doc,
        "Типовые ошибки gh-pages и их исправление:",
        indent=False,
    )
    for item in [
        "RPC failed; curl 55 / Connection was aborted — обрыв сети при отправке ~5 МБ видео. Выполните git config --global http.postBuffer 524288000 и git config --global http.version HTTP/1.1, затем повторите npm run deploy.",
        "a branch named 'gh-pages' already exists — устаревший кэш gh-pages. Выполните npx gh-pages-clean и повторите npm run deploy (при необходимости git branch -D gh-pages).",
        "Сайт открывается, но 404 — в Settings → Pages не выбран источник gh-pages. Выберите Deploy from a branch → gh-pages → / (root) и нажмите Save.",
        "Изменения не появились — подождите 1–3 минуты, обновите страницу с Ctrl+F5; проверьте, что деплой завершился словом Published.",
    ]:
        bullet(doc, item)

    h2(doc, "11.2. Установка PWA на телефон")
    h3(doc, "Android (Chrome)")
    for step in [
        "Подключите телефон к той же Wi-Fi-сети, что и ноутбук (для Pages не обязательно, нужен интернет).",
        "Откройте в Chrome ссылку https://davayobnimu2022.github.io/cavi-frontend/.",
        "Нажмите ⋮ (меню) → «Установить приложение» (или «Добавить на главный экран»).",
        "Подтвердите — на рабочем столе появится иконка CAVI.",
        "Откройте иконку: приложение запустится без адресной строки.",
    ]:
        numbered(doc, step)
    h3(doc, "iPhone (Safari)")
    for step in [
        "Откройте ссылку в Safari.",
        "Нажмите кнопку «Поделиться» (квадрат со стрелкой).",
        "Выберите «На экран «Домой»» → «Добавить».",
        "Запустите иконку CAVI с домашнего экрана.",
    ]:
        numbered(doc, step)

    h2(doc, "11.3. Демонстрация сохранения фильтра (скриншоты 3–6)")
    for step in [
        "Откройте PWA → «Плитка».",
        "Поставьте «От» = 40, «До» = 60, нажмите «Применить». Сделайте скриншот 3.",
        "Сделайте скриншот 4 — отфильтрованные карточки.",
        "Нажмите на карточку — откроется «Лента» (Подробнее). Скриншот 5.",
        "Нажмите «Назад» или вкладку «Плитка» — фильтр 40–60 сохранился. Скриншот 6.",
    ]:
        numbered(doc, step)

    h2(doc, "11.4. Локальный бэкенд по IP с HTTPS (скриншоты 8–14)")
    for step in [
        "Запустите бэкенд: docker compose up -d, затем python main.py (FastAPI на 127.0.0.1:8000).",
        "В папке фронтенда один раз выполните npm run certs (появятся ca.crt, cert.crt, cert.key).",
        "Запустите npm run dev. Vite поднимется на https://0.0.0.0:5173/ и покажет Network-адрес.",
        "На ноутбуке выполните ipconfig и запомните IPv4 (например, 192.168.31.118). Скриншот 8.",
        "На телефоне откройте https://192.168.31.118:5173/. Скриншот 9.",
        "Если браузер ругается на сертификат: «Дополнительно» → «Перейти на сайт» (или установите ca.crt).",
        "Если аккаунта нет, зарегистрируйте его в Swagger: http://127.0.0.1:8000/docs → POST /api/auth/register → username/password → Execute. Демо-аккаунт: student7 / student123.",
        "Войдите под пользователем бэкенда. Скриншот 10 — «Плитка» без mock.",
        "Откройте «Ленту», поставьте лайк. Скриншот 11.",
        "Откройте «Добавление». Скриншот 12.",
        "Покажите терминал с npm run certs и фрагмент vite.config.ts. Скриншот 13.",
        "Нажмите замок в браузере → сведения о сертификате. Скриншот 14.",
    ]:
        numbered(doc, step)
    p(
        doc,
        "Если телефон не открывает сайт: проверьте, что он в той же сети; "
        "разрешите Node.js в брандмауэре Windows для частной сети; проверьте, "
        "что в адресе https, а не http. Если порт 5173 занят, Vite выберет "
        "следующий свободный порт (например, 5174) — используйте Network-адрес, "
        "который он напечатал в консоли. Если IP ноутбука изменился (DHCP), "
        "получите новый командой ipconfig.",
    )

    h2(doc, "11.5. Установка локального CA на компьютер и телефон (обязательно)")
    for step in [
        "Найдите файл ca.crt в корне проекта (создан npm run certs).",
        "Windows: двойной щелчок по ca.crt → «Установить сертификат» → Current User → «Поместить все сертификаты в следующее хранилище» → Browse → Trusted Root Certification Authorities → OK → Next → Finish → Yes.",
        "Полностью закройте все окна браузера (или перезапустите компьютер) и откройте https://localhost:5173/.",
        "Передайте ca.crt на телефон (USB, почта, облако).",
        "Android: Настройки → Безопасность → Шифрование и учётные данные → Установить сертификат → Сертификат ЦС. Выберите ca.crt.",
        "iPhone: откройте ca.crt → Разрешить → Настройки → Основные → Об этом устройстве → Доверие сертификатам → включите полное доверие для Test CA.",
        "Перезапустите браузер и откройте https://<IP>:5173/ — ошибка ERR_SSL_PROTOCOL_ERROR и предупреждение должны исчезнуть.",
    ]:
        numbered(doc, step)
    p(
        doc,
        "Никогда не публикуйте ca.key и cert.key. Они уже добавлены в "
        ".gitignore. В отчёт вставляйте только публичные ca.crt/cert.crt или "
        "скриншот без приватных ключей.",
    )

    h2(doc, "11.6. Сценарий показа преподавателю (5–7 минут)")
    p(
        doc,
        "Подготовка до показа: бэкенд запущен (docker compose up -d, python "
        "main.py), фронтенд запущен через npm run dev, телефон и ноутбук в "
        "одной Wi-Fi-сети, ca.crt установлен на телефоне, на ноутбуке открыты "
        "Word-отчёт и GitHub Pages. На телефоне и ноутбуке войдите одним и тем "
        "же пользователем student7 / student123 — тогда лайк будет виден как "
        "заполненное сердце, а не только как число.",
    )
    for step in [
        "1. GitHub Pages и PWA (1 мин). На телефоне откройте https://davayobnimu2022.github.io/cavi-frontend/, покажите mock-карточки. Нажмите «Поделиться»/меню → «Установить приложение» или «На экран Домой», запустите иконку CAVI.",
        "2. Адаптивность (1 мин). На ноутбуке откройте «Плитка», покажите 4–5 колонок. Сузьте окно до 400–500 px — колонок станет 2, карточки и форма перестроятся. На телефоне покажите ту же плитку.",
        "3. Фильтр (1 мин). На «Плитке» поставьте «От» = 40, «До» = 60, нажмите «Применить». Откройте карточку, вернитесь назад — фильтр 40–60 сохранился.",
        "4. HTTPS и бэкенд (1 мин). На телефоне откройте https://192.168.31.118:5173/ (IP замените на свой). Покажите замок и сертификат Test CA. Войдите student7 / student123.",
        "5. Главное задание (2 мин). На телефоне в «Ленте» нажмите сердце — счётчик увеличится, сердце станет заполненным. Запомните название группы. На ноутбуке откройте «Плитку», обновите страницу (F5) и покажите, что у этой карточки выросло число лайков. Нажмите на карточку — откроется «Лента» с этой группой, сердце заполнено, счётчик совпадает с телефоном.",
        "6. Отчёт и код (1 мин). Покажите Word-отчёт (17 скриншотов, deployment-диаграмма), ветку lab7 на GitHub, ветку gh-pages и настройку Settings → Pages. Назовите изменения: manifest, Service Worker, 404.html, base/basename, адаптивные брейкпоинты, Vite-прокси и HTTPS.",
    ]:
        numbered(doc, step)

    h2(doc, "11.7. Как делать скриншоты")
    for item in [
        "Android: одновременно нажмите кнопку питания и «Громкость −»; скриншот появится в галерее.",
        "iPhone: кнопка питания + «Громкость +»; скриншот в «Фото».",
        "Windows: Win+Shift+S — выделение области; сохраните в docs/assets/lab7/.",
        "Для страницы кода: откройте файл в VS Code и сделайте снимок окна (Alt+PrintScreen).",
    ]:
        bullet(doc, item)
    p(
        doc,
        "Вставляйте скриншоты в отчёт вместо пустых рамок: выделите рамку, "
        "удалите её и выполните Вставка → Рисунки. Подпись «Рисунок N» уже "
        "подготовлена.",
    )

    # ------------------------------------------------------------ 12 вывод
    h1(doc, "12. Вывод")
    p(
        doc,
        "В ходе лабораторной работы фронтенд CAVI был превращён в PWA: "
        "добавлены manifest, иконки и Service Worker, настроены base и "
        "basename для GitHub Pages, создан 404.html для SPA-маршрутов. "
        "Приложение опубликовано на Pages и работает с mock-данными, а при "
        "локальном запуске — с реальным бэкендом через Node.js-прокси. "
        "Настроен HTTPS с локальным сертификатом mkcert, что позволило "
        "открывать приложение с телефона по IP ноутбука и использовать "
        "Service Worker. Добавлена адаптивность: плитка перестраивается с 2 до "
        "5 колонок, размеры карточек и ширина формы меняются на брейкпоинтах "
        "420/576/768/1024/1280 px. Фильтр хранится в Redux и сохраняется при "
        "переходах между страницами.",
    )

    # ------------------------------------------------------------ приложение
    h1(doc, "Приложение А. Шпаргалка команд")
    code_block(
        doc,
        r'''# установка зависимостей
npm install

# локальная разработка (HTTP, http://localhost:5173/)
npm run dev

# HTTPS + доступ по IP (после npm run certs)
npm run certs
npm run dev

# проверки
npm run typecheck
npm run lint

# сборка и публикация на GitHub Pages
npm run build
npm run deploy

# предпросмотр production-сборки (http://localhost:4173/cavi-frontend/)
npm run preview''',
        caption="Основные команды",
    )
    p(
        doc,
        "Полезные адреса: GitHub Pages — "
        "https://davayobnimu2022.github.io/cavi-frontend/; локально — "
        "http://localhost:5173/; локально с HTTPS — https://<IP>:5173/; "
        "бэкенд — http://127.0.0.1:8000/docs.",
    )

    doc.save(OUT)
    print(f"saved: {OUT}")


if __name__ == "__main__":
    build()
