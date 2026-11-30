"""Exporteer de basisroute uit SCRIPT.md naar Word. Vereist python-docx.

Na export: render en controleer de pagina's vóór verspreiding.
"""
from pathlib import Path
from docx import Document
from docx.shared import Pt, Cm, RGBColor
R=Path(__file__).resolve().parents[1]
# Readable Word companion for the core day; all optional source text remains in SCRIPT.md.
md=(R/'trainer/SCRIPT.md').read_text().split('## Verdieping en naslag')[0]
doc=Document(); sec=doc.sections[0];sec.top_margin=Cm(2);sec.bottom_margin=Cm(2);sec.left_margin=Cm(2.2);sec.right_margin=Cm(2.2)
for name in ['Normal','Title','Heading 1','Heading 2','Heading 3']:
 st=doc.styles[name];st.font.name='Arial';st.font.color.rgb=RGBColor(0,0,0)
doc.styles['Normal'].font.size=Pt(10.5);doc.styles['Normal'].paragraph_format.space_after=Pt(6)
doc.styles['Heading 1'].font.size=Pt(15);doc.styles['Heading 2'].font.size=Pt(12)
for line in md.splitlines():
 if not line.strip():continue
 if line.startswith('|'):continue
 if line.startswith('# '):doc.add_paragraph('Trainerscript Agentic Programming',style='Title')
 elif line.startswith('## '):
  title=line[3:].replace(' · ','  ')
  if title=='Dagplanning':
   doc.add_paragraph('Dagplanning',style='Heading 1')
   rows=[l for l in md.splitlines() if l.startswith('|') and '---' not in l]
   table=doc.add_table(rows=0,cols=3);table.style='Table Grid'
   for row in rows:
    vals=[x.strip() for x in row.strip('|').split('|')];cells=table.add_row().cells
    for c,v in zip(cells,vals):c.text=v
   from docx.oxml import OxmlElement
   from docx.oxml.ns import qn
   for row in table.rows:
    for cell in row.cells:
     tcPr=cell._tc.get_or_add_tcPr();b=OxmlElement('w:tcBorders')
     for edge in ['top','left','bottom','right']:
      e=OxmlElement('w:'+edge);e.set(qn('w:val'),'single');e.set(qn('w:sz'),'4');e.set(qn('w:color'),'D9D9D9');b.append(e)
     tcPr.append(b)
   for cell in table.rows[0].cells:
    sh=OxmlElement('w:shd');sh.set(qn('w:fill'),'EAEAEA');cell._tc.get_or_add_tcPr().append(sh)
    for run in cell.paragraphs[0].runs:run.bold=True
   doc.add_paragraph('De verdieping staat achter de basisroute in het deck en in trainer/SCRIPT.md. Dit Word-bestand bevat het ingeroosterde programma.')
  else:doc.add_paragraph(title,style='Heading 1')
 elif line.startswith('*') and line.endswith('*'):
  p=doc.add_paragraph();p.add_run(line.strip('*')).italic=True
 else:doc.add_paragraph(line)
# Remove inherited title rules and keep timing notes with the spoken text.
from docx.oxml.ns import qn
for elem in list(doc.styles.element.iter(qn('w:pBdr'))) + list(doc.element.iter(qn('w:pBdr'))):
    elem.getparent().remove(elem)
for paragraph in doc.paragraphs:
    if paragraph.runs and all(run.italic for run in paragraph.runs):
        paragraph.paragraph_format.keep_with_next=True
out=R/'trainer/Trainerscript Agentic Programming.docx'
doc.save(out)
print(out)
