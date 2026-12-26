"""python3 fold.py : checks everything in part 3 of PROOF.md. Compiles fold.cpp into the temporary folder. Takes about ten seconds."""
import subprocess,tempfile,os,sys
from sympy import symbols,Poly,GF,prevprime
from sympy.polys.numberfields.galoisgroups import galois_group
from sym import listing,Board
from best import count,rect
D=os.path.dirname(os.path.abspath(__file__));X=tempfile.mkdtemp()+'/fold';subprocess.run(['g++','-O2','-o',X,D+'/fold.cpp'],check=True)
x=symbols('x');BIG=[];p=2**62
for _ in range(16): p=prevprime(p);BIG.append(p)
def seq(kind,w,n,p=BIG[0]): r=subprocess.run([X,kind,str(w),str(n),str(p)],capture_output=True,text=True);return list(map(int,r.stdout.split()))
bad=0
def ok(c,t):
    global bad
    print('ok  ' if c else 'BAD ',t);bad+=not c
def holds(kind,w,c,states):
    n=states+len(c)+4;t=True
    for p in BIG[:16 if states>50 else 3]: a=seq(kind,w,n,p);t&=all(sum(c[i]*a[k-i] for i in range(len(c)))%p==0 for k in range(len(c)-1,n))
    return t
B=lambda m,n:Board(rect(m,n))
ok([listing(B(m,3),['mirror']) for m in range(2,7)]==seq('mirror',1,6)[1:],'mirror, three columns: folded = listed')
ok([listing(B(m,5),['mirror']) for m in(2,3)]==seq('mirror',2,3)[1:],'mirror, five columns: folded = listed')
ok([listing(B(3,n),['half']) for n in(2,4,6)]==seq('half',3,3),'half turn, three rows: folded = listed')
ok([listing(B(5,n),['half']) for n in(2,4)]==seq('half',5,2),'half turn, five rows: folded = listed')
F=[1,1]
while len(F)<30: F.append(F[-1]+F[-2])
ok(seq('mirror',1,24)==[2**(m-1)*F[m] for m in range(1,25)],'three columns: Fibonacci, m up to 24')
S5=[1,-9,-48,256,0,-1024,1024]
S7=[1,-38,-776,29808,53010,-5989990,12979160,478341768,-1577464912,-18502926272,62893388800,393504219136,-1169132093440,-5035311759360,11679748325376,40093150609408,-66591588876288,-193490424168448,215761977081856,503301447614464,-372734441816064,-589338232487936,281474976710656,281474976710656]
ok(holds('mirror',2,S5,15),'five columns: the relation of order 6 holds for more places than there are states')
ok(galois_group(Poly(S5,x))[0].order()==720,'five columns: the group is S6')
ok(holds('mirror',3,S7,105),'seven columns: the relation of order 23 likewise')
pat=lambda c,p:sorted(g.degree() for g,e in Poly(c,x,domain=GF(p)).factor_list()[1] for _ in range(e))
ok(pat(S7,599)==[23],'seven columns: irreducible (mod 599)')
ok(pat(S7,11)==[5,5,13] and pat(S7,19)==[2,5,5,11],'seven columns: a 13-cycle (Jordan) and an odd element, so the group is S23')
h=seq('half',3,30);u=[4,56]
while len(u)<30: u.append(16*u[-1]-16*u[-2])
ok(h==[v%BIG[0] for v in u] and holds('half',3,[1,-16,16],24),'half turn, three rows: the closed form')
ok(all(count(rect(3,2*k))==u[k-1]*4*count(rect(3,k)) for k in range(1,25)),'three rows: half turn x mirror = all, up to 3 x 48')
f=Poly([1,-256,11776,-65536,65536],x)*Poly([1,-18,21,168,640],x);a=seq('half',5,60);c=[int(v) for v in f.all_coeffs()]
ok(all(sum(c[i]*a[k-i] for i in range(9))%BIG[0]==0 for k in range(8,60)),'half turn, five rows: the split, for 60 lengths')
ok(galois_group(Poly([1,-18,21,168,640],x))[0].order()==24,'and the group of its second part is S4')
print('all good' if not bad else f'{bad} bad')
