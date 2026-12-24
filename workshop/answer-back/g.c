// self-play over a family of small placement games
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#include <stdint.h>
#define MX 40
static uint64_t S; static inline uint32_t rn(){S^=S<<13;S^=S>>7;S^=S<<17;return (uint32_t)(S>>32);} static inline int ri(int n){return (int)(((uint64_t)rn()*n)>>32);}
int N,ND,ADJ; int nb[MX][8]; int side[MX]; int bx[MX],by[MX]; // nb by direction, -1 off board. ADJ: directions that count as touching
int BD,C,E,G,LN;
void board(int bd){BD=bd;N=0;int id[12][12];memset(id,-1,sizeof id);
 if(bd<2){int n=bd?6:5;ND=8;ADJ=4;for(int y=0;y<n;y++)for(int x=0;x<n;x++){id[y+1][x+1]=N;bx[N]=x;by[N]=y;side[N]=(y==0)|(y==n-1)<<1|(x==0)<<2|(x==n-1)<<3;N++;}int dx[8]={0,1,0,-1,1,1,-1,-1},dy[8]={-1,0,1,0,-1,1,1,-1};for(int i=0;i<N;i++)for(int d=0;d<8;d++)nb[i][d]=id[by[i]+1+dy[d]][bx[i]+1+dx[d]];}
 else{int r=bd==2?2:3;ND=6;ADJ=6;for(int y=-r;y<=r;y++)for(int x=-r;x<=r;x++)if(abs(x+y)<=r){id[y+4][x+4]=N;bx[N]=x;by[N]=y;side[N]=(y==-r)|(y==r)<<1|(x==-r)<<2|(x==r)<<3|(x+y==-r)<<4|(x+y==r)<<5;N++;}int dx[6]={1,0,-1,-1,0,1},dy[6]={0,1,1,0,-1,-1};for(int i=0;i<N;i++)for(int d=0;d<6;d++)nb[i][d]=id[by[i]+4+dy[d]][bx[i]+4+dx[d]];}}
typedef struct{int8_t b[MX];int8_t last,t,pass;int16_t ply;int8_t win;}St; // win: 0 going,1,2,3 draw
static int opp(int d){return ND==6?(d+3)%6:(d<4?(d+2)%4:4+(d-4+2)%4);}
static int legal(St*s,int*m){int k=0,any=0;for(int i=0;i<N;i++)if(s->b[i])any=1;int me=s->t;
 uint8_t ok[MX];int cnt=0;if(C==4&&s->last>=0){memset(ok,0,sizeof ok);for(int d=0;d<ND;d++)for(int q=nb[s->last][d];q>=0;q=nb[q][d]){ok[q]=1;if(!s->b[q])cnt++;}if(!cnt){if(G==4||G==5)return 0;}}
 for(int i=0;i<N;i++){if(s->b[i])continue;int o=0,e=0;for(int d=0;d<ADJ;d++){int q=nb[i][d];if(q>=0&&s->b[q]){if(s->b[q]==me)o++;else e++;}}
  if(C==1&&any&&!(o+e))continue;if(C==2&&o)continue;if(C==3&&e)continue;if(C==4&&s->last>=0&&cnt&&!ok[i])continue;m[k++]=i;}return k;}
static int fillg(const int8_t*b,int i,int8_t*mk,int*sd){int st[MX],n=0,c=b[i],sz=0;st[n++]=i;mk[i]=1;*sd=0;while(n){int q=st[--n];sz++;*sd|=side[q];for(int d=0;d<ADJ;d++){int r=nb[q][d];if(r>=0&&!mk[r]&&b[r]==c){mk[r]=1;st[n++]=r;}}}return sz;}
static int lineof(const int8_t*b,int p){for(int i=0;i<N;i++)if(b[i]==p)for(int d=0;d<ND;d++){if(ND==8&&(d==2||d==3||d==6||d==7))continue;if(ND==6&&d>2)continue;int q=i,k=1;while((q=nb[q][d])>=0&&b[q]==p)k++;if(k>=LN)return 1;}return 0;}
static int conn(const int8_t*b,int p){int8_t mk[MX]={0};int sd;for(int i=0;i<N;i++)if(b[i]==p&&!mk[i]){fillg(b,i,mk,&sd);if(BD<2){if(p==1?(sd&3)==3:(sd&12)==12)return 1;}else if((sd&3)==3||(sd&12)==12||(sd&48)==48)return 1;}return 0;}
static void finish(St*s){int8_t mk[MX]={0};int sd,big[3]={0},gr[3]={0},st[3]={0};for(int i=0;i<N;i++)if(s->b[i]){st[(int)s->b[i]]++;if(!mk[i]){int z=fillg(s->b,i,mk,&sd);int c=s->b[i];gr[c]++;if(z>big[c])big[c]=z;}}
 if(G==3)s->win=big[1]==big[2]?3:big[1]>big[2]?1:2;else if(G==6)s->win=gr[1]==gr[2]?3:gr[1]<gr[2]?1:2;else s->win=3;}
static void play(St*s,int i){int me=s->t,op=3-me;s->b[i]=me;
 if(E==1){for(int d=0;d<ND;d++){int q=nb[i][d],k=0;while(q>=0&&s->b[q]==op){q=nb[q][d];k++;}if(k&&q>=0&&s->b[q]==me){q=nb[i][d];while(k--){s->b[q]=me;q=nb[q][d];}}}}
 else if(E==2){for(int d=0;d<ND;d++){int q=nb[i][d];if(q>=0&&s->b[q]){int r=nb[q][d];if(r>=0&&!s->b[r]){s->b[r]=s->b[q];s->b[q]=0;}}}}
 else if(E==3){for(int d=0;d<ADJ;d++){int q=nb[i][d];if(q>=0&&s->b[q]==op){int r=nb[q][d];if(r>=0&&s->b[r]==me)s->b[q]=0;}}}
 else if(E==4){int f[8],k=0;for(int d=0;d<ADJ;d++){int q=nb[i][d];if(q>=0&&s->b[q]==op){int a=0,e=0;for(int x=0;x<ADJ;x++){int r=nb[q][x];if(r>=0){if(s->b[r]==me)a++;else if(s->b[r]==op)e++;}}if(a>e)f[k++]=q;}}while(k)s->b[f[--k]]=me;}
 else if(E==5){int f[MX],k=0,lim=ADJ==4?3:4;for(int j=0;j<N;j++)if(s->b[j]){int a=0;for(int d=0;d<ADJ;d++){int r=nb[j][d];if(r>=0&&s->b[r])a++;}if(a>=lim)f[k++]=j;}while(k)s->b[f[--k]]=0;}
 s->last=i;s->ply++;s->t=op;s->pass=0;
 if(G==0||G==1){int a=lineof(s->b,me),b=lineof(s->b,op);if(a||b){if(G==0)s->win=a?me:op;else s->win=a?op:me;return;}}
 if(G==2){if(conn(s->b,me)){s->win=me;return;}if(conn(s->b,op)){s->win=op;return;}}
 if(s->ply>=90)s->win=3;}
static int gen(St*s,int*m){ // resolves passes and ends
 for(;;){if(s->win)return 0;int k=legal(s,m);if(k)return k;if(G==4){s->win=3-s->t;return 0;}if(G==5){s->win=s->t;return 0;}s->pass++;s->t=3-s->t;if(s->pass>=2){finish(s);return 0;}}}
typedef struct{int ch,n,nx;float w;int8_t mv,pl;}Nd;static Nd*T;static int tn;
static int think(const St*r,int sims,float*val){tn=1;T[0]=(Nd){0,0,0,0,-1,(int8_t)(3-r->t)};for(int q=0;q<sims;q++){St s=*r;int pa[128],d=0,x=0;pa[d++]=0;int m[MX];
  while(1){int k=gen(&s,m);if(!k)break;if(!T[x].ch){if(T[x].n<2&&x)break;for(int i=k-1;i>0;i--){int j=ri(i+1),t=m[i];m[i]=m[j];m[j]=t;}int prev=0;for(int i=0;i<k;i++){T[tn]=(Nd){0,0,prev,0,(int8_t)m[i],s.t};prev=tn++;}T[x].ch=prev;}
   int b=0;float bv=-1,lg=logf(T[x].n+1);for(int c=T[x].ch;c;c=T[c].nx){float v=T[c].n?T[c].w/T[c].n+1.0f*sqrtf(lg/T[c].n):10+ri(100)*.01f;if(v>bv){bv=v;b=c;}}x=b;play(&s,T[x].mv);pa[d++]=x;if(T[x].n==0||d>120)break;}
  int k;while((k=gen(&s,m)))play(&s,m[ri(k)]);for(int i=0;i<d;i++){T[pa[i]].n++;T[pa[i]].w+=s.win==3?.5f:s.win==T[pa[i]].pl?1:0;}}
 int b=0;for(int c=T[0].ch;c;c=T[c].nx)if(!b||T[c].n>T[b].n)b=c;if(val)*val=T[b].w/T[b].n;return T[b].mv;}
static int game(int s1,int s2,int*len,int*lead,int*open){St s;memset(&s,0,sizeof s);s.last=-1;s.t=1;int m[MX],k,who=0;*lead=0;float v;while((k=gen(&s,m))){int mv;if(s.ply==0&&open)mv=*open>=0?*open:m[ri(k)];else mv=k==1?m[0]:think(&s,s.t==1?s1:s2,&v);if(k>1&&s.ply){int f=v>.58?s.t:v<.42?3-s.t:0;if(f&&f!=who){if(who)(*lead)++;who=f;}}play(&s,mv);}*len=s.ply;return s.win;}
int main(int c,char**a){S=88172645463325252ull^(atoi(a[1])*7919ull);for(int i=0;i<20;i++)rn();T=malloc(sizeof(Nd)*4000000);
 if(!strcmp(a[2],"scan")){int part=atoi(a[3]),j=0;for(int bd=0;bd<4;bd++)for(C=0;C<5;C++)for(E=0;E<6;E++)for(G=0;G<7;G++){if((j++)%2!=part)continue;if(c>4&&j<=atoi(a[4]))continue;board(bd);LN=(bd==2)?3:4;if((G==4||G==5)&&C==0&&E!=5)continue;
   int w[4]={0},L=0,ld=0,len,x;int n=16;for(int g=0;g<n;g++){w[game(60,60,&len,&x,0)]++;L+=len;ld+=x;}if(w[3]>4||L/n<8||L/n>60||w[1]>13||w[2]>13)continue;
   memset(w,0,sizeof w);L=ld=0;n=40;for(int g=0;g<n;g++){w[game(300,300,&len,&x,0)]++;L+=len;ld+=x;}int sk=0,m=30;for(int g=0;g<m;g++){int r=g&1?game(300,40,&len,&x,0):game(40,300,&len,&x,0);sk+=r==3?1:(r==1)==(g&1)?2:0;}
   printf("%d %d %d %d | p1 %d p2 %d dr %d | len %.1f lead %.2f skill %.2f\n",bd,C,E,G,w[1],w[2],w[3],(float)L/n,(float)ld/n,sk/2./m);fflush(stdout);}}
 else if(!strcmp(a[2],"rec")){board(1);C=4;E=1;G=2;LN=4;for(int g=0;g<atoi(a[3]);g++){St s;memset(&s,0,sizeof s);s.last=-1;s.t=1;int m[MX],k;while((k=gen(&s,m))){int mv=m[ri(k)];printf("%d:%d ",k,mv);play(&s,mv);}printf("= %d ",s.win);for(int i=0;i<36;i++)printf("%d",s.b[i]);puts("");}}
 else{int bd=atoi(a[3]);C=atoi(a[4]);E=atoi(a[5]);G=atoi(a[6]);LN=atoi(a[7]);int n=atoi(a[8]),hi=atoi(a[9]),lo=atoi(a[10]);board(bd);int w[4]={0},L=0,ld=0,len,x;for(int g=0;g<n;g++){w[game(hi,hi,&len,&x,0)]++;L+=len;ld+=x;}int sk=0;for(int g=0;g<n;g++){int r=g&1?game(hi,lo,&len,&x,0):game(lo,hi,&len,&x,0);sk+=r==3?1:(r==1)==(g&1)?2:0;}printf("bd%d C%d E%d G%d L%d @%d: p1 %d p2 %d dr %d | len %.1f lead %.2f | %d beats %d: %.2f\n",bd,C,E,G,LN,hi,w[1],w[2],w[3],(float)L/n,(float)ld/n,hi,lo,sk/2./n);}
}
