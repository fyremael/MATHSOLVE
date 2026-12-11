// Exact necessary-envelope exclusion for zero-absent rank three, k=3.
// All span arithmetic in F2^3. See RANK_THREE_AFFINE_SUPPORT.md.
#include <algorithm>
#include <array>
#include <cstdlib>
#include <iostream>
#include <map>
#include <set>
#include <utility>
#include <vector>
using namespace std;
void require(bool ok,const char* msg){if(!ok){cerr<<msg<<"\n";exit(1);}}
int join(int a,int b){
 int c=0;
 for(int i=0;i<8;i++)if(a>>i&1)for(int j=0;j<8;j++)if(b>>j&1)c|=1<<(i^j);
 return c;
}
int rk(int a){return __builtin_ctz(__builtin_popcount(a));}
int bit(int a,int u){return __builtin_parity(u&(a>>1))^(a&1);}
int main(){
 vector<int>S;
 for(int a=1;a<256;a+=2)if(join(a,a)==a)S.push_back(a);
 require(S.size()==16,"all subspaces");
 set<pair<vector<int>,vector<int>>> keys;
 long long flags=0,mass=0,cellpass=0;
 array<int,10>a{2,4,8};
 auto rec=[&](auto&&self,int j,int lo)->void{
  if(j<10){for(int x=lo;x<16;x++){a[j]=x;self(self,j+1,x);}return;}
  int r=count_if(a.begin(),a.end(),[](int v){return v>1;});
  if(r<6||r==10)return;
  array<int,8>I{};
  for(int u=0;u<8;u++)for(int i=0;i<10;i++)if(bit(a[i],u))I[u]|=1<<i;
  vector<int>low;int support=0;
  for(int u=0;u<8;u++){
   int w=__builtin_popcount(I[u]);
   if(w==0)return;
   if(w<=2){low.push_back(u);support|=I[u];}
  }
  require(low.size()<=5,"support versus low flag lemma");
  if(low.empty())return;
  flags++;
  for(int x=0;x<10;x++)for(int y=x;y<10;y++)for(int z=y;z<10;z++){
   // 3 selected coordinates, at most 2 per pair, at least one outside support.
   if(x==z||(a[x]>1&&a[y]>1&&a[z]>1))continue;
   int total=0;array<int,8>m{};
   for(int u:low){
    int i=I[u];
    m[u]=(__builtin_popcount(i)==1?2:1)<<((i>>x&1)+(i>>y&1)+(i>>z&1));
    total+=m[u];
   }
   if(total<8)continue;
   mass++;
   for(int l=1;l<8;l++){
    array<int,8>cells{};
    // k=3: four cells, each needs two units; both packet types capped at two.
    for(int u:low)cells[min(u,u^l)]+=min(2,m[u]);
    if(count_if(cells.begin(),cells.end(),[](int v){return v>=2;})!=4)continue;
    cellpass++;
    vector<int>b;
    for(int i=0;i<10;i++)if(support>>i&1)b.push_back(a[i]);
    sort(b.begin(),b.end());
    keys.emplace(b,low);
   }
  }
 };
 rec(rec,3,0);
 require(flags==39407&&mass==87297&&cellpass==7916&&keys.size()==85,"flag census");
 cout<<"flag profiles "<<flags<<" mass extensions "<<mass<<" k3 cell extensions "<<cellpass<<" keys "<<keys.size()<<"\n";
 long long tuples=0,pass=0,unit=0,polar=0;
 for(const auto& key:keys){
  const auto &a=key.first,&u=key.second;
  int n=a.size(),m=u.size();
  vector<int>p(n+1),I(m);
  for(int j=0;j<m;j++)for(int i=0;i<n;i++)if(bit(a[i],u[j]))I[j]|=1<<i;
  auto spans=[&](auto&&self,int i)->void{
   if(i<n){
    for(int s:S)if(rk(s)<=2){
     bool ok=true;
     for(int j=0;j<8;j++)if((s>>j&1)&&__builtin_parity(j&(a[i]>>1)))ok=false;
     if(ok){p[i]=s;self(self,i+1);}
    }
    return;
   }
   // Necessary chronology on the retained endpoints. Outside positions relaxed.
   int done=0;
   for(int rep=0;rep<n;rep++)for(int j=0;j<n;j++)if(!(done>>j&1)){
    bool ok=true;
    for(int l=0;l<n;l++)if(!(done>>l&1))for(int v=0;v<8;v++)
     if((p[j]>>v&1)&&__builtin_parity(v&(a[l]>>1)))ok=false;
    if(ok)done|=1<<j;
   }
   if(done!=(1<<n)-1)return;
   for(int w:S){
    p[n]=w;
    int all=1;for(int s:p)all=join(all,s);
    if(all!=255)continue;
    bool ok=true;
    for(int j=0;j<n;j++)if(rk(p[j])<=1){
     int c=1;for(int l=0;l<=n;l++)if(l!=j)c=join(c,p[l]);
     if(c!=255)ok=false;
    }
    if(!ok)continue;
    tuples++;
    vector<int>C(m),d(m);
    for(int j=0;j<m;j++){
     int c=w;for(int l=0;l<n;l++)if(!(I[j]>>l&1))c=join(c,p[l]);
     C[j]=c;d[j]=3-rk(c);
    }
    // The actual affine offset is unknown: enumerate all eight choices.
    for(int b=0;b<8;b++){
     vector<int>mass(m);
     for(int j=0;j<m;j++){
      if(!(C[j]>>(u[j]^b)&1))continue;
      // A singleton may have a two-dimensional symplectic fibre.
      if(__builtin_popcount(I[j])==1){if(d[j]<=1)mass[j]=2;}
      else if(d[j]<=1)mass[j]=1<<d[j];
     }
     int total=0;for(int v:mass)total+=v;
     if(total<8)continue;
     for(int l=1;l<8;l++){
      array<int,8>cells{};
      for(int j=0;j<m;j++)cells[min(u[j],u[j]^l)]+=mass[j];
      if(count_if(cells.begin(),cells.end(),[](int x){return x>=2;})!=4)continue;
      pass++;
      require(m==4&&all_of(mass.begin(),mass.end(),[](int x){return x==2;}),"four saturated packets");
      vector<int>singles,edges;
      for(int j=0;j<m;j++)(__builtin_popcount(I[j])==1?singles:edges).push_back(j);
      require(singles.size()==2&&edges.size()==2,"two singleton two edge flags");
      int i0=__builtin_ctz(I[singles[0]]),i1=__builtin_ctz(I[singles[1]]);
      if(n==3){
       int c=3-i0-i1;
       require((I[edges[0]]|I[edges[1]])==7&&(I[edges[0]]&I[edges[1]])==(1<<c),"common third endpoint");
       // Full flags differ by e_c, so c is a unit direction in V.
       int other=join(join(p[i0],p[i1]),w);
       require(rk(p[c])<2||rk(other)<3,"unit flag rank or deletion loss contradiction");
       unit++;
      }else{
       require(n==6&&p[i0]==1&&p[i1]==1,"two zero-column singleton pairs");
       require(d[singles[0]]==0&&d[singles[1]]==0,"zero singleton deletion loss");
       int line=1|(1<<(u[singles[0]]^u[singles[1]]));
       bool found=false;
       for(int e:edges){
        int span=1;
        for(int j=0;j<n;j++)if(I[e]>>j&1)span=join(span,p[j]);
        if((span&~line)==0)found=true;
       }
       require(found,"edge in singleton-difference line");
       polar++;
      }
     }
    }
   }
  };
  spans(spans,0);
 }
 require(tuples==135894&&pass==1056&&unit==864&&polar==192,"exact span and contradiction census");
 cout<<"span tuples "<<tuples<<" saturated extensions "<<pass<<" unit excluded "<<unit<<" polar excluded "<<polar<<" survivors 0\nPASS\n";
}
