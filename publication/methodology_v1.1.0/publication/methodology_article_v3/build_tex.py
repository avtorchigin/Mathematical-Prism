"""Convert the deliberately restricted manuscript Markdown to standalone LaTeX."""
import re
from pathlib import Path
p=Path(__file__).resolve().parent
source=(p/'ARTICLE_MANUSCRIPT.md').read_text(encoding='utf-8')
def esc(s):
    replacements={'\\':r'\textbackslash{}','&':r'\&','%':r'\%','$':r'\$','#':r'\#','_':r'\_','{':r'\{','}':r'\}','~':r'\textasciitilde{}','^':r'\textasciicircum{}','–':'--','—':'---','−':'-','≥':r'$\geq$','≤':r'$\leq$','⇒':r'$\Rightarrow$','“':'``','”':"''",'ü':r'\"{u}'}
    return ''.join(replacements.get(c,c) for c in s)
def inline(s):
    pattern=r'(\\\(.*?\\\)|\*\*.*?\*\*|\*[^*]+\*|\[[^\]]+\]\([^\)]+\)|https?://[^\s]+)'
    chunks=re.split(pattern,s); out=[]
    for x in chunks:
        if x.startswith(r'\('): out.append(x)
        elif x.startswith('**') and x.endswith('**'): out.append(r'\textbf{'+esc(x[2:-2])+'}')
        elif x.startswith('*') and x.endswith('*'): out.append(r'\emph{'+esc(x[1:-1])+'}')
        elif re.fullmatch(r'\[[^\]]+\]\([^\)]+\)',x): out.append(esc(x[1:x.index(']')]))
        elif x.startswith(('https://','http://')):
            trail=''
            while x and x[-1] in '.,;': trail=x[-1]+trail; x=x[:-1]
            out.append(r'\url{'+x+'}'+trail)
        else: out.append(esc(x))
    return ''.join(out)
lines=source.splitlines(); out=[r'\documentclass[11pt]{article}',r'\usepackage[utf8]{inputenc}',r'\usepackage[T1]{fontenc}',r'\usepackage{amsmath,amssymb}',r'\usepackage[margin=1in]{geometry}',r'\usepackage[hidelinks]{hyperref}',r'\usepackage{xurl}',r'\usepackage{graphicx,longtable,array,tikz}',r'\usetikzlibrary{positioning,arrows.meta}',r'\setlength{\emergencystretch}{3em}',r'\begin{document}']; header=True; i=0; table_number=0
while i<len(lines):
    line=lines[i]; i+=1
    if line.startswith('# '): out.append(r'\title{'+inline(line[2:])+'}'+ '\n'+r'\author{A. V. Torchigin\\ Independent Researcher\\ \url{https://orcid.org/0009-0001-8021-1929}}'+'\n'+r'\date{Unpublished research draft}'+ '\n'+r'\maketitle'); continue
    if line.startswith('## '): header=False; out.append(r'\section*{'+inline(line[3:])+'}'); continue
    if header: continue
    fig=re.fullmatch(r'!\[([^]]+)\]\((figures/[a-z]+\.tex)\)',line.strip())
    if fig:
        caption=re.sub(r'^Figure\s+\d+\.\s*','',fig.group(1))
        out.extend([r'\begin{figure}[htbp]',r'\centering',r'\resizebox{0.94\linewidth}{!}{\input{'+fig.group(2)+'}}',r'\caption{'+esc(caption)+r'}',r'\end{figure}']); continue
    if line.startswith('|'):
        table_number += 1
        rows=[line]
        while i<len(lines) and lines[i].startswith('|'): rows.append(lines[i]); i+=1
        parsed=[[cell.strip() for cell in row.strip().strip('|').split('|')] for row in rows]
        n=len(parsed[0]); width=0.87/n
        out.extend([r'{\small\setlength{\tabcolsep}{2pt}',r'\begin{longtable}{'+' '.join([r'>{\raggedright\arraybackslash}p{%.4f\linewidth}'%width]*n)+'}'])
        if table_number == 6:
            heading=' & '.join(inline(cell) for cell in parsed[0])+r' \\'
            out.extend([heading, r'\hline', r'\endfirsthead', heading, r'\hline', r'\endhead'])
            parsed=parsed[2:]
        for row in parsed:
            if all(re.fullmatch(r':?-+:?',cell) for cell in row): out.append(r'\hline'); continue
            if len(row)!=n: raise ValueError('inconsistent table columns')
            out.append(' & '.join(inline(cell) for cell in row)+r' \\')
        out.extend([r'\end{longtable}',r'}']); continue
    out.append(inline(line.rstrip()) if line.strip() else '')
out.append(r'\end{document}')
(p/'main.tex').write_bytes(('\n'.join(out)+'\n').encode('utf-8'))
print('Created main.tex from ARTICLE_MANUSCRIPT.md')
