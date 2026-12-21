# /// script
# requires-python = ">=3.12"
# dependencies = ["reportlab==4.4.4", "pypdf==6.1.1"]
# ///
"""Genera los dos PDF del CV en public/. Uso: uv run scripts/cv/generar.py

Falla si un CV no cabe en una página o si su texto no se puede extraer: los
filtros automáticos de candidaturas leen el texto, no la imagen.
"""

from pathlib import Path

from contenido import EN, ES
from pypdf import PdfReader
from reportlab.lib.colors import HexColor
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import mm
from reportlab.platypus import HRFlowable, Paragraph, SimpleDocTemplate, Table, TableStyle

PUBLIC = Path(__file__).resolve().parents[2] / "public"
MARGEN = 16 * mm
ANCHO = A4[0] - 2 * MARGEN - 12  # el marco de ReportLab deja 6 pt por lado
AZUL, TINTA, GRIS = HexColor("#1d4ed8"), HexColor("#18181b"), HexColor("#52525b")


def estilo(nombre: str, **kw) -> ParagraphStyle:
    base = {"fontName": "Helvetica", "fontSize": 9.2, "leading": 12, "textColor": TINTA}
    return ParagraphStyle(nombre, **(base | kw))


NOMBRE = estilo("nombre", fontName="Helvetica-Bold", fontSize=20, leading=24)
TITULAR = estilo("titular", fontSize=11.5, leading=15, textColor=AZUL)
META = estilo("meta", fontSize=8.8, textColor=GRIS)
RESUMEN = estilo("resumen", spaceBefore=5)
SECCION = estilo("seccion", fontName="Helvetica-Bold", fontSize=10.5, leading=13, textColor=AZUL, spaceBefore=8)
PUESTO = estilo("puesto", fontSize=9.6)
FECHAS = estilo("fechas", fontSize=8.8, textColor=GRIS, alignment=2)
PUNTO = estilo("punto", leftIndent=10, bulletIndent=1, spaceBefore=1.2)
LINEA = estilo("linea", spaceBefore=1.5)


def cabecera(e: dict) -> Table:
    izquierda = Paragraph(f'<b>{e["titulo"].replace("&", "&amp;")}</b> · {e["donde"]}', PUESTO)
    tabla = Table([[izquierda, Paragraph(e["fechas"], FECHAS)]], colWidths=[ANCHO - 34 * mm, 34 * mm])
    tabla.setStyle(
        TableStyle(
            [
                ("LEFTPADDING", (0, 0), (-1, -1), 0),
                ("RIGHTPADDING", (0, 0), (-1, -1), 0),
                ("TOPPADDING", (0, 0), (-1, -1), 4),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 0),
                ("VALIGN", (0, 0), (-1, -1), "TOP"),
            ]
        )
    )
    return tabla


def generar(cv: dict) -> Path:
    destino = PUBLIC / cv["archivo"]
    doc = SimpleDocTemplate(
        str(destino),
        pagesize=A4,
        leftMargin=MARGEN,
        rightMargin=MARGEN,
        topMargin=13 * mm,
        bottomMargin=11 * mm,
        title=cv["titulo"],
        author="Víctor Prim Romero",
        lang=cv["lang"],
        invariant=1,  # mismo contenido, mismos bytes: sin ruido en git
    )
    piezas = [
        Paragraph("Víctor Prim Romero", NOMBRE),
        Paragraph(cv["titular"], TITULAR),
        Paragraph(cv["contacto"], META),
        Paragraph(cv["lugar"], META),
        Paragraph(cv["resumen"], RESUMEN),
    ]
    for titulo, entradas in cv["secciones"]:
        piezas += [
            Paragraph(titulo, SECCION),
            HRFlowable(width="100%", thickness=0.6, color=AZUL, spaceBefore=1, spaceAfter=1),
        ]
        for e in entradas:
            if "linea" in e:
                piezas.append(Paragraph(e["linea"], LINEA))
                continue
            piezas.append(cabecera(e))
            piezas += [Paragraph(p, PUNTO, bulletText="•") for p in e["puntos"]]
    doc.build(piezas)

    paginas = PdfReader(destino).pages
    texto = " ".join(paginas[0].extract_text().split())
    if len(paginas) != 1:
        raise SystemExit(f"{destino.name}: {len(paginas)} páginas; tiene que caber en una")
    if "@@" in texto:
        raise SystemExit(f"{destino.name}: queda una cifra sin rellenar")
    for clave in ("Víctor Prim Romero", "vprimromero@gmail.com", "FastAPI", "C1"):
        if clave not in texto:
            raise SystemExit(f"{destino.name}: «{clave}» no se puede extraer del PDF")
    return destino


if __name__ == "__main__":
    for cv in (ES, EN):
        print(generar(cv))
