#!/usr/bin/env python3
"""Convert a Markdown document to a paginated, styled PDF.

Requirements: Python 3.10+, Pandoc (https://pandoc.org/installing.html),
and ReportLab (python3 -m pip install reportlab).
Usage: python3 generate_pdf.py [input.md] [output.pdf]
Supports standard headings, paragraphs, links, lists, blockquotes, pipe
tables, and code blocks. Pandoc parses Markdown; ReportLab lays out PDF.
"""
import argparse
import html
import json
import shutil
import subprocess
from pathlib import Path

try:
    from reportlab.lib import colors
    from reportlab.lib.styles import ParagraphStyle
    from reportlab.lib.pagesizes import letter
    from reportlab.platypus import (
        SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, HRFlowable,
        ListFlowable, ListItem, Preformatted, PageBreak,
    )
except ImportError as exc:
    raise SystemExit("Install ReportLab: python3 -m pip install reportlab") from exc

NAVY = "#173B58"
TEAL = "#0F766E"
INK = "#263847"
MUTED = "#526779"
GRAY = "#E8EFF4"
LINE = "#CCD9E2"
BODY = ParagraphStyle("Body", fontName="Helvetica", fontSize=10.5, leading=13.5,
                      textColor=colors.HexColor(INK), spaceAfter=5)
TITLE = ParagraphStyle("Title", parent=BODY, fontName="Helvetica-Bold", fontSize=24,
                       leading=28, textColor=colors.HexColor(NAVY), spaceAfter=12,
                       keepWithNext=True)
H2 = ParagraphStyle("H2", parent=BODY, fontName="Helvetica-Bold", fontSize=16,
                    leading=19, textColor=colors.HexColor(NAVY),
                    spaceBefore=10, spaceAfter=5, keepWithNext=True)
H3 = ParagraphStyle("H3", parent=BODY, fontName="Helvetica-Bold", fontSize=12,
                    leading=15, textColor=colors.HexColor(TEAL),
                    spaceBefore=7, spaceAfter=4, keepWithNext=True)
QUOTE = ParagraphStyle("Quote", parent=BODY, leftIndent=12, rightIndent=8,
                       borderColor=colors.HexColor(TEAL), borderWidth=1,
                       borderPadding=8, backColor=colors.HexColor("#E7F4F0"),
                       spaceBefore=4, spaceAfter=9)
CELL = ParagraphStyle("Cell", parent=BODY, fontSize=9.4, leading=12, spaceAfter=0)
CELL_HEAD = ParagraphStyle("CellHead", parent=CELL, fontName="Helvetica-Bold",
                           textColor=colors.white)
SMALL = ParagraphStyle("SmallCell", parent=CELL, fontSize=8.2, leading=10)
SMALL_HEAD = ParagraphStyle("SmallHead", parent=SMALL, fontName="Helvetica-Bold",
                            textColor=colors.white)

def esc(s):
    # Normalize typographic dashes to the most portable character.
    return html.escape(s.replace("–", "-").replace("—", "-").replace("‑", "-"), quote=True)

def inline(nodes):
    out = []
    for n in nodes:
        t, c = n["t"], n.get("c")
        if t == "Str":
            out.append(esc(c))
        elif t in ("Space", "SoftBreak"):
            out.append(" ")
        elif t == "LineBreak":
            out.append("<br/>")
        elif t in ("Strong", "Emph", "Underline", "Strikeout"):
            tag = {"Strong":"b","Emph":"i","Underline":"u","Strikeout":"strike"}[t]
            out.append(f"<{tag}>{inline(c)}</{tag}>")
        elif t == "Code":
            out.append(f'<font name="Courier">{esc(c[1])}</font>')
        elif t == "Link":
            label, target = inline(c[1]), c[2][0]
            # Keep relative links as visible file references; external links are clickable.
            if target.startswith(("https://","http://","mailto:")):
                out.append(f'<link href="{esc(target)}" color="#1D5FA8"><u>{label}</u></link>')
            else:
                out.append(f'{label} (<font name="Courier">{esc(target)}</font>)')
        elif t in ("Span", "Cite"):
            out.append(inline(c[-1]))
        elif t == "Quoted":
            out.append('"' + inline(c[1]) + '"')
        elif t == "Image":
            out.append(inline(c[1]))
        elif t == "Math":
            out.append(esc(c[1]))
        else:
            raise ValueError(f"Unsupported inline Markdown element: {t}")
    return "".join(out)

def cell_text(cell):
    return "<br/>".join(inline(b["c"]) for b in cell[4] if b["t"] in ("Para", "Plain"))

def table_flow(block, width):
    _, _, colspec, head, bodies, foot = block["c"]
    n = len(colspec)
    rows = head[1] + [r for body in bodies for r in body[2] + body[3]] + foot[1]
    # Pandoc cells use row/column spans; this guide contains ordinary pipe tables.
    if any(cell[2] != 1 or cell[3] != 1 for row in rows for cell in row[1]):
        raise ValueError("Tables with merged cells are not supported.")
    hrows = len(head[1])
    compact = n >= 7
    data = []
    for i,row in enumerate(rows):
        style = (SMALL_HEAD if compact else CELL_HEAD) if i < hrows else (SMALL if compact else CELL)
        data.append([Paragraph(cell_text(c) or " ", style) for c in row[1]])
    if n == 9:
        # The scenario matrix contains 7 numeric capacity columns and two labels.
        weights = [0.17,0.106,0.084,0.078,0.078,0.105,0.078,0.075,0.226]
        total = sum(weights)
        weights = [v/total for v in weights]
    elif n == 2:
        weights = [0.30,0.70]
    elif n == 3:
        weights = [0.23,0.29,0.48]
    elif n == 4:
        weights = [0.25]*4
    else:
        weights = [1/n]*n
    worksheet = n == 4 and any(not cell_text(c) for row in rows[hrows:] for c in row[1])
    row_heights = [None]*len(data)
    if worksheet:
        row_heights[hrows:] = [40]*(len(data)-hrows)
    table=Table(data,colWidths=[width*w for w in weights],rowHeights=row_heights,
                repeatRows=hrows,hAlign="LEFT",splitByRow=1)
    table.setStyle(TableStyle([
        ("BACKGROUND",(0,0),(-1,hrows-1),colors.HexColor(NAVY)),
        ("ROWBACKGROUNDS",(0,hrows),(-1,-1),[colors.white,colors.HexColor("#F4F7FA")]),
        ("VALIGN",(0,0),(-1,-1),"TOP"),
        ("TOPPADDING",(0,0),(-1,-1),4),
        ("BOTTOMPADDING",(0,0),(-1,-1),4),
        ("LEFTPADDING",(0,0),(-1,-1),4 if compact else 7),
        ("RIGHTPADDING",(0,0),(-1,-1),4 if compact else 7),
        ("LINEBELOW",(0,hrows-1),(-1,hrows-1),0.6,colors.HexColor(NAVY)),
        ("LINEBELOW",(0,hrows),(-1,-1),0.35,colors.HexColor(LINE)),
    ]))
    return [table,Spacer(1,9)]

def blocks_to_flowables(blocks,width):
    flow=[]
    for b in blocks:
        t,c=b["t"],b.get("c")
        if t in ("Para","Plain"):
            flow.append(Paragraph(inline(c), BODY))
        elif t=="Header":
            level,_,parts=c
            flow.append(Paragraph(inline(parts), TITLE if level==1 else H2 if level==2 else H3))
        elif t=="BlockQuote":
            text="<br/>".join(inline(x["c"]) for x in c if x["t"] in ("Para","Plain"))
            flow.extend([Spacer(1,10), Paragraph(text,QUOTE), Spacer(1,8)])
        elif t in ("OrderedList","BulletList"):
            ordered=t=="OrderedList"
            items=c[1] if ordered else c
            children=[ListItem(blocks_to_flowables(item,width-18),leftIndent=14) for item in items]
            flow.append(ListFlowable(children,bulletType="1" if ordered else "bullet",
                                     start=c[0][0] if ordered else None,
                                     leftIndent=18,bulletFontName="Helvetica",
                                     bulletFontSize=9,spaceAfter=5))
        elif t=="Table":
            flow.extend(table_flow(b,width))
        elif t=="RawBlock" and c[0]=="html" and c[1].strip()=="<!-- pagebreak -->":
            flow.append(PageBreak())
        elif t=="HorizontalRule":
            flow.append(HRFlowable(width="100%",color=colors.HexColor(LINE),spaceBefore=8,spaceAfter=8))
        elif t=="CodeBlock":
            flow.append(Preformatted(c[1],ParagraphStyle("Code",parent=BODY,fontName="Courier",fontSize=9)))
        else:
            raise ValueError(f"Unsupported Markdown block: {t}")
    return flow

def make_pdf(source, output):
    if not shutil.which("pandoc"):
        raise SystemExit("Pandoc is required: https://pandoc.org/installing.html")
    doc=json.loads(subprocess.check_output(["pandoc",str(source),"-f","markdown+pipe_tables","-t","json"],text=True))
    output.parent.mkdir(parents=True,exist_ok=True)
    pdf=SimpleDocTemplate(str(output),pagesize=letter,leftMargin=42,rightMargin=42,
                          topMargin=42,bottomMargin=40,title=source.stem.replace("_"," "),
                          author="Christopher M. Judd")
    def draw_footer(canvas, _doc):
        canvas.setStrokeColor(colors.HexColor(LINE))
        canvas.line(42,29,570,29)
        canvas.setFillColor(colors.HexColor(MUTED))
        canvas.setFont("Helvetica",8.5)
        canvas.drawString(42,17,"Christopher M. Judd  |  Instructor resource")
        canvas.drawRightString(570,17,str(canvas.getPageNumber()))
    pdf.build(blocks_to_flowables(doc["blocks"],pdf.width),onFirstPage=draw_footer,onLaterPages=draw_footer)
    print(f"PDF generated: {output}")

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    default=Path(__file__).resolve().parent / "AI_Software_Delivery_TOC_Instructor_Guide.md"
    parser.add_argument("input",nargs="?",type=Path,default=default)
    parser.add_argument("output",nargs="?",type=Path)
    args=parser.parse_args()
    if not args.input.is_file():
        parser.error(f"input file not found: {args.input}")
    make_pdf(args.input,args.output or args.input.with_suffix(".pdf"))

if __name__=="__main__":
    main()
