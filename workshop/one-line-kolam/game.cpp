// Joiner v Splitter. Players take turns choosing an undecided gap and fixing it as cross or turn. When all are fixed, Joiner wins iff one line.
#include <bits/stdc++.h>
using namespace std; int N,E; vector<array<int,2>> G; vector<long long> P3;
bool single(int x){vector<unsigned> L(N,0);for(int k=0;k<E;k++)if(x>>k&1){unsigned w=1u<<G[k][0]|1u<<G[k][1];L[G[k][0]]^=w;L[G[k][1]]^=w;}int r=0;for(int c=0;c<N;c++){int p=-1;for(int i=r;i<N;i++)if(L[i]>>c&1){p=i;break;}if(p<0)continue;swap(L[p],L[r]);for(int i=0;i<N;i++)if(i!=r&&(L[i]>>c&1))L[i]^=L[r];r++;}return r==N-1;}
int main(int c,char**v){int m=atoi(v[1]),n=atoi(v[2]);N=m*n;for(int i=0;i<m;i++)for(int j=0;j<n;j++){int d=i*n+j;if(j+1<n)G.push_back({d,d+1});if(i+1<m)G.push_back({d,d+n});}E=G.size();P3.assign(E+1,1);for(int i=1;i<=E;i++)P3[i]=P3[i-1]*3;long long T=P3[E];
 // digits: 0 turn, 1 cross, 2 undecided. value bits: 1 = Joiner wins if Joiner to move, 2 = Joiner wins if Splitter to move
 vector<unsigned char> V(T);vector<int> dg(E,0);
 for(long long s=0;s<T;s++){long long t=s;int x=0;bool full=true;for(int i=0;i<E;i++){dg[i]=t%3;t/=3;if(dg[i]==1)x|=1<<i;if(dg[i]==2)full=false;}
  if(full){V[s]=single(x)?3:0;continue;} bool J=false,Sp=true;for(int i=0;i<E;i++)if(dg[i]==2)for(int z=1;z<=2;z++){unsigned char w=V[s-z*P3[i]];if(w&2)J=true;if(!(w&1))Sp=false;}V[s]=(J?1:0)|(Sp?2:0);}
 int first=0,tot=0;long long s0=T-1;for(int i=0;i<E;i++)for(int z=1;z<=2;z++){tot++;if(V[s0-z*P3[i]]&2)first++;}
 printf("%dx%d gaps=%d  Joiner starts: %s  Splitter starts: %s  (winning first moves for Joiner %d of %d)\n",m,n,E,V[s0]&1?"JOINER wins":"splitter wins",V[s0]&2?"JOINER wins":"splitter wins",first,tot);}
