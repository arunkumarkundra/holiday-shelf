// Brute force: every kolam on an m x n dot grid. Between neighbouring dots the line either crosses (1) or turns back (0).
// Counts loops two independent ways: by tracing the line, and as corank of the graph Laplacian over GF(2).
#include <bits/stdc++.h>
using namespace std; typedef unsigned long long u64;
int main(int c,char**v){int m=atoi(v[1]),n=atoi(v[2]),N=m*n;
 // arc ends: dot d, side s(0N,1E,2S,3W), half h (0 = first clockwise, 1 = second)
 auto id=[&](int d,int s,int h){return d*8+s*2+h;};
 vector<array<int,3>> E; for(int i=0;i<m;i++)for(int j=0;j<n;j++){int d=i*n+j; if(j+1<n)E.push_back({d,d+1,1}); if(i+1<m)E.push_back({d,d+n,2});}
 int e=E.size(); vector<u64> H(N+1); u64 bad=0;
 vector<int> arc(N*8),J(N*8);
 for(int d=0;d<N;d++)for(int s=0;s<4;s++){int a=id(d,s,1),b=id(d,(s+1)%4,0);arc[a]=b;arc[b]=a;}
 for(u64 x=0;x<(1ull<<e);x++){
  for(int d=0;d<N;d++)for(int s=0;s<4;s++){J[id(d,s,0)]=id(d,s,1);J[id(d,s,1)]=id(d,s,0);}
  vector<unsigned> L(N,0);
  for(int k=0;k<e;k++)if(x>>k&1){int a=E[k][0],b=E[k][1],s=E[k][2],t=(s+2)%4;
   // going clockwise, a's first half faces b's second half; a crossing joins a.first to b.first
   J[id(a,s,0)]=id(b,t,0);J[id(b,t,0)]=id(a,s,0);J[id(a,s,1)]=id(b,t,1);J[id(b,t,1)]=id(a,s,1);
   L[a]^=1u<<a|1u<<b;L[b]^=1u<<a|1u<<b;}
  vector<char> seen(N*8,0);int loops=0;
  for(int p=0;p<N*8;p++)if(!seen[p]){loops++;int q=p;do{seen[q]=1;q=arc[q];seen[q]=1;q=J[q];}while(q!=p);}
  int r=0;for(int col=0;col<N;col++){int p=-1;for(int i=r;i<N;i++)if(L[i]>>col&1){p=i;break;}if(p<0)continue;swap(L[p],L[r]);for(int i=0;i<N;i++)if(i!=r&&(L[i]>>col&1))L[i]^=L[r];r++;}
  if(N-r!=loops)bad++; H[loops]++;}
 printf("%dx%d edges=%d mismatches=%llu loops:",m,n,e,bad);for(int i=1;i<=N;i++)printf(" %llu",H[i]);puts("");}
