// Exact necessary-envelope census for det3, seven gates, rank six, d=3.
#include <algorithm>
#include <array>
#include <cassert>
#include <iostream>
#include <utility>
#include <vector>
using namespace std;

struct Pair { int a,b,d; };
vector<Pair> choices;
array<Pair,7> P;
vector<vector<int>> cells;
vector<pair<int,int>> mandatory;
int type_id, source;
long long complete_count, cover_count, source_count, capacity_count;

int parity(int x){return __builtin_parity((unsigned)x);}
int rankv(const vector<int>& vs){
    int B[16]={},r=0;
    for(int x:vs) while(x){
        int k=31-__builtin_clz((unsigned)x);
        if(B[k]) x^=B[k]; else {B[k]=x;++r;break;}
    }
    return r;
}
int pair_rank(Pair x,Pair y){return rankv({x.a,x.b,y.a,y.b});}
int restriction(int z){
    int a=0;
    for(int i=0;i<7;++i){
        if(z>>(2*i)&1)a^=P[i].a;
        if(z>>(2*i+1)&1)a^=P[i].b;
    }
    return a;
}
int polar_on_K(int k,int l){
    int v=0;
    for(Pair p:P) v^=(parity(k&p.a)*parity(l&p.b))^(parity(k&p.b)*parity(l&p.a));
    return v;
}
int polar_ambient(int k){
    int v=0;
    for(int i=0;i<7;++i)
        v|=(parity(k&P[i].b)|(parity(k&P[i].a)<<1))<<(2*i);
    return v;
}
array<int,64> low_normals(){
    array<int,64> N; N.fill(-1);
    int rad=0,nrad=0;
    for(int k=1;k<8;++k){
        bool ok=true;
        for(int l=1;l<8;++l) if(polar_on_K(k,l)){ok=false;break;}
        if(ok){rad=k;++nrad;}
    }
    if(nrad!=1)rad=0;
    if(rad)N[0]=polar_ambient(rad);
    for(int i=0;i<6;++i){
        Pair p=P[i];
        if(p.d==1&&rad&&parity(rad&p.a))N[1<<i]=2<<(2*i);
        if(p.d==2){
            int k=1;while(parity(k&p.a)||parity(k&p.b))++k;
            assert(k<8);
            int z=polar_ambient(k),a=restriction(z),t=0;
            for(;t<4;++t)if(((t&1?p.a:0)^(t&2?p.b:0))==a)break;
            assert(t<4);
            N[1<<i]=z^(t<<(2*i)); // zero-pair section correction
            assert(!restriction(N[1<<i]));
        }
    }
    for(int i=0;i<6;++i)for(int j=i+1;j<6;++j){
        if(pair_rank(P[i],P[j])!=3)continue;
        for(int t=1;t<16;++t){
            int z=((t&3)<<(2*i))|((t>>2)<<(2*j));
            if(!restriction(z)){N[(1<<i)|(1<<j)]=z;break;}
        }
        assert(N[(1<<i)|(1<<j)]>0);
    }
    return N;
}
void check(){
    vector<int> all;
    for(Pair p:P){all.push_back(p.a);all.push_back(p.b);}
    if(rankv(all)!=3)return;
    ++complete_count;
    auto N=low_normals();
    vector<int> R;
    for(const auto& cell:cells){
        int n=0,z=0;
        for(int x:cell)if(N[x]>=0){++n;z^=N[x];}
        if(!n)return;
        R.push_back(z);
    }
    ++cover_count;
    for(int z:R)if(z&(3<<(2*source)))return;
    ++source_count;
    bool ok=false;
    for(int z=1;z<4;++z){
        int w=z<<12;
        if(restriction(w))continue;
        R.push_back(w);if(rankv(R)<=6)ok=true;R.pop_back();
    }
    if(!ok)return;
    ++capacity_count;
    cout<<"P "<<type_id<<" "<<source;
    for(Pair p:P)cout<<" "<<p.a<<" "<<p.b;
    cout<<"\n";
}
void enumerate(int k){
    if(k==7){check();return;}
    for(Pair p:choices){
        if(k==6&&p.d==2)continue;
        if(k==source&&!(p.d==0||(p.d==1&&p.a==1)||(p.d==2&&p.a==1&&p.b==2)))continue;
        bool ok=true;
        for(auto [i,j]:mandatory)if(j==k&&pair_rank(P[i],p)!=3){ok=false;break;}
        if(!ok)continue;
        P[k]=p;enumerate(k+1);
    }
}
int main(int argc,char** argv){
    choices.push_back({0,0,0});
    for(int i=1;i<8;++i)choices.push_back({i,0,1});
    for(int i=1;i<8;++i)for(int j=i+1;j<8;++j)if(j<(i^j))choices.push_back({i,j,2});
    assert(choices.size()==15);
    if(argc==2&&string(argv[1])=="--normals"){
        int n;cin>>n;
        for(int t=0;t<n;++t){
            for(auto& p:P){cin>>p.a>>p.b;p.d=(p.a!=0)+(p.b!=0);}
            auto N=low_normals();
            for(int x:N)cout<<x<<" ";
            cout<<"\n";
        }
        return 0;
    }
    const int Js[4][4]={{0,1,62,63},{0,3,61,62},{0,7,56,63},{0,7,57,62}};
    const vector<vector<int>> sources={{0,1},{0,2},{0},{0,1,3}};
    for(type_id=0;type_id<4;++type_id){
        cells.clear();mandatory.clear();bool seen[64]={};
        for(int x=0;x<64;++x)if(!seen[x]){
            vector<int> low;
            for(int j:Js[type_id]){
                int y=x^j;seen[y]=true;
                if(__builtin_popcount((unsigned)y)<=2)low.push_back(y);
            }
            assert(!low.empty());
            cells.push_back(low);
            if(low.size()==1&&__builtin_popcount((unsigned)low[0])==2){
                int i=__builtin_ctz((unsigned)low[0]),j=__builtin_ctz((unsigned)(low[0]&(low[0]-1)));
                mandatory.push_back({i,j});
            }
        }
        for(int s:sources[type_id]){
            source=s;complete_count=cover_count=source_count=capacity_count=0;
            enumerate(0);
            cout<<"S "<<type_id<<" "<<source<<" "<<complete_count<<" "<<cover_count<<" "<<source_count<<" "<<capacity_count<<"\n";
        }
    }
}
