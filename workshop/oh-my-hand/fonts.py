# Cuts the small script fonts down to the letters used. Needs the @fontsource packages (npm pack) in the folder given as argument, and Noto Serif CJK on the machine.
import sys,os,subprocess,shutil,voices as v
F=sys.argv[1]; O='../../oh-my-hand/fonts'; os.makedirs(O,exist_ok=True)
allt=' '.join(t for x in v.V for (_,_,t,_) in x.get('orig',[]))
def cut(name,src,ranges,num=None,extra='',feat='*'):
    t=''.join(sorted({c for c in allt if any(a<=ord(c)<=b for a,b in ranges)}))+extra
    if not t.strip(): return
    a=['pyftsubset',src,'--text='+t,'--flavor=woff2',*(['--layout-features=*'] if feat=='*' else []),f'--output-file={O}/{name}.woff2','--no-hinting','--desubroutinize']
    if num is not None: a.append(f'--font-number={num}')
    subprocess.run(a,check=True); print(name,os.path.getsize(f'{O}/{name}.woff2'),'bytes',len(t),'letters')
fs=lambda n,s:f'{F}/{n}/files/{n}-{s}-400-normal.woff2'
cut('brahmi',fs('noto-sans-brahmi','brahmi'),[(0x11000,0x1107f)])
cut('kharoshthi',fs('noto-sans-kharoshthi','kharoshthi'),[(0x10a00,0x10a5f)])
cut('runic',fs('noto-sans-runic','runic'),[(0x16a0,0x16ff)])
cut('cuneiform',fs('noto-sans-cuneiform','cuneiform'),[(0x12000,0x123ff)])
cut('tamil',fs('noto-serif-tamil','tamil'),[(0xb80,0xbff)],extra=' ')
cut('kufi',fs('reem-kufi','arabic'),[(0x600,0x6ff)],extra=' ')
cut('cyrillic-a',fs('monomakh','cyrillic'),[(0x400,0x44f)])
cut('cyrillic-b',fs('monomakh','cyrillic-ext'),[(0x460,0x4ff),(0xa640,0xa69f)])
cut('devanagari',fs('tiro-devanagari-sanskrit','devanagari'),[(0x900,0x97f)],extra=' ',feat='')
cut('korean','/usr/share/fonts/opentype/noto/NotoSerifCJK-Regular.ttc',[(0x1100,0x11ff),(0xac00,0xd7a3)],1,' ')
for s in('latin-400-normal','latin-400-italic','latin-700-normal','latin-ext-400-normal','latin-ext-400-italic','greek-400-italic','greek-ext-400-italic'): shutil.copy(f'{F}/gentium-book-plus/files/gentium-book-plus-{s}.woff2',f'{O}/gentium-{s}.woff2')
