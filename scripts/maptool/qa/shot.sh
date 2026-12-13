# shot.sh OUT c0 r0 c1 r1 scale : stitched MapTool GM render of cells c0..c1, r0..r1 of the current map, with cell numbers
. ./hx.sh; OUT=$1
python3 - "$2" "$3" "$4" "$5" "$6" > tiles.txt <<'P'
import sys
c0,r0,c1,r1=[int(v)*100 for v in sys.argv[1:5]]; s=float(sys.argv[5]); W,H=int(789/s)-40,int(547/s)-40
y=r0
while y<r1:
    x=c0
    while x<c1:
        print(x+W//2,y+H//2); x+=W
    y+=H
P
n=0; while read x y; do qg "center $x $y $6"; wg; sleep 1.8; qg "render t$n.png"; wg; n=$((n+1)); done < tiles.txt
python3 - "$OUT" "$2" "$3" "$4" "$5" "$6" "$QA_DIR" <<'P'
import sys
from PIL import Image,ImageDraw
out=sys.argv[1]; c0,r0,c1,r1=map(int,sys.argv[2:6]); s=float(sys.argv[6]); q=sys.argv[7]
im=Image.new('RGB',(int((c1-c0)*100*s),int((r1-r0)*100*s)))
for n,l in enumerate(open(q+'/tiles.txt')):
    x,y=map(int,l.split()); t=Image.open(f'{q}/sb_gm/out/t{n}.png'); im.paste(t,(int((x-c0*100)*s-t.width/2),int((y-r0*100)*s-t.height/2)))
d=ImageDraw.Draw(im); k=max(1,round(50/(100*s)))
for c in range(c0,c1,k): d.line([((c-c0)*100*s,0),((c-c0)*100*s,im.height)],fill=(120,120,60)); d.text(((c-c0)*100*s+2,0),str(c),fill=(255,255,0))
for r in range(r0,r1,k): d.line([(0,(r-r0)*100*s),(im.width,(r-r0)*100*s)],fill=(120,120,60)); d.text((0,(r-r0)*100*s+2),str(r),fill=(255,255,0))
im.save(out); print(im.size)
P
