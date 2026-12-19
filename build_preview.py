# index.html + img/ を1ファイルにまとめたプレビュー版を作る
import base64,re,pathlib
d=pathlib.Path(__file__).parent
s=(d/'index.html').read_text()
def rep(m):
    p=d/'img'/(m.group(1)+'.jpg')
    return 'data:image/jpeg;base64,'+base64.b64encode(p.read_bytes()).decode()
s=re.sub(r'img/([\w-]+)\.jpg',rep,s)
# JS template `img/${i.img}.jpg` → lookup table
imgs={p.stem:'data:image/jpeg;base64,'+base64.b64encode(p.read_bytes()).decode() for p in (d/'img').glob('*.jpg')}
import json
s=s.replace('src="img/${i.img}.jpg"','src="${IMG[i.img]}"')
s=s.replace('<script>','<script>const IMG='+json.dumps(imgs)+';',1)
(d/'katsusato-preview.html').write_text(s)
print('ok',len(s)//1024,'KB')
