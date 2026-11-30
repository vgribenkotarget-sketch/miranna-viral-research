"""landing.src.html (+ ic/*.png) -> ny-show-landing.html: один файл, иконки встроены base64."""
import pathlib,base64,re,json
s=pathlib.Path('landing.src.html').read_text()
rep=lambda m:'data:image/png;base64,'+base64.b64encode(pathlib.Path(m.group(1)).read_bytes()).decode()
s2=re.sub(r'(?<=src=")(ic/[^"]+\.png)(?=")',rep,s)
ics={q.name:'data:image/png;base64,'+base64.b64encode(q.read_bytes()).decode() for q in pathlib.Path('ic').glob('*.png')}
s2=s2.replace('<script>\n{','<script>\nconst IC='+json.dumps(ics)+';\n{',1).replace('src="ic/${x.ic}"','src="${IC[x.ic]}"').replace('src="ic/prohibited_3d.png"','src="${IC[\'prohibited_3d.png\']}"')
pathlib.Path('ny-show-landing.html').write_text(s2)
