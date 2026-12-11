// Exact necessary envelope for 10 ANDs, rank 6, zero flag absent.
// Integer units 1/16 of normalised modulo-eight mass; requirement 64.
#include <algorithm>
#include <array>
#include <cstdlib>
#include <iostream>
#include <map>
using namespace std;
void require(bool x,const char* msg){if(!x){cerr<<msg<<"\n";exit(1);}}
int main(){
 for(int fixed=0;fixed<2;fixed++)for(int k=0;k<=1;k++){
  long long tests=0,pass=0,dimension=0,chronology=0; int mx=0;
  map<int,int> maxoff;
  for(int a=0;a<=3;a++)for(int b=0;b<=6-a;b++){
   int r=5-2*a-b;if(r<0)continue;
   array<int,10> p{};
   for(int i=0;i<6;i++)p[i]=i<a?2:i<a+b?1:0;
   for(int x=0;x<3;x++)for(int y=0;y<=x;y++)for(int z=0;z<=y;z++){
    if(x+y+z>r)continue;
    p[6]=x;p[7]=y;p[8]=z;
    // Reserve one selected coordinate after the latest nonzero row.
    // Enlarge terminal weight to two if its constant flag is one.
    p[9]=fixed?2:min(2,6-(2*a+b+x+y+z));
    array<int,10>w{};for(int i=0;i<10;i++)w[i]=1<<p[i];
    for(int v=0;v<8;v++){
     if(!fixed&&!v)continue;
     array<int,10>h{};h[6]=1;h[7]=2;h[8]=4;h[9]=8;
     int target=v|(fixed?8:0);
     auto rec=[&](auto&&self,int i)->void{
      if(i<6){
       // Permute information indices of equal weight without changing bounds.
       for(int s=(i&&p[i]==p[i-1]?h[i-1]:0);s<8;s++){h[i]=s;self(self,i+1);}
       return;
      }
      int cap=16>>k,total=0,raw=0;
      array<int,10>degree{};
      for(int j=0;j<10;j++)if(h[j]==target){int m=2*w[j];total+=min(cap,m);raw+=m;degree[j]++;}
      for(int j=0;j<10;j++)for(int l=j+1;l<10;l++)if((h[j]^h[l])==target){
       int m=w[j]*w[l];total+=min(cap,m);raw+=m;degree[j]++;degree[l]++;
      }
      tests++;mx=max(mx,total);maxoff[target]=max(maxoff[target],total);
      if(total<64)return;
      pass++;
      require(!fixed&&total==64&&raw==64,"saturation and terminal zero");
      require(target==1||target==2||target==4,"one outside bit");
      int na=0,nb=0,pa=0,pb=0;
      for(int j=0;j<10;j++){
       if(h[j]==0){na++;pa+=p[j];}
       else if(h[j]==target){nb++;pb+=p[j];}
       else {require(j>=6,"all information rows in the two groups");continue;}
       if(p[j])require(degree[j]>=2,"two distinct supports per selected row");
      }
      require(na+nb==7 && pa+pb==5,"support and shared row counts");
      // The affine flag direction space is all A coordinates plus even B.
      // Saturated local rows at A annihilate even B, and those at B annihilate A.
      if(pa>na||pb>nb-1){dimension++;return;}
      // If B attains its whole dual, the B feedback projection uses B pairs
      // alone. Its latest row is zero; even parity then loses a dimension.
      require(pb==nb-1 && nb>=2,"chronology saturation");
      chronology++;
     };
     rec(rec,0);
    }
   }
  }
  require(tests==(fixed?4076832:3567228),"complete profile count");
  require(mx==(fixed?(k?52:60):64),"maximum");
  require(pass==(fixed?0:k?1:10),"mass survivors");
  require(dimension+chronology==pass,"all survivors excluded");
  cout<<"terminal="<<fixed<<" k="<<k<<" tests="<<tests<<" max="<<mx
      <<" saturated="<<pass<<" dimension_excluded="<<dimension
      <<" chronology_excluded="<<chronology<<" survivors=0\n";
 }
 cout<<"PASS\n";
}
