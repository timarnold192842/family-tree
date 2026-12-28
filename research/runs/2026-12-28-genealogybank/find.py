import subprocess,csv,io,glob,re,os
D='research/runs/2026-12-28-genealogybank'
K={'polhill':'polhill','yarborough':'yarbor','yarbrough':'yarb|mark','jaudon':'jaudon','gerhauser':'gerha','kleinert':'kleinert','pomerening':'pomeren','butler':'butler','arnold':'arnold','undeutsch':'undeut','draves':'draves','arndt':'arndt','plesdonath':'plesd','annestrand':'annest'}
for f in sorted(glob.glob(D+'/full/*.png')):
    n=os.path.basename(f)[:-4]; pat=K[n.split('-')[-1]]
    t=subprocess.run(['tesseract',f,'-','--psm','3','tsv'],capture_output=True,text=True).stdout
    from PIL import Image
    Image.MAX_IMAGE_PIXELS=None
    w,h=Image.open(f).size
    hits=[(r['text'],round(int(r['left'])/w,3),round(int(r['top'])/h,3)) for r in csv.DictReader(io.StringIO(t),delimiter='\t',quoting=3) if r['text'] and re.search(pat,r['text'],re.I)]
    print(n,w,h,hits[:14],flush=True)
