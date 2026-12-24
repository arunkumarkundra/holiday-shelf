// average number of lines in a random kolam (every gap 50/50), n x n
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <stdint.h>
static uint64_t s[2]={88172645463325252ull,1234567}; static inline uint64_t rn(){uint64_t a=s[0],b=s[1];s[0]=b;a^=a<<23;s[1]=a^b^(a>>17)^(b>>26);return s[1]+b;}
int main(int c,char**v){int n=atoi(v[1]),T=atoi(v[2]);int N=n*n;char*h=malloc(N),*w=malloc(N),*seen=malloc(4*N);double S=0,Q=0,M=0,P=0;
 for(int t=0;t<T;t++){for(int i=0;i<N;i++){uint64_t r=rn();h[i]=(i%n<n-1)&&(r>>40&1);w[i]=(i/n<n-1)&&(r>>41&1);}
  for(int i=0;i<4*N;i++)seen[i]=0;int L=0,mx=0;
  for(int a=0;a<4*N;a++)if(!seen[a]){L++;int b=a,l=0;do{seen[b]=1;l++;int d=b>>2,q=b&3,cw=((d/n+d%n)&1)==0,z=cw?(q+1)&3:q;int on=z==1?h[d]:z==3?(d%n&&h[d-1]):z==2?w[d]:(d>=n&&w[d-n]);
    if(on){d+=z==1?1:z==3?-1:z==2?n:-n;b=d*4+((q+2)&3);}else b=d*4+(cw?(q+1)&3:(q+3)&3);}while(b!=a);if(l>mx)mx=l;}
  S+=L;Q+=(double)L*L;M+=mx;P+=0;}
 double m=S/T,var=Q/T-m*m;printf("n=%d mean lines=%.5f +- %.5f  per dot=%.6f  sd=%.4f  sd/n=%.4f  longest line share=%.4f\n",n,m,sqrt(var/T),m/N,sqrt(var),sqrt(var)/n,M/T/(4.0*N));}
