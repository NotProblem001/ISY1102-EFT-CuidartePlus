"""Formato del informe: Arial 14 en títulos, Arial 11 en el cuerpo, interlineado 1,5 y márgenes de 2,54 cm."""
from docx import Document
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH as AL
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt, RGBColor
from PIL import Image
import pathlib

QA = pathlib.Path(__file__).parent.parent
NEGRO, AZ, TX, ANCHO = RGBColor(0, 0, 0), RGBColor(0x24, 0x1A, 0x61), RGBColor(0, 0, 0), 15.92  # colores de la plantilla ERS
d = Document(); s = d.sections[0]
s.page_width, s.page_height = Cm(21), Cm(29.7)
for m in ("left_margin", "right_margin", "top_margin", "bottom_margin"): setattr(s, m, Cm(2.54))

def el(tag, **kw):
    e = OxmlElement(tag)
    for a, v in kw.items(): e.set(qn("w:" + a), v)
    return e

def fuente(st, pt, bold=False, color=None):
    st.font.name = "Arial"; st.font.size = Pt(pt); st.font.bold = bold; st.font.italic = False
    f = st.element.get_or_add_rPr().find(qn("w:rFonts"))
    for a in ("w:asciiTheme", "w:hAnsiTheme", "w:eastAsiaTheme", "w:cstheme"): f.attrib.pop(qn(a), None)
    for a in ("w:ascii", "w:hAnsi", "w:cs", "w:eastAsia"): f.set(qn(a), "Arial")
    if color is not None: st.font.color.rgb = color

S = d.styles
fuente(S["Normal"], 11); S["Normal"].paragraph_format.line_spacing = 1.5; S["Normal"].paragraph_format.space_after = Pt(8)
for l in S.element.iter(qn("w:lang")): l.set(qn("w:val"), "es-CL")
for n, col in (("Heading 1", NEGRO), ("Heading 2", NEGRO)):
    fuente(S[n], 14, True, col); pf = S[n].paragraph_format
    pf.space_before, pf.space_after, pf.keep_with_next, pf.line_spacing = Pt(16), Pt(8), True, 1.15
fuente(S["Caption"], 9, False, RGBColor(0x40, 0x4A, 0x52)); S["Caption"].paragraph_format.line_spacing = 1.0
fuente(S["List Bullet"], 11); S["List Bullet"].paragraph_format.space_after = Pt(4)

for n, ind in (("toc 1", 0), ("toc 2", .5)):
    t_ = S.add_style(n, 1, builtin=True); t_.base_style = S["Normal"]; pf = t_.paragraph_format; pf.line_spacing, pf.space_after, pf.left_indent = 1.0, Pt(3.2), Cm(ind)
    if ind == 0: t_.font.bold = True; t_.font.all_caps = True
    pf.tab_stops.add_tab_stop(Cm(ANCHO), 2, 1)

def campo(p, instr, txt="1"):
    for t in ("begin", "instr", "separate", "txt", "end"):
        r = p.add_run()
        if t == "txt": r.text = txt
        elif t == "instr": e = OxmlElement("w:instrText"); e.set(qn("xml:space"), "preserve"); e.text = instr; r._r.append(e)
        else: r._r.append(el("w:fldChar", fldCharType=t))

def rico(p, t):
    for i, x in enumerate(t.split("**")):
        if x: p.add_run(x).bold = True if i % 2 else None
    return p

def H(t, n=1):
    u = d.paragraphs[-1]._p  # el espacio tras una tabla puede crear una página en blanco antes de la sección
    if n == 1 and d.element.body[-2] is u and not d.paragraphs[-1].text: d.element.body.remove(u)
    d.add_heading(t, n).paragraph_format.page_break_before = n == 1
def P(t): p = rico(d.add_paragraph(), t); p.alignment = AL.JUSTIFY; return p
def L(*items):
    for t in items: rico(d.add_paragraph(style="List Bullet"), t)

NT = {"Tabla": 0, "Figura": 0}
def leyenda(k, t, antes):
    NT[k] += 1; p = d.add_paragraph(style="Caption"); p.add_run(f"{k} ").bold = True; campo(p, f"SEQ {k} \\* ARABIC", str(NT[k])); p.add_run(". " + t)
    pf = p.paragraph_format; pf.keep_with_next = antes; pf.space_before, pf.space_after = Pt(8 if antes else 3), Pt(4 if antes else 12)
    if not antes: p.alignment = AL.CENTER

VERDE, ROJO, AMAR, GRIS = "DDEFE4", "F6D5D1", "FBEFC8", "E8EDF0"
COL = {"APROBADO": VERDE, "Cumple": VERDE, "Corregido": VERDE, "FALLIDO": ROJO, "No cumple": ROJO, "Persiste": ROJO, "Crítica": "F2B8B1", "Alta": "F9D9C4", "Media": AMAR, "Baja": GRIS, "Parcial": AMAR, "No ejecutado": GRIS}
def tabla(titulo, cab, filas, anchos, pt=8.5):
    if titulo: leyenda("Tabla", titulo, True)
    k = ANCHO / sum(anchos); t = d.add_table(1, len(cab)); t.style = "Table Grid"; t.alignment = WD_TABLE_ALIGNMENT.CENTER; t.autofit = False
    b = el("w:tblBorders"); t._tbl.tblPr.append(b)
    for a in ("top", "left", "bottom", "right", "insideH", "insideV"): b.append(el("w:" + a, val="single", sz="4", color="8EAADB"))
    for i, a in enumerate(anchos): t.columns[i].width = Cm(a * k)
    def poner(c, x, i, cab_=False):
        x = str(x); c.width = Cm(anchos[i] * k); p = c.paragraphs[0]; pf = p.paragraph_format; pf.line_spacing, pf.space_after, pf.space_before = 1.05, Pt(2), Pt(2); rico(p, x)
        for r in p.runs:
            r.font.size = Pt(pt); r.font.color.rgb = TX
            if cab_ or i == 0: r.font.bold = True
        col = "B4C6E7" if cab_ else COL.get(x) or ("D9E2F3" if i == 0 else None)
        if col: c._tc.get_or_add_tcPr().append(el("w:shd", val="clear", color="auto", fill=col))
    for i, x in enumerate(cab): poner(t.rows[0].cells[i], x, i, True)
    t.rows[0]._tr.get_or_add_trPr().append(el("w:cantSplit")); t.rows[0]._tr.get_or_add_trPr().append(el("w:tblHeader"))
    for f in filas:
        assert len(f) == len(cab), f
        r = t.add_row(); r._tr.get_or_add_trPr().append(el("w:cantSplit"))
        for i, x in enumerate(f): poner(r.cells[i], x, i)
    for r in t.rows[:-1] if len(filas) <= 12 else t.rows[:2]:
        for c in r.cells: c.paragraphs[0].paragraph_format.keep_with_next = True
    aire()

def _img(p, ruta, titulo, ancho, alto, rec):
    im = Image.open(QA / ruta).convert("RGB"); w, h = im.size
    im = im.crop((int(rec[0] * w), int(rec[1] * h), int(rec[2] * w), int(rec[3] * h)))
    if im.width > 1900: im = im.resize((1900, round(im.height * 1900 / im.width)))
    if alto and ancho * im.height / im.width > alto: ancho = alto * im.width / im.height
    tmp = QA / "informe" / "_tmp.png"; im.save(tmp, optimize=True)
    p.alignment = AL.CENTER; pf = p.paragraph_format; pf.keep_with_next = True; pf.line_spacing = 1.0; pf.space_after = Pt(2)
    p.add_run().add_picture(str(tmp), width=Cm(ancho))._inline.docPr.set("descr", titulo); tmp.unlink()

def figura(ruta, titulo, ancho=ANCHO, alto=None, recorte=(0, 0, 1, 1)):
    _img(d.add_paragraph(), ruta, titulo, ancho, alto, recorte); leyenda("Figura", titulo, False)

def par(a, b, titulo, alto=7.2):
    t = d.add_table(1, 2); t.alignment = WD_TABLE_ALIGNMENT.CENTER
    for c, (ruta, rec) in zip(t.rows[0].cells, (a, b)): _img(c.paragraphs[0], ruta, titulo, 7.8, alto, rec)
    leyenda("Figura", titulo, False)

def aire():
    pf = d.add_paragraph().paragraph_format; pf.line_spacing, pf.space_after = Pt(8), Pt(0)

def codigo(t):
    ls = t.strip("\n").split("\n")
    for i, l in enumerate(ls):
        p = d.add_paragraph(); pf = p.paragraph_format; pf.line_spacing, pf.space_after, pf.left_indent, pf.keep_with_next = 1.0, Pt(0), Cm(.4), i < len(ls) - 1
        r = p.add_run(l or " "); r.font.name = "Consolas"; r.font.size = Pt(8.5)
        p._p.get_or_add_pPr().append(el("w:shd", val="clear", color="auto", fill="F3F5F7"))
    aire()

def centrado(t, pt=11, b=False, ant=0, color=None):
    p = d.add_paragraph(); p.alignment = AL.CENTER; p.paragraph_format.space_before = Pt(ant); r = p.add_run(t); r.font.size = Pt(pt); r.bold = b
    if color is not None: r.font.color.rgb = color

def encabezado(proyecto, titulo):
    """Encabezado de la plantilla ERS: logo, nombre del documento y página, con línea inferior."""
    t = s.header.add_table(1, 3, Cm(ANCHO)); t.autofit = False
    b = el("w:tblBorders"); b.append(el("w:bottom", val="single", sz="4", color="292929")); t._tbl.tblPr.append(b)
    for c, a in zip(t.rows[0].cells, (3.6, 9.4, 2.92)): c.width = Cm(a); c.vertical_alignment = 1; c.paragraphs[0].paragraph_format.line_spacing = 1.0; c.paragraphs[0].paragraph_format.space_after = Pt(3)
    a, m, z = (c.paragraphs[0] for c in t.rows[0].cells)
    a.add_run().add_picture(str(QA / "informe" / "logo-duoc.png"), width=Cm(2.9))._inline.docPr.set("descr", "Duoc UC, Escuela de Informática y Telecomunicaciones")
    m.alignment = AL.CENTER; x = m.add_run(proyecto + " "); x.bold = True; x.font.color.rgb = AZ; m.add_run(titulo)
    z.alignment = AL.RIGHT; z.add_run("Pág. "); campo(z, "PAGE")
    for p in (m, z):
        for x in p.runs: x.font.size = Pt(10)
    for x in z.runs: x.font.color.rgb = AZ
    p = s.header.paragraphs[0]; s.header._element.remove(p._p); s.header._element.append(p._p); p.paragraph_format.line_spacing = Pt(4); p.paragraph_format.space_after = Pt(0)
    s.header_distance = Cm(1.2); s.different_first_page_header_footer = True
