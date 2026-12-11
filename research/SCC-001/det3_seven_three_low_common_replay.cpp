// Exact normal-space envelope for the three-low rank-five, d=3 sector.
#include <array>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <vector>
using namespace std;
struct Pair { int a,b,dim; };
array<Pair,7> P;
vector<Pair> choices;
array<int,64> mask;
vector<vector<int>> cells[2];
long long profiles=0, polar_rank_two=0, exceptional_lows=0;
long long covered[2]={}, rank_five[2]={}, one_intersection[2]={};
int parity(int x){return __builtin_parity((unsigned)x);}
int pop(int x){return __builtin_popcount((unsigned)x);}
int swap_pairs(int x){return ((x&0x1555)<<1)|((x&0x2aaa)>>1);}
int rankv(const vector<int>& vs){
    int B[14]={},r=0;
    for(int x:vs)while(x){int j=31-__builtin_clz((unsigned)x);if(B[j])x^=B[j];else{B[j]=x;++r;break;}}
    return r;
}
int restrictions(int z){
    int a=0;
    for(int i=0;i<7;++i){if(z>>(2*i)&1)a^=P[i].a;if(z>>(2*i+1)&1)a^=P[i].b;}
    return a;
}
int dual_rank(Pair a,Pair b){return rankv({a.a,a.b,b.a,b.b});}
int dim_space(int bits){int n=pop(bits);assert(n&&!(n&(n-1)));return __builtin_ctz((unsigned)n);}
int normal(int I,const array<int,8>& K,const array<int,8>& pol){
    int m=mask[I],valid=0,rad=0;
    for(int k=0;k<8;++k)if(!(K[k]&m))valid|=1<<k;
    for(int k=0;k<8;++k)if((valid>>k&1)&&!(pol[k]&valid))rad|=1<<k;
    int n=dim_space(valid),b=dim_space(rad);
    assert(!((n+b)&1));
    if(pop(I)+(n+b)/2!=2)return -1;
    int N=0;
    auto add=[&](int x){assert(!restrictions(x));if(x){assert(!N||N==x);N=x;}};
    // All consistency relations on the zero pairs.
    for(int z=m;z;z=(z-1)&m)if(!restrictions(z))add(z);
    // Every residual radical vector gives a corrected polar normal.
    for(int k=1;k<8;++k)if(rad>>k&1){
        int v=swap_pairs(K[k]),a=restrictions(v),eta=m;
        while(restrictions(eta)!=a){assert(eta);eta=(eta-1)&m;}
        add(v^eta);
    }
    assert(N); // dimension 2a-d=1, before quotienting by the common rows
    return N;
}
void check(){
    ++profiles;
    array<int,8>K{},pol{};
    for(int k=0;k<8;++k)for(int i=0;i<7;++i)K[k]|=(parity(k&P[i].a)|(parity(k&P[i].b)<<1))<<(2*i);
    for(int k=0;k<8;++k)for(int l=0;l<8;++l)pol[k]|=parity(swap_pairs(K[k])&K[l])<<l;
    int rad=0;for(int k=0;k<8;++k)if(!pol[k])rad|=1<<k;
    if(dim_space(rad)!=1)return;
    ++polar_rank_two;
    array<int,64> N;N.fill(-1);
    for(int I=0;I<64;++I)if(pop(I)<=2)N[I]=normal(I,K,pol);
    if(N[1]<0||N[6]<0||N[24]<0)return;
    ++exceptional_lows;
    for(int f=0;f<2;++f){
        vector<int> rows;
        bool ok=true;
        for(auto& C:cells[f]){
            int z=0,n=0;for(int I:C)if(N[I]>=0){z^=N[I];++n;}
            if(!n){ok=false;break;}rows.push_back(z);
        }
        if(!ok)continue;
        ++covered[f];
        int r=rankv(rows);if(r>5)continue;
        ++rank_five[f];
        // N_high is the kernel of the projection onto the four outside coordinates
        // within the ambient annihilator of K0. Every required row annihilates K0.
        vector<int> outside;for(int z:rows){assert(!restrictions(z));outside.push_back(z>>10);}
        if(r-rankv(outside)<=1)++one_intersection[f];
    }
}
void enumerate(int i){
    if(i==7){check();return;}
    for(Pair p:choices){
        if(i==0&&!(p.a==1&&(p.dim==1||(p.dim==2&&p.b==2))))continue;
        if((i==2||i==4)&&dual_rank(P[i-1],p)!=3)continue;
        P[i]=p;enumerate(i+1);
    }
}
vector<vector<int>> flag_cells(int normal){
    bool seen[64]={};
    vector<vector<int>> out;
    for(int x=0;x<64;++x)if(!seen[x]&&parity((x^31)&normal)==0){
        vector<int> C;
        for(int j:{0,7,25,30}){
            int I=x^j;
            assert(parity((I^31)&normal)==0);
            seen[I]=true;C.push_back(I);
        }
        out.push_back(C);
    }
    assert(out.size()==8);
    return out;
}
int main(){
    choices.push_back({0,0,0});
    for(int i=1;i<8;++i)choices.push_back({i,0,1});
    for(int i=1;i<8;++i)for(int j=i+1;j<8;++j)if(j<(i^j))choices.push_back({i,j,2});
    assert(choices.size()==15);
    int nd=0;for(Pair a:choices)for(Pair b:choices)nd+=dual_rank(a,b)==3;
    assert(nd==98);
    for(int I=0;I<64;++I)for(int i=0;i<6;++i)if(I>>i&1)mask[I]|=3<<(2*i);
    int flats=0;vector<int> covering,cap_zero,remaining;
    for(int n=1;n<64;++n){
        if(parity(n&7)||parity(n&25))continue;
        ++flats;
        auto C=flag_cells(n);
        bool cover=true,zero_cubic=false;
        for(auto& c:C){
            int low=0,light=0;
            for(int I:c){low+=pop(I)<=2;light+=pop(I)<=3;}
            if(!low)cover=false;
            if(low==1&&light==1)zero_cubic=true;
        }
        if(!cover)continue;
        covering.push_back(n);
        assert(!parity(n&31));
        if(zero_cubic)cap_zero.push_back(n);else remaining.push_back(n);
    }
    assert(flats==15);
    assert((covering==vector<int>{6,24,32,62}));
    assert((cap_zero==vector<int>{6,24}));
    assert((remaining==vector<int>{32,62}));
    for(int f=0;f<2;++f)cells[f]=flag_cells(remaining[f]);
    enumerate(0);
    assert(profiles==4321800&&polar_rank_two==3774372&&exceptional_lows==2967636);
    assert(covered[0]==2091768&&rank_five[0]==415896&&one_intersection[0]==0);
    assert(covered[1]==346248&&rank_five[1]==18648&&one_intersection[1]==0);
    cout<<"{\"status\":\"PASS\",\"normalized_profiles\":"<<profiles<<",\"rank_two_polar\":"<<polar_rank_two<<",\"exceptional_low_profiles\":"<<exceptional_lows<<",\"flag_flats\":"<<flats<<",\"covering_flats\":"<<covering.size()<<",\"cap_zero_flats\":"<<cap_zero.size()<<",\"flats\":[";
    for(int f=0;f<2;++f){
        if(f)cout<<",";
        cout<<"{\"normal\":"<<remaining[f]<<",\"cover\":"<<covered[f]<<",\"rank_at_most_five\":"<<rank_five[f]<<",\"intersection_at_most_one\":"<<one_intersection[f]<<"}";
    }
    cout<<"]}\n";
}
