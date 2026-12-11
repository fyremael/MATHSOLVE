// Exhaustive GL(3,2) x GL(3,2) and transpose orbits of 3D constraint spaces.
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <unordered_set>
#include <vector>
using namespace std;
using I=uint64_t;
I key(int a,int b,int c){
    int x[7]={a,b,c,a^b,a^c,b^c,a^b^c};
    sort(x,x+7);I k=0;for(int v:x)k=(k<<9)|v;return k;
}
array<int,3> decode(I v){
    int a=(v>>54)&511,b=(v>>45)&511,c=(v>>36)&511;
    if(c==(a^b))c=(v>>27)&511;
    return {a,b,c};
}
int main(){
    unordered_set<I> S;S.reserve(900000);
    for(int a=1;a<512;a++)for(int b=a+1;b<512;b++)
        for(int c=b+1;c<512;c++)if(c!=(a^b))S.insert(key(a,b,c));
    assert(S.size()==788035);
    vector<array<int,512>> maps;
    for(int i=0;i<3;i++)for(int j=0;j<3;j++)if(i!=j)
        for(int t=0;t<2;t++){
            array<int,512> m;
            for(int v=0;v<512;v++){
                int x=v;
                for(int k=0;k<3;k++)if(v>>(t?3*k+i:3*i+k)&1)
                    x^=1<<(t?3*k+j:3*j+k);
                m[v]=x;
            }
            maps.push_back(m);
        }
    array<int,512> m;
    for(int v=0;v<512;v++){
        m[v]=0;
        for(int i=0;i<3;i++)for(int j=0;j<3;j++)
            if(v>>(3*i+j)&1)m[v]^=1<<(3*j+i);
    }
    maps.push_back(m);
    int n=0,total=0;
    while(!S.empty()){
        I p=*S.begin(),mn=p;vector<I> q{p};S.erase(p);
        for(size_t k=0;k<q.size();k++){
            I v=q[k];mn=min(mn,v);auto [a,b,c]=decode(v);
            for(auto &m:maps){
                I w=key(m[a],m[b],m[c]);if(S.erase(w))q.push_back(w);
            }
        }
        auto [a,b,c]=decode(mn);
        cout<<a<<" "<<b<<" "<<c<<" "<<q.size()<<"\n";
        n++;total+=q.size();
    }
    assert(n==68&&total==788035);
}
