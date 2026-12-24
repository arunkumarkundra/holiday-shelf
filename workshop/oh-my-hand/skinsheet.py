from PIL import Image,ImageDraw
import glob,os,sys
F=sys.argv[1:] or [os.path.basename(f)[:-5] for f in sorted(glob.glob('../../oh-my-hand/skin/*.webp'))]
c=5; W=380; H=300; im=Image.new('RGB',(W*c,H*((len(F)+c-1)//c)))
for i,f in enumerate(F):
    t=Image.open(f'../../oh-my-hand/skin/{f}.webp').convert('RGB').crop((300,300,300+W,300+H)); im.paste(t,((i%c)*W,(i//c)*H)); ImageDraw.Draw(im).text(((i%c)*W+8,(i//c)*H+6),f,fill='#fff' if sum(t.resize((1,1)).getpixel((0,0)))<330 else '#000')
im.save('/tmp/skins.png'); print(im.size)
