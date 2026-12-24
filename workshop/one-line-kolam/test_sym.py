from sym import *; from sympy import factorint
fac=lambda k:' '.join(f'{p}^{e}' for p,e in factorint(k).items()) if k else '0'
print('listing vs folded DP vs prediction')
for m,n in[(2,2),(3,3),(3,4),(4,3),(4,4),(3,5),(5,3),(2,5),(5,2),(5,5)]:
    B=Board(rect(m,n)); row=[]
    for nm in('half','mirror','quarter'):
        if nm=='quarter' and m!=n: continue
        O=orbits(B,[nm]); L=listing(B,[nm]) if len(O)<=13 else None
        D=dp(*folded(B,nm)) if nm!='quarter' else None
        if nm=='half': P=0 if m%2==0==n%2 else quotient_det(B,nm) if m%2 and n%2 else None
        elif nm=='quarter': P=quotient_det(B,nm) if m%2 else 0
        else: P=(1 if n==2 else count(rect(m,n//2)))*2**(m-1) if n%2==0 else None
        row.append(f'{nm}: L={L} D={D} P={P}')
    print(m,n,' | '.join(row))
