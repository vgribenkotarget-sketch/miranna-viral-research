"""v7.src.html (+ ic/*.png, ph/*.jpg) -> ny-show-v7-vecher.html: один файл, картинки встроены base64."""
import pathlib,base64,re
s=pathlib.Path('v7.src.html').read_text()
b64=lambda f,t:f'data:{t};base64,'+base64.b64encode(pathlib.Path(f).read_bytes()).decode()
s=re.sub(r'(?<=src=")(ic/[^"$]+\.png)(?=")',lambda m:b64(m.group(1),'image/png'),s)
s=re.sub(r'(?<=src=")(ph/[^"]+\.jpg)(?=")',lambda m:b64(m.group(1),'image/jpeg'),s)
pathlib.Path('ny-show-v7-vecher.html').write_text(s)
print(len(s)//1024,'KB')
