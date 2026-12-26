// Counts sets of edges with an odd number of spanning trees, on a strip of dots with one end folded. See PROOF.md, part 3.
// Frontier method over the field with two elements: the state is the relation between potentials and currents at the open dots (a Lagrangian subspace).
#include <bits/stdc++.h>
static unsigned long long MOD=1;
using namespace std; typedef unsigned long long u; typedef unsigned long long L;
// Lagrangian subspace of dimension w in F2^{2w}: basis in reduced echelon form. vector bits: 0..w-1 potential p_i, w..2w-1 current c_i.
int w; typedef vector<u> S;
S red(vector<u> b){ S r; for(int bit=0;bit<2*w;bit++){ int k=-1; for(size_t i=0;i<b.size();i++) if(b[i]>>bit&1){k=i;break;} if(k<0)continue; u v=b[k]; b.erase(b.begin()+k); for(auto&x:b) if(x>>bit&1)x^=v; for(auto&x:r) if(x>>bit&1)x^=v; r.push_back(v);} sort(r.begin(),r.end()); return r; }
// add an edge of conductance 1 between i and j (j=-1: ground): c_i += p_i+p_j, c_j += p_i+p_j
S edge(const S&s,int i,int j){ vector<u> b=s; for(auto&x:b){ int d=(x>>i&1)^(j>=0?(x>>j&1):0); if(d){ x^=1ull<<(w+i); if(j>=0)x^=1ull<<(w+j);} } return red(b); }
// close vertex i (current must be 0), and replace it by a fresh vertex with no edges (p free, c=0). If a nonzero vector has c_i=0, all other p,c... and only p_i -> hidden kernel => singular: reject
bool renew(const S&s,int i,S&o){ // subspace with c_i=0
  vector<u> b=s; int k=-1; for(size_t a=0;a<b.size();a++) if(b[a]>>(w+i)&1){k=a;break;} if(k>=0){u v=b[k]; b.erase(b.begin()+k); for(auto&x:b) if(x>>(w+i)&1)x^=v;}
  if(k<0) return false; // then the vector (p_i alone) lies in the space: a hidden kernel
  for(auto&x:b) x&=~(1ull<<i); // forget p_i
  // rank must stay w-1
  vector<u> t; for(auto x:b){ for(auto y:t) x=min(x,x^y); if(x)t.push_back(x);} if((int)t.size()<w-1) return false;
  t.push_back(1ull<<i); o=red(t); return true; }
// L must be symmetric with potentials; start: fresh vertices: all p free, c=0
typedef map<S,L> M;
string str(L v){ if(!v)return "0"; string s; while(v){s+=char('0'+(int)(v%10)); v/=10;} reverse(s.begin(),s.end()); return s; }

// usage: strip kind width length prime ; kind: mirror | mirror2 | half | plain. Prints counts for lengths 1..length, modulo prime.
int main(int c,char**a){ string kind=a[1]; int h=atoi(a[2]),mm=atoi(a[3]); MOD=strtoull(a[4],0,10);
 bool pin=kind=="half"||kind=="plain"; w=h+1; S st; for(int i=0;i<=h;i++) st.push_back(1ull<<i); if(pin) st[0]=1ull<<(w+0); st=red(st); M cur; cur[st]=1;
 auto app=[&](M&cur,auto f){ M n; for(auto&kv:cur) f(kv.first,kv.second,n); cur.swap(n); };
 auto put=[&](M&cur,int i,int j){ app(cur,[&](const S&s,L v,M&n){ auto&x=n[s]; x=(x+v)%MOD; auto&y=n[edge(s,i,j)]; y=(y+v)%MOD; }); };
 for(int r=0;r<mm;r++){
  for(int i=0;i+1<h;i++) put(cur,i,i+1);
  if(!pin) put(cur,h-1,-1); if(kind=="mirror2") put(cur,0,-1);
  M fin=cur; if(kind=="half") for(int i=0;i<h/2;i++) put(fin,i,h-1-i);
  L tot=0; for(auto&kv:fin){ vector<u> b=kv.first; for(int i=0;i<=h;i++){ int k=-1; for(size_t q=0;q<b.size();q++) if(b[q]>>(w+i)&1){k=q;break;} if(k>=0){u v=b[k]; b.erase(b.begin()+k); for(auto&x:b) if(x>>(w+i)&1)x^=v;} } if(b.size()==1) tot=(tot+kv.second)%MOD; }
  printf("%s%llu",r?" ":"",tot); fflush(stdout);
  if(r+1<mm) for(int i=0;i<h;i++) app(cur,[&](const S&s,L v,M&n){ for(int e=0;e<2;e++){ S q=e?edge(s,i,h):s,o; if(!renew(q,i,o))continue; vector<u> b=o; for(auto&x:b){ auto sw=[&](int p,int q2){ u A=x>>p&1,B=x>>q2&1; if(A!=B)x^=(1ull<<p)|(1ull<<q2); }; sw(i,h); sw(w+i,w+h);} auto&y=n[red(b)]; y=(y+v)%MOD; } }); }
 printf("\n"); fprintf(stderr,"states %zu\n",cur.size()); }
