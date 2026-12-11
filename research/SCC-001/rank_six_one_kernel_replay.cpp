// Exact necessary-envelope exclusion of rank six, two slack, zero flag present, k=1.
// 10 raw pairs, 6 independent feedback rows, 16-dimensional target frequency space.
// Integer units of 1/16 of normalized circular mass; eight units per quotient cell.
// This enumerates relaxed profiles, not circuits. See RANK_SIX_ONE_KERNEL_PARITY.md.
#include <algorithm>
#include <array>
#include <iostream>
#include <vector>
#include <set>
#include <map>
#include <cstdlib>
using namespace std;
void require(bool x,const char* m){if(!x){cerr<<m<<"\n";exit(1);}}
using A=array<int,10>;
struct Term{int i,j,label,m;};
int main(){
 vector<array<int,64>> Q;
 set<vector<int>> spaces;
 for(int i=1;i<64;i++)for(int j=i+1;j<64;j++)for(int l=j+1;l<64;l++){
  vector<int>s={0,i,j,l,i^j,i^l,j^l,i^j^l};sort(s.begin(),s.end());
  if(unique(s.begin(),s.end())!=s.end()||!spaces.insert(s).second)continue;
  array<int,64> q{};map<int,int> ids;
  for(int x=0;x<64;x++){int r=64;for(int y:s)r=min(r,x^y);if(!ids.count(r))ids[r]=ids.size();q[x]=ids[r];}
  Q.push_back(q);
 }
 require(Q.size()==1395,"all common quotients");
 cout<<"quotients "<<Q.size()<<endl;
 long long graph=0,mass=0,qt=0,qp=0,ztest=0,zpass=0,post=0,last=0,finalpass=0;
 for(int a=0;a<=2;a++)for(int b=0;b<=6-a;b++){
  int r=5-2*a-b;if(r<0)continue;
  A p{};for(int i=0;i<6;i++)p[i]=i<a?2:i<a+b?1:0;
  for(int x=0;x<3;x++)for(int y=0;y<=x;y++)for(int z=0;z<=y;z++){
   if(x+y+z>r)continue;
   p[6]=x;p[7]=y;p[8]=z;p[9]=min(2,6-2*a-b-x-y-z);
   A h{};h[6]=1;h[7]=2;h[8]=4;h[9]=8;
   auto rec=[&](auto&&self,int i)->void{
    if(i<6){for(int s=(i&&p[i]==p[i-1]?h[i-1]:0);s<8;s++){h[i]=s;self(self,i+1);}return;}
    graph++;
    vector<Term> T={{-1,-1,0,4}};int total=4;
    for(int j=0;j<9;j++)if(!h[j]){int m=2<<p[j];T.push_back({j,-1,j<6?1<<j:0,m});total+=m;}
    for(int j=0;j<9;j++)for(int l=j+1;l<9;l++)if(h[j]==h[l]){
     int m=min(8,1<<(p[j]+p[l]));T.push_back({j,l,(j<6?1<<j:0)^(l<6?1<<l:0),m});total+=m;
    }
    if(total<64)return;
    mass++;
    for(auto &q:Q){
     qt++;array<int,8> m{};for(auto t:T)m[q[t.label]]+=t.m;
     if(*min_element(m.begin(),m.end())<8)continue;
     qp++;
     // z_i marks nonzero restriction of the common kernel to pair i.
     for(int Z=1;Z<1024;Z++){
      ztest++;array<int,8> m{},even{},om{},omax{};
      for(auto t:T){
       int l=q[t.label];if(t.i<0){m[l]+=4;om[l]+=4;omax[l]=max(omax[l],4);continue;}
       bool zi=Z>>t.i&1,zj=t.j>=0&&(Z>>t.j&1);
       if(t.j>=0&&!zi&&!zj)continue;
       int v=t.m;
       // d_I<=2|I|-1 when z touches I, so cap raw exponent accordingly.
       if(t.j<0&&zi)v=min(v,4);
       if(t.j>=0)v=min(v,8);
       if(t.j<0&&zi){m[l]+=v;om[l]+=v;omax[l]=max(omax[l],v);}
       else{even[l]+=v;m[l]+=v;}
      }
      bool ok=true;
      for(int l=0;l<8;l++){
       // if only one odd packet it must be identically zero by parity.
       m[l]=even[l]+min(om[l],2*(om[l]-omax[l]));
       if(m[l]<8){ok=false;break;}
      }
      if(!ok)continue;
      zpass++;
      require(all_of(h.begin(),h.begin()+6,[](int x){return x==0;}),"all six information flags are independent coordinate flags");
      // Mandatory row on every nonzero quotient group, and outside group.
      array<int,8> G{};
      for(int i=0;i<6;i++)if((Z>>i&1)&&q[1<<i])G[q[1<<i]]|=1<<i;
      G[0]=Z&960; // all outside pairs
      int forced=0,optional=0;
      for(int i=0;i<10;i++)if(Z>>i&1){if(p[i]==2)forced|=1<<i;else if(p[i]==1)optional|=1<<i;}
      for(int S=optional;;S=(S-1)&optional){
       int selected=S|forced;bool good=true;
       for(int g:G)if(g&&!(g&selected)){good=false;break;}
       if(good){
        array<int,8> ev{},od{},omax2{};
        for(auto t:T){
         int l=q[t.label];if(t.i<0){od[l]+=4;omax2[l]=max(omax2[l],4);continue;}
         bool zi=Z>>t.i&1,zj=t.j>=0&&(Z>>t.j&1);
         if(t.j>=0&&!zi&&!zj)continue;
         int I=(1<<t.i)|(t.j<0?0:1<<t.j),pi=p[t.i]+(t.j<0?0:p[t.j]);
         int d=pi;
         for(int g:G)if(g&&(g&selected&~I)==0&&(g&~I))d--;
         // restriction of z on I nonzero => d<=2|I|-1.
         if(zi||zj)d=min(d,t.j<0?1:3);
         if(d<0){good=false;break;}
         int v=min(8,(t.j<0?2:1)<<d);
         if(t.j<0&&zi){od[l]+=v;omax2[l]=max(omax2[l],v);}
         else ev[l]+=v;
        }
        for(int l=0;l<8;l++)if(ev[l]+min(od[l],2*(od[l]-omax2[l]))<8)good=false;
        if(good){
         post++;
         // Enumerate exact 6 selected columns; canonical per-pair polar row on z support.
         int c=0;array<int,10> C{};array<int,20> owner{},ell{},zb{},sel{};sel.fill(-1);
         for(int i=0;i<10;i++)for(int j=0;j<2;j++){
          int t=2*i+j;owner[t]=i;
          if(j<p[i]){sel[t]=c;C[i]|=1<<c;c++;}
         }
         require(c==6,"actual column count");
         for(int i=0;i<10;i++)if(Z>>i&1){
          int j=(selected>>i&1)?0:1;ell[2*i+j]=1;zb[2*i+(j^1)]=1;
         }
         array<int,6> allowed{};allowed.fill(1023);
         auto ub=[&](Term t)->int{
          if(t.i<0)return 4;
          bool zi=Z>>t.i&1,zj=t.j>=0&&(Z>>t.j&1);
          if(t.j>=0&&!zi&&!zj)return 0;
          int I=(1<<t.i)|(t.j<0?0:1<<t.j),pi=p[t.i]+(t.j<0?0:p[t.j]);
          int d=pi;
          for(int g:G)if(g&&(g&selected&~I)==0&&(g&~I))d--;
          if(zi||zj)d=min(d,t.j<0?1:3);
          return min(8,(t.j<0?2:1)<<d);
         };
         for(auto t:T)if(t.i>=0){
          int I=(1<<t.i)|(t.j<0?0:1<<t.j),pi=p[t.i]+(t.j<0?0:p[t.j]);
          int full=(t.j<0?2:1)<<pi,v=ub(t);
          if(!v||v!=full)continue;
          int l=q[t.label];int e=0,o=0,om=0;
          for(auto u:T)if(q[u.label]==l){
           int m=ub(u);if(u.i==t.i&&u.j==t.j)m/=2;
           if(u.i<0||(u.j<0&&(Z>>u.i&1))){o+=m;om=max(om,m);}else e+=m;
          }
          if(e+min(o,2*(o-om))>=8)continue;
          int bits=C[t.i]|(t.j<0?0:C[t.j]);
          for(int j=0;j<6;j++)if(bits>>j&1)allowed[j]&=I;
         }
         // local parity row equations: xor of selected rows on each group = actual ell.
         // And common z is annihilated by R. Enumerate possible columns, accumulate Rz.
         bool rowok=true;array<bool,64> reach{};reach[0]=true;
         for(int j=0;j<20;j++){
          int i=owner[j],mask=0;for(int k=0;k<6;k++)if(allowed[k]>>i&1)mask|=1<<k;
          array<bool,64> poss{};
          for(int v=mask;;v=(v-1)&mask){
           bool valid=sel[j]<0||v==(1<<sel[j]);
           for(int g:G)if(g){
            int coeff=0;
            for(int u=0;u<20;u++)if(sel[u]>=0&&ell[u]&&(g>>owner[u]&1))coeff|=1<<sel[u];
            if((__builtin_popcount(v&coeff)&1)!=((g>>i&1)&&ell[j]))valid=false;
           }
           if(valid)poss[v]=true;
           if(!v)break;
          }
          if(none_of(poss.begin(),poss.end(),[](bool x){return x;})){rowok=false;break;}
          if(zb[j]){array<bool,64> nex{};for(int u=0;u<64;u++)if(reach[u])for(int v=0;v<64;v++)if(poss[v])nex[u^v]=true;reach=nex;}
         }
         if(rowok&&reach[0]){
          last++;
          require(p==A{2,1,1,1,0,0,0,0,0,1},"last column profile");
          require((Z&63)==62,"last variable kernel support");
          require(q[16]==0&&q[32]==0,"two unweighted zero-cell singleton flags");
          set<int> cells;for(int i=0;i<4;i++)cells.insert(q[1<<i]);
          require(cells.size()==4&&!cells.count(0),"other singleton cells distinct nonzero");
          require((G[1]|G[2]|G[3]|G[4]|G[5]|G[6]|G[7])==14,"three nonzero singleton polar rows");
          // B(z,.) = sum of local polar rows. Three are in R by parity,
          // as is the outside sum. Remaining polar rows on 4,5 are
          // nonzero, disjoint and invisible on C. Their sum is not in R.
          // Therefore all-active packet is supported on HALF its cell.
          require(p[4]==0&&p[5]==0&&(Z&48)==48,"nonzero polar remainder invisible on C");
          int zero_bound=2; // all-active
          for(auto t:T)if(t.i>=0&&q[t.label]==0)zero_bound+=ub(t);
          require(zero_bound==7,"zero cell mass at most seven");
          if(zero_bound>=8)finalpass++;

         }
        }
       }
       if(!S)break;
      }
     }
    }
   };rec(rec,0);
  }
 }
 require(graph==509604&&mass==44&&qt==61380&&qp==1220,"exact flag/quotient counts");
 require(ztest==1248060&&zpass==1056&&post==450&&last==9&&finalpass==0,"exact common parity census");
 cout<<"graph "<<graph<<" mass "<<mass<<" quotient tests "<<qt<<" quotient pass "<<qp
     <<" kernel tests "<<ztest<<" parity pass "<<zpass<<" mandatory row pass "<<post
     <<" forced row pass "<<last<<" final "<<finalpass<<"\nPASS\n";
}
