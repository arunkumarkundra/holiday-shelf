import sys; from PIL import Image
Image.MAX_IMAGE_PIXELS=None
w=sys.argv[1]; n=int(sys.argv[2]); h=int(sys.argv[3]); sc=float(sys.argv[4]); a=int(sys.argv[5]) if len(sys.argv)>5 else 0
im=Image.open(f'/tmp/{w}_full.png').convert('RGB'); W,H=im.size; k=a*h*n; o=[]
s=Image.new('RGB',(int(W*sc)*n+10*(n-1),int(h*sc)),'#fff')
for i in range(n):
    if k+i*h<H: c=im.crop((0,k+i*h,W,min(H,k+(i+1)*h))); s.paste(c.resize((int(W*sc),int(c.size[1]*sc))),(i*(int(W*sc)+10),0))
s.save('/tmp/strip.png'); print(im.size,'strips',-(-H//(h*n)))
