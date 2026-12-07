#include <cstdio>
#include <algorithm>
#include <vector>
#include <array>
#include <cstdint>
#include <functional>
#include <cassert>
using H=std::array<int,6>;
struct C {long long matrices=0,live=0,rank=0,norm=0,tail=0,sv=0,joint=0;int maxS=0,maxL=0;} count[5];
long long sectors[2][2][2]={};
int a[5],b[5];long long lower[100],tails[101];
int rk(int n){int B[5]={},r=0;for(int j=0;j<n;j++)for(int v:{a[j],b[j]})while(v){int i=31-__builtin_clz(v);if(B[i])v^=B[i];else{B[i]=v;r++;break;}}return r;}
void dfs(int j,const H *old,int used){
 if(j==5){
  int k=rk(j);auto &v=count[k];v.matrices++;
  int inter=0,detmask=0;
  if(k==2){
   int B[5]={};for(int i=0;i<5;i++)for(int z:{a[i],b[i]})while(z){int p=31-__builtin_clz(z);if(B[p])z^=B[p];else{B[p]=z;break;}}
   int h2=0;for(int z:B)if(z)h2=z;
   for(int i=0;i<5;i++){
    if((h2>>i&1)&&(a[i]||b[i]))inter=1;
    if(a[i]&&b[i]&&a[i]!=b[i])detmask|=1<<i;
   }
  }
  for(int c=0;c<32;c++)if((c|used)==31){
   v.live++;int cross=__builtin_popcount(c&detmask)&1;if(k==2)sectors[inter][cross][0]++;const auto &h=old[c];int S=0,L=0;
   for(int i=0;i<=5;i++){S+=h[i];L+=h[i]<<(5-i);}
   v.maxS=std::max(v.maxS,S);v.maxL=std::max(v.maxL,L);
   if(S<100)continue;v.rank++;if(L<300)continue;v.norm++;
   int n=0,remain=L;bool tail=true,sv=true;
   for(int i=0;i<=5;i++)if(h[i]){
     if(n<100 && lower[n]>(1024000000LL>>i))sv=false;
     n+=h[i];remain-=h[i]<<(5-i);
     if(n<100 && tails[n]>8000000LL*remain)tail=false;
   }
   if(tail)v.tail++;if(sv)v.sv++;if(tail&&sv){v.joint++;if(k==2)sectors[inter][cross][1]++;}
  }
  return;
 }
 for(a[j]=0;a[j]<(1<<j);a[j]++)for(b[j]=0;b[j]<(1<<j);b[j]++){H S[32]{};for(int c=0;c<(1<<j);c++){S[c]=old[c];for(int i=0;i<=j;i++)S[c|(1<<j)][i+1]=old[c][i]+old[c^a[j]][i]+old[c^b[j]][i]+old[c^a[j]^b[j]][i];}dfs(j+1,S,used|a[j]|b[j]);}
}
int main(){int p[]={6928,6377,5656,4898,4898,4898,4898,4406,4000,1970};int m=0;for(int x:p)for(int y:p)lower[m++]=x*y;std::sort(lower,lower+100,std::greater<long long>());for(int i=99;i>=0;i--)tails[i]=tails[i+1]+lower[i];printf("nuclear threshold %lld\n",(tails[0]+7999999)/8000000);H S[1]{};S[0][0]=1;dfs(0,S,0);for(int k=0;k<5;k++){auto v=count[k];printf("%d matrices=%lld live=%lld rank=%lld norm=%lld tail=%lld sv=%lld joint=%lld maxS=%d maxL=%d\n",k,v.matrices,v.live,v.rank,v.norm,v.tail,v.sv,v.joint,v.maxS,v.maxL);}
 for(int i=0;i<2;i++)for(int j=0;j<2;j++)printf("rank2 inter=%d cross=%d live=%lld surviving=%lld\n",i,j,sectors[i][j][0],sectors[i][j][1]);
}
