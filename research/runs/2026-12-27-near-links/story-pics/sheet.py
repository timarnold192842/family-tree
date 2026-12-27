"Contact sheet of a folder's picks: python sheet.py <folder> <out.png>"
import json,os,sys
from PIL import Image,ImageDraw
D=f'research/runs/2026-12-27-near-links/story-pics/{sys.argv[1]}/';F=json.load(open(D+'finds.json'))
P={p['file'].rsplit('.',1)[0]:p for p in json.load(open('capture/period/period.json'))}
c=440;W=4;H=380;o=Image.new('RGB',(W*c,-(-len(F)//W)*H),'white');d=ImageDraw.Draw(o)
for i,f in enumerate(F):
    h=(f.get('or_held') or '').rsplit('.',1)[0] if (f.get('or_held') or '').endswith(('.jpg','.png')) else f.get('or_held');p=('capture/period/'+P[h]['file']) if h in P else (D+f['file'].split('/')[-1] if f.get('file') else None)
    print(f['story'],'|',h and 'HELD '+h or f.get('file'),'|',f['date'],'|',f['title'],'|',f['text'],'|',f.get('maker'),'|',f['licence'],'\n')
    if p and os.path.exists(p):
        im=Image.open(p).convert('RGB');s=im.size;im.thumbnail((c-10,H-30));o.paste(im,(i%W*c+5,i//W*H+20));d.text((i%W*c+5,i//W*H+4),f"{f['story']} {s} {(h or 'NEW')[:40]}",fill='red',font_size=13)
    else:print('   MISSING',p,h)
o.save(sys.argv[2])
