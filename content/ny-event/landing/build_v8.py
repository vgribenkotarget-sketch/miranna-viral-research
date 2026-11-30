"""v8.src.html (+ ic/*.png, ph/*.jpg) -> ny-show-v8-itogi.html: один файл, картинки встроены base64."""
import pathlib,base64,re,json
s=pathlib.Path('v8.src.html').read_text()
b64=lambda f,t:f'data:{t};base64,'+base64.b64encode(pathlib.Path(f).read_bytes()).decode()
s=re.sub(r'(?<=src=")(ic/[^"$]+\.png)(?=")',lambda m:b64(m.group(1),'image/png'),s)
s=re.sub(r'(?<=src=")(ph/[^"]+\.jpg)(?=")',lambda m:b64(m.group(1),'image/jpeg'),s)
used=set(re.findall(r"ic:'([^']+)'",s))|set(re.findall(r"'(\w+_3d\.png)'",s))
ics={n:b64('ic/'+n,'image/png') for n in used}
s=s.replace('<script>\n{','<script>\nconst IC='+json.dumps(ics)+';\n{',1).replace('src="ic/${x.ic}"','src="${IC[x.ic]}"')
pathlib.Path('ny-show-v8-itogi.html').write_text(s)
print(len(s)//1024,'KB')
