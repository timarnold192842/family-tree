import sys
from PIL import Image
Image.MAX_IMAGE_PIXELS=None
D='research/runs/2026-12-28-genealogybank'
for a in sys.argv[1:]:
    n,x0,y0,x1,y1=a.split(',');i=Image.open(f'{D}/full/{n}.png');w,h=i.size
    c=i.crop((int(float(x0)*w),int(float(y0)*h),int(float(x1)*w),int(float(y1)*h)))
    c.save(f'{D}/crops/{n}.png');print(n,c.size)
