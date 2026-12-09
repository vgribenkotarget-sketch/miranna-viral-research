"""v3.src.html (+ ic/*.png, ph/*.jpg) -> ny-show-v3.html: один файл, картинки встроены base64."""
import pathlib,base64,re,json
s=pathlib.Path('v3.src.html').read_text()
b64=lambda f,t:f'data:{t};base64,'+base64.b64encode(pathlib.Path(f).read_bytes()).decode()
s2=re.sub(r'(?<=src=")(ic/[^"]+\.png)(?=")',lambda m:b64(m.group(1),'image/png'),s)
s2=re.sub(r'(?<=href=")(ic/[^"]+\.png)(?=")',lambda m:b64(m.group(1),'image/png'),s2)
s2=re.sub(r'(?<=src=")(ph/[^"]+\.jpg)(?=")',lambda m:b64(m.group(1),'image/jpeg'),s2)
ics={q.name:b64(q,'image/png') for q in pathlib.Path('ic').glob('*.png')}
s2=s2.replace('<script>\n{','<script>\nconst IC='+json.dumps(ics)+';\n{',1).replace('src="ic/${x.ic}"','src="${IC[x.ic]}"').replace('src="ic/magnifying_glass_tilted_left_3d.png"','src="${IC[\'magnifying_glass_tilted_left_3d.png\']}"')
pathlib.Path('ny-show-v3.html').write_text(s2)
print(len(s2)//1024,'KB')
