// Transfer method: sweep dot by dot, remembering only how the open strands on the frontier are paired. Counts single-loop kolams.
#include <bits/stdc++.h>
using namespace std; typedef unsigned __int128 B; typedef string S;
string str(B x){if(!x)return "0";string s;while(x){s+=char('0'+(int)(x%10));x/=10;}reverse(s.begin(),s.end());return s;}
int main(int c,char**v){int m=atoi(v[1]),n=atoi(v[2]);
 // frontier slots: 2j,2j+1 = south side of column j (first, second half); 2n,2n+1 = east side of the last dot. 255 = closed/no strand
 int W=2*n+2; unordered_map<S,B> cur,nx; cur[S(W,(char)255)]=1; size_t mx=0;
 for(int i=0;i<m;i++)for(int j=0;j<n;j++){nx.clear(); bool last=i==m-1&&j==n-1;
  for(auto&kv:cur){for(int up=0;up<=(i>0);up++)for(int lf=0;lf<=(j>0);lf++){
   // nodes: 0..W-1 old strands, W.. new dot's 8 ends
   int T=W+8; int P[64],Q[64]; for(int k=0;k<T;k++)P[k]=Q[k]=-1;
   for(int k=0;k<W;k++)if((unsigned char)kv.first[k]!=255)P[k]=(unsigned char)kv.first[k];
   auto en=[&](int s,int h){return W+s*2+h;};
   for(int s=0;s<4;s++){int a=en(s,1),b=en((s+1)%4,0);P[a]=b;P[b]=a;}
   auto J=[&](int a,int b){Q[a]=b;Q[b]=a;};
   if(i>0){if(up){J(2*j,en(0,0));J(2*j+1,en(0,1));}else{J(2*j,2*j+1);J(en(0,0),en(0,1));}}else J(en(0,0),en(0,1));
   if(j>0){if(lf){J(2*n,en(3,0));J(2*n+1,en(3,1));}else{J(2*n,2*n+1);J(en(3,0),en(3,1));}}else J(en(3,0),en(3,1));
   bool E=j<n-1,So=i<m-1; if(!E)J(en(1,0),en(1,1)); if(!So)J(en(2,0),en(2,1));
   // follow every open end through the joins
   bool seen[64]={0}; S t(W,(char)255); auto slot=[&](int x){if(x==en(2,0))return 2*j;if(x==en(2,1))return 2*j+1;if(x==en(1,0))return 2*n;if(x==en(1,1))return 2*n+1;return x;};
   for(int k=0;k<T;k++)if(P[k]>=0&&Q[k]<0&&!seen[k]){int q=k;for(;;){seen[q]=1;q=P[q];seen[q]=1;if(Q[q]<0)break;q=Q[q];}
     t[slot(k)]=(char)slot(q);t[slot(q)]=(char)slot(k);}
   int loops=0;for(int k=0;k<T;k++)if(P[k]>=0&&!seen[k]){loops++;int q=k;do{seen[q]=1;q=P[q];seen[q]=1;q=Q[q];}while(q!=k);}
   if(last?loops!=1:loops!=0)continue; nx[t]+=kv.second;}}
  swap(cur,nx);mx=max(mx,cur.size());}
 B r=0;for(auto&kv:cur)r+=kv.second; int e=m*(n-1)+n*(m-1);
 printf("%dx%d single=%s edges=%d share=%.6g states=%zu\n",m,n,str(r).c_str(),e,(double)r/pow(2,e),mx);}
