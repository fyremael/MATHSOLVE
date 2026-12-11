# YM-D003 — actual separated-time orientation correlations and scalar mixing diagnostic

**Status:** exact finite-period Gaussian clover reference, mixing-invariant positive-time Gram diagnostic, six-chain exploratory actual periodic SU(2) correlation pilot. No stationary equilibration, matched continuum normalization, infrared orientation retention, mass gap or certification.

Derivation base 9b36fac2103276f4df64503efe53492e69b556f7. Consumes protected #1613 at 84add9458a14a8768432cfd10dcd28c15f2c40c3 and #1610. CONTROL 48d3c06721a4475b920ea9bbbca40ad4 exact source and AGENTS. Programme #4308 merged 2713392940123c3e92adab31c152442ab0c18683; #4320 submitted. No controller/claim change.

## 1. Actual measured source and frozen protocol

Use the same actual fundamental periodic Wilson law and single-link heatbath plus two sequential energy-preserving overrelaxation sweeps of #1557. In contrast to four-dimensional flow, restrict all flow staples and updated links to the three spatial directions. Measure imaginary clover fields B_i (three oriented spatial planes, four oriented plaquettes averaged at each basepoint, scalar part removed). Using the traceless contrast Z(p,q) of #1613, measure the cubic-symmetric pair average and the ordinary magnetic magnitude, with bare normalization

$$
Z_\beta(x)=\tfrac{\beta^2}{3}\sum_{i<j}Z(B_i(x),B_j(x)),\qquad
S_\beta(x)=\tfrac\beta3\sum_i|B_i(x)|^2.
$$

This clover and pair-average discretization is a deliberate modification of the previous single-pair based plaquette candidate; it shares its smooth classical scaling but is not assumed to have identical quantum normalization. The beta factors give a fixed Gaussian comparison in the tangent normalization. Classical physical scaling would multiply Z by a^-8 and S by a^-4, not a proved operator renormalization. Use local point-to-point temporal correlations averaged over all basepoints, not spatial zero-momentum projected correlators.

Frozen before measurement: two nominally matched boxes ell=8 beta=2.70 s=.5 and ell=12 beta=2.85 s=1.125, where s=L^2/a^2. Relative a=1,2/3; same R and L. These couplings reuse exploratory choices from #1557, not independent tuning in the present observable or proof of a matched renormalized trajectory. Three starts cold/hot/cold per box, seeds 12411-12413 and 12421-12423. Burn 120 sweeps, 24 records per chain, 5 sweeps between records; max flow step .035 normalized midpoint. Source and protocol digests recorded before running in CONTROL df1c1b4475b94f34b57661c6d9f17738. All 144 records completed; no failures excluded. Tests include existing four-dimensional sampler/force tests, spatial force finite differences, monotone test flow, gauge invariance of both clover observables after spatial flow, and bit-identical slice-zero measurements after randomization of all other slices and all temporal links. No full integration step-size study or equilibration claim. The finite time period equals spatial period; this is a periodic Gibbs trace, NOT the stationary vacuum.

## 2. Exact finite-period Gaussian clover comparator

In the noncompact tangent Maxwell measure with three independent color copies, normalized by sqrt(beta), the linearized spatial flow multiplies transverse spatial curvature by exp(-s lambda_sp). For lattice momenta q, hat q_i=2 sin(q_i/2), lambda=sum_mu hat q_mu^2 and lambda_sp=sum_spatial hat q_i^2, the diagonal field-strength covariance multiplier for plane ij is (hat q_i^2+hat q_j^2)/lambda by exact-form projection as in #1600. In midpoint Fourier coordinates the clover average multiplies the linearized plaquette by cos(q_i/2)cos(q_j/2): the four plaquettes are centered at the four offsets (+/-i +/-j)/2 from the site. Squaring gives the diagonal multiplier below. Off-diagonal plane covariances at identical spatial point, any temporal separation, vanish by spatial reflection parity (the clover is centered and transforms as an antisymmetric tensor). Thus the three magnetic vector processes there are independent in the Gaussian law, with component covariance

$$
c_{\ell,s}(n)=\ell^{-4}\sum_{q\ne0}
\frac{(\hat q_1^2+\hat q_2^2)\cos^2(q_1/2)\cos^2(q_2/2)}
{\lambda}\,e^{-2s\lambda_{\rm sp}}\cos(nq_0).
$$

The exact free periodic references are E S=3c(0), E Z=0 and

$$
C_{ZZ}=\tfrac{80}{3}c(n)^4,\qquad C_{SS}=2c(n)^2,\qquad C_{ZS}=0.
$$

For Z, the three pair terms have equal covariance 80c^4 by #1613 and zero mutual covariance since one independent centered traceless tensor remains unpaired. The 1/9 square of the averaging factor gives 80/3. For S, nine independent scalar squares each contribute 2c^2, divided by nine. Cross covariance vanishes by traceless tensor centering. These statements include finite periodic time images and exact lattice dispersion, not an infinite-volume continuum approximation. In particular the amplitude-independent Gaussian identity is

$$
C_{ZZ}=\tfrac{20}{3}C_{SS}^2 .
$$

It remains valid if the underlying Gaussian curvature amplitude is rescaled consistently in both operators. Failure of this relation is a diagnostic of deviation from this free surrogate, not a gap criterion.

## 3. Scalar-mixing subtraction at separated time

In the stationary physical transfer chart, for centered sources Z,S let G(t) be their two-by-two Gram matrix with entries <f_i,exp(-t H_a) f_j>. At lattice times this is exact. For S nonzero, G_SS>0 by injectivity. The Schur complement is

$$
D(t)=G_{ZZ}(t)-\frac{G_{ZS}(t)^2}{G_{SS}(t)}
=\min_{b\in\mathbb R}\langle Z-bS,e^{-tH_a}(Z-bS)\rangle .
$$

This is invariant under Z->Z+cS, and scales by d^2 under Z->dZ+cS (nonzero d); rescaling S by a nonzero constant changes nothing. The positive-time ratio D(t2)/D(t1), if D(t1)>0, is therefore insensitive to these time-independent operator mixing and normalization changes. It also avoids requiring a finite bare equal-time variance. At fixed finite lattice for the spatially flowed clover pair source and magnitude, D(t)>0: the flow is a diffeomorphism, Haar stationary density is positive, transfer injective, and the unflowed Z,S are not affinely dependent. For the latter, use the following scaling argument: along any nonflat smooth small-angle link path, S has a positive quadratic leading term and Z is quartic or higher, forcing any affine relation to have zero slope and intercept; Z is nonzero on a commuting nonflat configuration with two nonzero clover planes at the site, since Z(p,q)=-(4/3)|p|^2|q|^2 for parallel colors. For instance vary the two commuting direction-1 links based at x+e_2 and x+e_3, keeping every other link identity; exactly one of the four oriented leaves in each of the 12 and 13 clovers at x uses its respective varied link, so both clover imaginary parts are nonzero and parallel up to sign. The 23 clover is zero. This proves finite-lattice strictness, not a uniform bound.

If a physical gap m>0 exists, G(t+Delta)<=exp(-m Delta)G(t) in quadratic form and hence D(t+Delta)<=exp(-m Delta)D(t), by evaluating at the minimizer at t. The converse for D alone is false: the minimizing b can depend on t and cancel shared low-energy weight. A fixed operator combination or full Gram estimate on the dense physical domain is needed. In a finite periodic Wilson trace, centered local two-point Gram is instead positive semidefinite at each separation by the transfer spectral expansion as a sum of nonnegative coefficients times squared matrix elements; at nonzero temperature there are also diagonal fluctuations and periodic images. Do not apply the stationary monotone semigroup gap inequality to these pilot values. Negative empirical diagonal/Schur values signal sampling/centering limitations, not negative physical spectral weight.


## 4. Measured correlations and interpretation

Pooled moment estimates use all 72 records per box: compute means of the source and all lag products, then subtract products of pooled means. Chain-local estimates center separately. No independent-configuration or independent-site error bars are justified. The chain ranges and leave-one-chain-out summaries are descriptive stability tests only. At zero lag the correlation coefficients between Z and S are .524795 and .529341, with all six individual chains positive (range .4711 to .6381). The exact Gaussian comparator has zero cross covariance. In particular the algebraic orientation subtraction is not orthogonal to ordinary magnetic magnitude in these measured interacting samples. This may include nonlinear physics, cutoff effects and composite mixing; it is not yet a continuum interaction discriminator.

At matching nominal physical time T=2 in original lattice units (lag 2 and 3 respectively):

| Quantity | Original | Finer |
|---|---:|---:|
| Mean magnetic magnitude | .04450403453 | .01166801898 |
| C_ZZ(0) | 4.482781393e-6 | 5.603627172e-8 |
| C_SS(0) | .0007054095806 | .00005166902159 |
| C_ZZ(T)/C_ZZ(0) | .006014603472 | .002559144863 |
| C_SS(T)/C_SS(0) | .01865269291 | .0123966482 |
| D(T)/D(0) | .004356688897 | .0003923170721 |
| Gaussian C_ZZ(T)/C_ZZ(0) | .0002179273274 | .0001306763271 |
| Gaussian C_SS(T)/C_SS(0) | .01476236185 | .01143137468 |

The equal-time Z variance ratios to the exact free reference are 156.946 and 572.457, but the magnetic variance ratios are already 10.777 and 13.484. Relative to the amplitude-independent Gaussian identity, the equal-time Z variances are 1.35131 and 3.14847 times (20/3) C_SS(0)^2. Thus interpreting the full ratios as a non-Abelian orientation enhancement would conflate magnitude with orientation. The ordinary classical a^-16 two-point scaling gives Z covariance at the matched time 2.6962e-8 and 9.4194e-8; these do not provide a stable normalization estimate. The two renormalized trajectories have not been matched independently and the statistical uncertainty of the difference is unresolved.

Using equal-time regression Z-b S, the estimated b are .04183528 and .01743230. The normalized fixed-combination residual at matched time is .00481461 and .000567259; individual chain ranges include negative values in both boxes. The more mixing-invariant D ratio is .00435669 and .000392317; individual chains at matched time give .0133079, .00559039, -.00525981 and -.00133026, .0047752, .00106265, respectively. Leave-one-chain-out finer D ratios at lag 3 are .00420119, -.000592238, -.0000943553. Negative estimates are retained and not clipped. Exact finite-period correlation Gram matrices are PSD, but the pooled empirical ones fail PSD at lag 4 in both volumes. This decisively prevents interpreting the long-lag noise floor as a positive residual, a fitted mass or an exponential spectral threshold.

The proposed source therefore has an actual exploratory separated-time measurement, but not an established continuum orientation correlation. Next bounded objective: reduce variance of the mixing-subtracted separated-time correlation before increasing cutoff resolution. Use the local-in-time Wilson action and condition on boundary slices to sample independent temporal interiors. Spatial flow remains inside one slice so it is eligible for this multilevel estimator. For disjoint interiors, the conditional expectation of the cross product of insertions is the product of their conditional means; with periodic time, condition on BOTH separating boundary slices. This is the exact basis for multilevel variance reduction (not implemented in this pilot). Must verify conditional sampling, control slow sectors and measure cost versus signal-to-noise on a frozen protocol. Longer periods, multiple independently matched cutoffs and actual source-normalization control remain necessary. Do not fit a mass to the present data or claim no orientation channel exists. Full mass gap and phase correspondence remain open.

## 5. Evidence and reproducibility

Predecessor sampler SHA256 bf838cb85d32b94ff3f8ce307e4ddcce3f571ae7e3d1c8a343336d80935f368a; source correlation.cpp SHA256 8b97080ae17a891c0839ab1373e222c996f1432996272bf7ff5a473601985b08; frozen protocol SHA256 05813a1e5e16c1c8ad9b0af9cdde7eda3f984e809c32498e18122a49d907f7d4. Coarse chain capture 3794aa354d0d47dcb60b2b59a8b90b88; finer 445a10c56ab4410dad60e50e67fd9193. Analysis e6bba5a4d3c24450bb55d88c1393c5a1, output SHA256 65ae561b43276d0d8b4eedd8adae6d356965f6c56c1ffb0e20717515404df94a; additional mixing analysis f517d869b5db4534a9ff5d57d7f44ea1, output SHA256 b53a2b956119ea5192b916fed4faa22d35aa1c10af229abcdcd501ddd1d554f5. All OS-account captures, not independently attested. All 144 raw records included below, with per-chain digests. Compile g++ -O3 -std=c++17 -o correlation correlation.cpp. Arguments in protocol.txt. CSV columns ell,beta,seed,record,s,unflowed mean plaquette deficit,unflowed clover charge diagnostic,mean Z,mean S, then for each lag 0 through ell/2 raw spatial-spacetime average ZZ,SS, symmetrized ZS. Raw clover charge is not a topology tunneling certificate. Both equal-time and separated-time estimates are connected by pooled centering. No burn or sample count changes after seeing output. Analysis source below includes both Gaussian reference and mixing diagnostics. No independent verification or protected mathematical claim promotion.

### correlation.cpp

SHA256: 8b97080ae17a891c0839ab1373e222c996f1432996272bf7ff5a473601985b08

~~~cpp
#include <array>
#include <vector>
#include <random>
#include <cmath>
#include <iostream>
#include <iomanip>
#include <algorithm>
#include <cstdlib>
#include <stdexcept>
using namespace std;
struct Q { double a,b,c,d; };
Q operator+(Q x,Q y){return {x.a+y.a,x.b+y.b,x.c+y.c,x.d+y.d};}
Q operator-(Q x,Q y){return {x.a-y.a,x.b-y.b,x.c-y.c,x.d-y.d};}
Q operator*(double t,Q x){return {t*x.a,t*x.b,t*x.c,t*x.d};}
Q operator*(Q x,Q y){return {x.a*y.a-x.b*y.b-x.c*y.c-x.d*y.d,x.a*y.b+x.b*y.a+x.c*y.d-x.d*y.c,x.a*y.c-x.b*y.d+x.c*y.a+x.d*y.b,x.a*y.d+x.b*y.c-x.c*y.b+x.d*y.a};}
Q cj(Q x){return {x.a,-x.b,-x.c,-x.d};}
double dot(Q x,Q y){return x.a*y.a+x.b*y.b+x.c*y.c+x.d*y.d;}
Q unit(Q x){return (1/sqrt(dot(x,x)))*x;}
struct Lattice {
 int l,V; vector<array<int,4>> p,m; vector<int> parity;
 mt19937_64 rng; normal_distribution<double> normal{0,1}; uniform_real_distribution<double> uniform{0,1};
 using Field=vector<Q>;
 Lattice(int n,int seed):l(n),V(n*n*n*n),p(V),m(V),parity(V),rng(seed){
  for(int x=0;x<V;x++){int k=1;for(int j=0;j<4;j++){int z=(x/k)%l;parity[x]^=z%2;p[x][j]=x+(z==l-1?1-l:1)*k;m[x][j]=x+(z==0?l-1:-1)*k;k*=l;}}
 }
 Q haar(){return unit({normal(rng),normal(rng),normal(rng),normal(rng)});}
 Q staple(const Field &u,int x,int i){
  Q s{0,0,0,0};
  for(int j=0;j<4;j++)if(i!=j){
   int y=m[x][j];
   s=s+u[4*x+j]*u[4*p[x][j]+i]*cj(u[4*p[x][i]+j]);
   s=s+cj(u[4*y+j])*u[4*y+i]*u[4*p[y][i]+j];
  }return s;
 }
 double action(const Field &u){
  double h=0;for(int x=0;x<V;x++)for(int i=0;i<4;i++)for(int j=i+1;j<4;j++)
    h+=1-(u[4*x+i]*u[4*p[x][i]+j]*cj(u[4*p[x][j]+i])*cj(u[4*x+j])).a;
  return h;
 }
 void heatbath(Field &u,double beta){
  // sequential exact single-link heatbath; exponential marginal proposal on [-1,1]
  for(int i=0;i<4;i++)for(int c=0;c<2;c++)for(int x=0;x<V;x++)if(parity[x]==c){
   Q s=staple(u,x,i);double ns=sqrt(dot(s,s)),t=beta*ns;
   if(t==0){u[4*x+i]=haar();continue;}
   double a,r;do{a=1+log1p(-(-expm1(-2*t))*uniform(rng))/t;r=sqrt(max(0.,1-a*a));}while(uniform(rng)>r);
   Q v=haar();double n=sqrt(v.b*v.b+v.c*v.c+v.d*v.d); Q z{a,r*v.b/n,r*v.c/n,r*v.d/n};
   u[4*x+i]=(1/ns)*s*z;
  }
 }

 void overrelax(Field &u){
  for(int i=0;i<4;i++)for(int c=0;c<2;c++)for(int x=0;x<V;x++)if(parity[x]==c){
   Q s=staple(u,x,i);double z=dot(s,s);
   if(z>0)u[4*x+i]=(2*dot(u[4*x+i],s)/z)*s-u[4*x+i];
  }
 }
 void sweep(Field &u,double beta){heatbath(u,beta);overrelax(u);overrelax(u);}
 Q segment(const Field& u,int &x,int d){
  int j=abs(d)-1;if(d>0){Q q=u[4*x+j];x=p[x][j];return q;}
  x=m[x][j];return cj(u[4*x+j]);
 }
 Q leaf(const Field &u,int x,int i,int j){
  Q q{1,0,0,0};for(int d:{i,j,-i,-j})q=q*segment(u,x,d);return q;
 }
 Q clover(const Field &u,int x,int i,int j){
  Q a=.25*(leaf(u,x,i,j)+leaf(u,x,j,-i)+leaf(u,x,-i,-j)+leaf(u,x,-j,i));
  a.a=0;return a;
 }
 double charge(const Field &u){
  double q=0;for(int x=0;x<V;x++)q+=dot(clover(u,x,1,2),clover(u,x,3,4))-dot(clover(u,x,1,3),clover(u,x,2,4))+dot(clover(u,x,1,4),clover(u,x,2,3));
  return q/(2*acos(-1.)*acos(-1.));
 }
 double polyakov2(const Field &u){
  double z=0;for(int i=0;i<4;i++){double mloop=0;for(int x=0;x<V;x++){int stride=1;for(int j=0;j<i;j++)stride*=l;if((x/stride)%l!=0)continue;int y=x;Q p0{1,0,0,0};for(int j=0;j<l;j++)p0=p0*segment(u,y,i+1);mloop+=p0.a;}z+=pow(mloop*l/V,2);}
  return z/4;
 }
 Field force(const Field &u){Field f(4*V);for(int x=0;x<V;x++)for(int i=0;i<4;i++){int e=4*x+i;Q s=staple(u,x,i);f[e]=s-dot(s,u[e])*u[e];}return f;}
 double norm2(const Field &f){double z=0;for(auto x:f)z+=dot(x,x);return z;}
 void flow(Field &u,double duration,double maxdt){
  int steps=max(1,int(ceil(duration/maxdt)));double dt=duration/steps;
  for(int k=0;k<steps;k++){
   auto f=force(u);Field v(u.size());
   for(size_t e=0;e<u.size();e++)v[e]=unit(u[e]+(dt/2)*f[e]);
   auto g=force(v);
   for(size_t e=0;e<u.size();e++)u[e]=unit(u[e]+dt*g[e]);
  }
 }
 pair<double,double> ref(double t){double D=0,R=0;const double pi=acos(-1.);
  for(int x=1;x<V;x++){int y=x;double lam=0;for(int j=0;j<4;j++){double z=sin(pi*(y%l)/l);lam+=4*z*z;y/=l;}double w=exp(-2*t*lam);D+=4.5*w;R+=9*lam*w;}return {D,R};
 }
 void test(){
  Field u(4*V);for(auto &q:u)q=haar();auto f=force(u);double h=action(u),fn=norm2(f);Field v=u;double dt=1e-6;
  for(size_t e=0;e<u.size();e++)v[e]=unit(u[e]+dt*f[e]);
  if(abs((action(v)-h)/dt+fn)>1e-4*fn)throw runtime_error("force");
  vector<Q> g(V);for(auto &q:g)q=haar();v=u;
  for(int x=0;x<V;x++)for(int i=0;i<4;i++)v[4*x+i]=g[x]*u[4*x+i]*cj(g[p[x][i]]);
  if(abs(action(v)-h)>1e-9*V)throw runtime_error("gauge");
  auto fv=force(v);double err=0;for(int x=0;x<V;x++)for(int i=0;i<4;i++){int e=4*x+i;Q z=fv[e]-g[x]*f[e]*cj(g[p[x][i]]);err+=dot(z,z);}
  if(err>1e-20*V)throw runtime_error("force equivariance");
  double q0=charge(u);if(abs(charge(v)-q0)>1e-9*V)throw runtime_error("charge gauge"); v=u;overrelax(v);if(abs(action(v)-h)>1e-9*V)throw runtime_error("overrelax action");overrelax(v);if(abs(action(v)-h)>1e-9*V)throw runtime_error("overrelax action 2"); auto ref0=ref(0);if(abs(ref0.first-4.5*(V-1))>1e-10*4.5*(V-1)||abs(ref0.second-72.*V)>1e-10*72.*V)throw runtime_error("free normalization");
 }

 Field spatial_force(const Field &u){
  Field f(4*V,Q{0,0,0,0});
  for(int x=0;x<V;x++)for(int i=0;i<3;i++){
   Q s{0,0,0,0};
   for(int j=0;j<3;j++)if(i!=j){
    int y=m[x][j];
    s=s+u[4*x+j]*u[4*p[x][j]+i]*cj(u[4*p[x][i]+j]);
    s=s+cj(u[4*y+j])*u[4*y+i]*u[4*p[y][i]+j];
   }
   f[4*x+i]=s-dot(s,u[4*x+i])*u[4*x+i];
  }return f;
 }
 void spatial_flow(Field &u,double duration,double maxdt){
  int steps=max(1,int(ceil(duration/maxdt)));double dt=duration/steps;
  for(int k=0;k<steps;k++){
   auto f=spatial_force(u);Field v=u;
   for(int x=0;x<V;x++)for(int i=0;i<3;i++){int e=4*x+i;v[e]=unit(u[e]+(dt/2)*f[e]);}
   auto g=spatial_force(v);
   for(int x=0;x<V;x++)for(int i=0;i<3;i++){int e=4*x+i;u[e]=unit(u[e]+dt*g[e]);}
  }
 }
 double spatial_action(const Field &u){
  double h=0;for(int x=0;x<V;x++)for(int i=0;i<3;i++)for(int j=i+1;j<3;j++)
   h+=1-(u[4*x+i]*u[4*p[x][i]+j]*cj(u[4*p[x][j]+i])*cj(u[4*x+j])).a;
  return h;
 }
 vector<array<double,2>> measure(const Field &u,double beta){
  vector<array<double,2>> o(V);
  for(int x=0;x<V;x++){
   Q p0=clover(u,x,1,2),q0=clover(u,x,1,3),r0=clover(u,x,2,3);
   Q b[3]={p0,q0,r0};double z=0;
   for(int i=0;i<3;i++)for(int j=i+1;j<3;j++)
    z+=2*dot(b[i],b[i])*dot(b[j],b[j])/3-2*dot(b[i],b[j])*dot(b[i],b[j]);
   o[x]={beta*beta*z/3,beta*(dot(p0,p0)+dot(q0,q0)+dot(r0,r0))/3};
  }return o;
 }
 void spatial_test(){
  Field u(4*V);for(auto &q:u)q=haar();auto v=u;auto f=spatial_force(u);
  double h=spatial_action(u),fn=norm2(f),dt=1e-6;
  for(int x=0;x<V;x++)for(int i=0;i<3;i++){int e=4*x+i;v[e]=unit(u[e]+dt*f[e]);}
  if(abs((spatial_action(v)-h)/dt+fn)>1e-4*fn)throw runtime_error("spatial force");
  v=u;spatial_flow(v,.25,.035);
  if(spatial_action(v)>h)throw runtime_error("spatial action");
  vector<Q> g(V);for(auto &q:g)q=haar();
  auto w=u;for(int x=0;x<V;x++)for(int i=0;i<4;i++)w[4*x+i]=g[x]*u[4*x+i]*cj(g[p[x][i]]);
  spatial_flow(w,.25,.035);
  auto a=measure(v,1),b=measure(w,1);
  for(int x=0;x<V;x++)for(int j=0;j<2;j++)if(abs(a[x][j]-b[x][j])>1e-10)throw runtime_error("spatial covariance");
  // locality in time: randomize all links except spatial links on slice 0
  w=u;for(int x=0;x<V;x++)for(int i=0;i<4;i++)if(x>=V/l||i==3)w[4*x+i]=haar();
  spatial_flow(w,.25,.035);b=measure(w,1);
  for(int x=0;x<V/l;x++)for(int j=0;j<2;j++)if(a[x][j]!=b[x][j])throw runtime_error("time locality");
 }
};

int main(int argc,char** argv){
 if(argc!=10)return 2;
 int l=atoi(argv[1]),seed=atoi(argv[3]),burn=atoi(argv[4]),ns=atoi(argv[5]),thin=atoi(argv[6]),cold=atoi(argv[8]);
 double beta=atof(argv[2]),dt=atof(argv[7]),s=atof(argv[9]);
 Lattice g(l,seed);g.test();g.spatial_test();
 Lattice::Field u(4*g.V);for(auto &q:u)q=cold?Q{1,0,0,0}:g.haar();
 for(int n=0;n<burn;n++)g.sweep(u,beta);
 cout<<setprecision(16);
 for(int n=0;n<ns;n++){
  for(int i=0;i<thin;i++)g.sweep(u,beta);
  auto v=u;g.spatial_flow(v,s,dt);auto o=g.measure(v,beta);
  double z=0,h=0;for(auto x:o){z+=x[0];h+=x[1];}
  cout<<l<<","<<beta<<","<<seed<<","<<n<<","<<s<<","<<g.action(u)/(6*g.V)<<","<<g.charge(u)<<","<<z/g.V<<","<<h/g.V;
  for(int t=0;t<=l/2;t++){
   double zz=0,hh=0,zh=0;
   for(int x=0;x<g.V;x++){
    auto y=(x+t*(g.V/l))%g.V;
    zz+=o[x][0]*o[y][0];hh+=o[x][1]*o[y][1];
    zh+=(o[x][0]*o[y][1]+o[x][1]*o[y][0])/2;
   }
   cout<<","<<zz/g.V<<","<<hh/g.V<<","<<zh/g.V;
  }cout<<endl;
 }
}
~~~

### protocol.txt

SHA256: 05813a1e5e16c1c8ad9b0af9cdde7eda3f984e809c32498e18122a49d907f7d4

~~~text
8 2.7 12411 120 24 5 .035 1 .5
8 2.7 12412 120 24 5 .035 0 .5
8 2.7 12413 120 24 5 .035 1 .5
12 2.85 12421 120 24 5 .035 1 1.125
12 2.85 12422 120 24 5 .035 0 1.125
12 2.85 12423 120 24 5 .035 1 1.125
~~~

### analyze.py

SHA256: 4cf47564261335aeedc888d2a561999a26d54428efcb5bc0c78141d98aed5edd

~~~python
from pathlib import Path
import numpy as np
import sys
d=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).parent
def gaussian(l,s):
 q=2*np.pi*np.fft.fftfreq(l)
 Q=np.meshgrid(q,q,q,q,indexing='ij')
 p=[4*np.sin(x/2)**2 for x in Q]
 spat=sum(p[:3]);total=spat+p[3]
 num=(p[0]+p[1])*np.cos(Q[0]/2)**2*np.cos(Q[1]/2)**2
 weight=np.divide(num,total,out=np.zeros_like(total),where=total>0)*np.exp(-2*s*spat)
 c=np.array([(weight*np.cos(Q[3]*t)).mean() for t in range(l//2+1)])
 return c,80/3*c**4,2*c**2
def summary(a):
 z,h=a[:,7:9].mean(0)
 v=a[:,9:].mean(0).reshape(-1,3)-np.array([z*z,h*h,z*h])
 return z,h,v
def analyze(l,s,seeds):
 chains=[np.loadtxt(d/f'chain-{i}.csv',delimiter=',',ndmin=2) for i in seeds]
 assert all(a.shape==(24,9+3*(l//2+1)) and np.isfinite(a).all() for a in chains)
 a=np.concatenate(chains)
 z,h,v=summary(a)
 c,gz,gh=gaussian(l,s)
 print('LATTICE',l,'beta',a[0,1],'s',s,'N',len(a))
 print('mean Z,H',z,h,'Gaussian H',3*c[0])
 print('plaquette deficit mean',a[:,5].mean(),'unflowed clover charge ranges',[(x[:,6].min(),x[:,6].max()) for x in chains])
 print('t,CZ,CH,CZH,rZ,rH,freeZ,freeH,free_rZ,free_rH,chain_rZ_min,chain_rZ_max,chain_rH_min,chain_rH_max')
 chain_v=np.array([summary(x)[2] for x in chains])
 # descriptive between-chain range; independently centered within chain
 for t in range(len(c)):
  rz=chain_v[:,t,0]/chain_v[:,0,0];rh=chain_v[:,t,1]/chain_v[:,0,1]
  print(','.join(f'{x:.10g}' for x in [t,*v[t],v[t,0]/v[0,0],v[t,1]/v[0,1],gz[t],gh[t],gz[t]/gz[0],gh[t]/gh[0],rz.min(),rz.max(),rh.min(),rh.max()]))
 print('equal-time corr Z,H',v[0,2]/np.sqrt(v[0,0]*v[0,1]))
 print('Z variance relative free',v[0,0]/gz[0],'H variance relative free',v[0,1]/gh[0])
 # chain-level point estimates, no claim of independent configurations
 for i,x in zip(seeds,chains):
  a0,b0,v0=summary(x)
  print('chain',i,'Z mean',a0,'H mean',b0,'rZ',v0[:,0]/v0[0,0])
 return v,gz,gh
v8,z8,h8=analyze(8,.5,[12411,12412,12413])
v12,z12,h12=analyze(12,1.125,[12421,12422,12423])
print('MATCH T=2 coarse,3 fine')
print('Z C physical-normalized coarse',v8[2,0],'fine',v12[3,0]*(1.5**16))
print('Z ratio to free coarse/fine',v8[2,0]/z8[2],v12[3,0]/z12[3])
print('H ratio to free coarse/fine',v8[2,1]/h8[2],v12[3,1]/h12[3])
for l,seeds in [(8,[12411,12412,12413]),(12,[12421,12422,12423])]:
 def mix(a):
  _,_,v=summary(a);b=v[0,2]/v[0,1]
  fixed=v[:,0]-2*b*v[:,2]+b*b*v[:,1]
  schur=v[:,0]-np.divide(v[:,2]**2,v[:,1],out=np.full(len(v),np.nan),where=v[:,1]>0)
  return b, fixed/fixed[0],schur/schur[0],v[:,0]*v[:,1]-v[:,2]**2
 ch=[np.loadtxt(d/f'chain-{seed}.csv',delimiter=',') for seed in seeds]
 print('mix pooled',l,mix(np.concatenate(ch)))
 for i,seed in enumerate(seeds):
  print('mix chain',seed,mix(ch[i]))
  print('mix omit',seed,mix(np.concatenate([x for j,x in enumerate(ch) if i!=j])))
~~~

### chain-12411.csv

SHA256: 2e18177224b43875b764af0889df10948eeff7864c05c2129e284b0090930950

~~~csv
8,2.7,12411,0,0.5,0.3102981938607173,-0.3321270435261566,0.0003962395846848424,0.04562756764946478,4.857128928093192e-06,0.002771343637894161,4.965431803087972e-05,3.162386049542962e-07,0.002202296560009527,2.278753808459257e-05,1.311637011669906e-07,0.00207911118434548,1.878725763091266e-05,8.386954822310429e-08,0.002043936748220029,1.585209859799881e-05,7.415158726201271e-08,0.002072089945871315,1.604870576346534e-05
8,2.7,12411,1,0.5,0.3132204975044938,-0.09179586319914289,0.0003019850964076644,0.04287561344415557,3.414416603263578e-06,0.002460304904552229,3.645916777510188e-05,2.472202138230868e-07,0.001909527054112976,1.585578335464444e-05,7.840410787589571e-08,0.001851155649905036,1.253598983550033e-05,5.416089379706567e-08,0.001830101900377044,1.290686538671928e-05,9.8074269750733e-08,0.001826507723051055,1.311416692653402e-05
8,2.7,12411,2,0.5,0.3078859667108346,-0.110040523074231,0.0003153888651904722,0.04038350540788323,2.090967491384224e-06,0.002185584495370817,3.094602481757286e-05,2.041656227458165e-07,0.001690209005721864,1.516244793657153e-05,8.260434975993768e-08,0.001634440201669322,1.262664949426443e-05,1.088532112147233e-07,0.00162393143822388,1.255016531232928e-05,9.086041999134916e-08,0.001644636358922469,1.313474048461086e-05
8,2.7,12411,3,0.5,0.3135367806092043,-0.3971512426460557,0.0004409078100173478,0.04534726779410467,4.728534145307529e-06,0.002808269815930283,5.116008342275584e-05,4.664184552299874e-07,0.002188488972524216,2.430293221580781e-05,4.226598184261876e-07,0.002104654535034856,2.342765938973665e-05,1.902373840677545e-07,0.002068862039536335,1.974203667411308e-05,2.710151967635104e-07,0.002077229893617308,2.082737567358281e-05
8,2.7,12411,4,0.5,0.3137263893832996,-0.2851727569018796,0.0004004039614307436,0.0458720655515941,4.005751040385459e-06,0.002791245025628272,4.826861677284546e-05,3.434189420094687e-07,0.002189077946825992,2.200097155606671e-05,1.570365377585455e-07,0.002144430878002978,1.900281220217147e-05,1.734346494618607e-07,0.002124697815230908,1.960384361860823e-05,1.697208905340718e-07,0.002137096083039599,1.887897978100078e-05
8,2.7,12411,5,0.5,0.3145523832169305,-0.01504887487760933,0.0004070384600027998,0.04531852086986991,3.565563637606393e-06,0.002727966014013134,4.467250240537063e-05,3.25214991519552e-07,0.002148808612469879,2.185844484535356e-05,2.274315370195889e-07,0.002107264367131404,1.963393981652074e-05,2.440642371710954e-07,0.002053386934452481,1.866021433680239e-05,1.591263701351367e-07,0.002043453768267306,1.723896039303679e-05
8,2.7,12411,6,0.5,0.3128606301395701,-0.1090554836839679,0.0003087514936846797,0.04188048693691065,2.724509146485721e-06,0.002310832780082348,3.274594671728405e-05,9.329845730645277e-08,0.001814441851960808,1.410523994874703e-05,5.736383985796209e-08,0.001760907673996589,1.244631409667563e-05,1.161691006188728e-07,0.001776698331869946,1.385402537652876e-05,3.072801975092449e-09,0.001774935632270516,1.28779539122608e-05
8,2.7,12411,7,0.5,0.3159486809017688,0.3071375045213621,0.0002981422611526204,0.04415092187780287,2.935514345275896e-06,0.002603929646697747,3.294213268103392e-05,2.097234359400853e-07,0.002028107592635564,1.52692207206442e-05,4.234951499145431e-08,0.001966746612553553,1.21908609457216e-05,1.184093224182976e-07,0.001976993661347337,1.43078917526484e-05,5.03802291438592e-08,0.001926977614275602,1.275677361351547e-05
8,2.7,12411,8,0.5,0.3168483051032103,-0.0347354723979738,0.0005430687225021048,0.04861251808915396,7.416772644987702e-06,0.003266609310637842,7.318868889426255e-05,3.337153634980017e-07,0.002465735688135394,2.954765245828086e-05,3.380902395891063e-07,0.002372836350770059,2.581502318912185e-05,3.71066062337346e-07,0.002356452696369558,2.672398714499497e-05,2.486227074153835e-07,0.002306726987411997,2.625099276346302e-05
8,2.7,12411,9,0.5,0.3151762423189016,0.1105679892673636,0.0004859768203017698,0.04744231268394015,9.59289355268553e-06,0.003146991406122275,7.470430737053966e-05,2.688018665158467e-07,0.002329550848706034,2.649072744837705e-05,9.638871034463486e-07,0.002256105582999619,2.704839315537767e-05,9.778986169381938e-08,0.002223412608423017,1.988599243766489e-05,1.562088685084241e-07,0.002215563564061033,2.130155749353003e-05
8,2.7,12411,10,0.5,0.3184728023913247,0.1118577699287277,0.0005114168333177966,0.04696265041340575,5.90331707277693e-06,0.003058582137707332,6.56526959016198e-05,3.901443598647933e-07,0.002311258815073342,2.697894357681737e-05,4.159912208938234e-07,0.002262994609804697,2.743303771339268e-05,1.134541290259059e-07,0.002189494910629476,2.20043207286513e-05,9.903748330096481e-07,0.002263141482877212,3.068784197574656e-05
8,2.7,12411,11,0.5,0.3147173883700566,-0.1769738069336818,0.0003065242668424475,0.04083759490263267,2.376552210235133e-06,0.002209974011932557,3.235427694600178e-05,7.284533077561249e-08,0.001694132830240259,1.305951149444011e-05,1.277293779666272e-07,0.001658709581298598,1.242654992711268e-05,1.062455267432935e-07,0.001677518129421914,1.324865531293566e-05,2.651231475941987e-08,0.001673058965867043,1.270186912362624e-05
8,2.7,12411,12,0.5,0.3112047188707525,0.2186803394568648,0.0003952268647267747,0.04503894004316623,5.283765916005413e-06,0.002828877242124727,5.331359032305859e-05,3.141279304552115e-07,0.002107099736124846,2.042965742173333e-05,1.523643799142936e-07,0.001965824634224031,1.624002128201493e-05,4.487155304748924e-07,0.002026695263488265,1.977490062092187e-05,2.115472300623519e-07,0.00203012718095944,1.953676253241831e-05
8,2.7,12411,13,0.5,0.3117771815220872,-0.08435980991738133,0.0002399899368894032,0.03995556814484247,1.851415951150735e-06,0.002096954967910946,2.366468040759873e-05,1.672855437994697e-07,0.001676942357359233,1.139931277369064e-05,1.766692651127839e-07,0.001627781051834065,1.167501753358734e-05,6.858178517504255e-08,0.001579541487545708,9.399565117610125e-06,1.032446770866246e-07,0.001588195428549844,9.044603528508353e-06
8,2.7,12411,14,0.5,0.3152249688246432,0.09947338525267178,0.0003573715633501691,0.04368910106604672,2.83903664544053e-06,0.002522094728195849,3.612500607608953e-05,1.97309571552632e-07,0.001940187501575008,1.740498936241785e-05,1.760484358536933e-07,0.001915122379771203,1.638446655429914e-05,1.167511026056272e-07,0.00191084649855606,1.618495894206981e-05,1.827213296717028e-07,0.001945867046882383,1.70326618432062e-05
8,2.7,12411,15,0.5,0.3211055990570925,0.05105445683286732,0.0004665541270762559,0.04672539374454891,5.605418463570407e-06,0.002968444716834687,5.97022045017774e-05,6.403610221383075e-07,0.002319501231495028,2.84606073527254e-05,2.758763233468529e-07,0.002203862681767461,2.245227265230957e-05,1.507881092927269e-07,0.002193098743854199,2.144534373400548e-05,1.603181829343086e-07,0.002173690012838061,2.140526326512054e-05
8,2.7,12411,16,0.5,0.3181104228034121,-0.1182002396368557,0.000468262639185845,0.04634790190351822,6.845518732181568e-06,0.002941326199929216,6.519455583047499e-05,9.991293680074032e-07,0.002272631676822735,3.081550918918154e-05,1.990124129368186e-07,0.002128559125747223,2.042241645716325e-05,1.335070035054126e-07,0.002158576889602948,2.080789027859926e-05,3.759188883485602e-07,0.002180300586942284,2.369974251517025e-05
8,2.7,12411,17,0.5,0.3119337342645843,-0.2205280135849851,0.0004278725905750811,0.04376302739604775,3.561538293680099e-06,0.002547487370658854,4.683076288379338e-05,2.204091447770538e-07,0.00194574662872451,1.979602093963702e-05,1.019771018899886e-07,0.001897647369089096,1.774025284405901e-05,1.512257672050447e-07,0.00191956956425939,1.873506896128899e-05,2.194128125186017e-07,0.001901250708765535,1.848422423836707e-05
8,2.7,12411,18,0.5,0.3178544315910846,-0.1664998682173466,0.0005192234798727011,0.04767969446986221,9.91688779291116e-06,0.00318614942607945,8.200430202298324e-05,4.64041049898915e-07,0.00236776951283147,2.803873201115031e-05,2.748538816887872e-07,0.002259070252534841,2.381299363699774e-05,3.002156799852555e-07,0.002261284560279863,2.464425902988943e-05,2.863087515959435e-07,0.002258188240804066,2.566966701789082e-05
8,2.7,12411,19,0.5,0.3120143439658699,-0.3212926999467791,0.0002937512327508268,0.04313351820607185,2.608307756423355e-06,0.002425092603032714,3.085372991936589e-05,9.970625901865532e-08,0.001907807761028837,1.347968451262518e-05,1.768863127109134e-07,0.001904189241148045,1.451596507812785e-05,1.033103164177663e-07,0.001901406318116387,1.342738212069268e-05,4.86368358508997e-08,0.0018585622271002,1.185480969503179e-05
8,2.7,12411,20,0.5,0.3104880474273857,-0.2080575010013515,0.0003359482670270917,0.04361662881879371,3.33802264191655e-06,0.00254811534665719,3.813635123331045e-05,1.205665693161519e-07,0.001942189001797608,1.591891147701491e-05,1.732676537989853e-07,0.00191809790693239,1.533224489605955e-05,9.152297240047514e-08,0.001902440543834866,1.446209433742148e-05,1.698211568402409e-07,0.001911360588495648,1.482209357435894e-05
8,2.7,12411,21,0.5,0.3137984716149028,-0.05200529006432356,0.0003398765546310847,0.04291779575276586,3.268738464576732e-06,0.002483317840424805,3.998163049624101e-05,1.632395068254535e-07,0.00187984964585599,1.601192324247165e-05,1.319507754000066e-07,0.001827568000153987,1.39972076049651e-05,9.196290343921074e-08,0.00185931927759261,1.465523076709711e-05,7.582490447255805e-08,0.001812125006021056,1.366232585490455e-05
8,2.7,12411,22,0.5,0.3106265840543638,0.04439422913241117,0.0004132462589752896,0.04275561360695627,3.338585616829473e-06,0.002473519170275067,4.188276018556622e-05,3.439330839367266e-07,0.001886168032507541,2.015657530212365e-05,1.768101678005184e-07,0.001843958413694557,1.772806830522787e-05,1.621675903340396e-07,0.001849276556606253,1.798214898569903e-05,1.205322238445213e-07,0.001833644776729053,1.727184343340452e-05
8,2.7,12411,23,0.5,0.3132195012491805,-0.1428644105276746,0.0001815955130826101,0.03876420991529551,1.5916665152262e-06,0.001964153271604175,1.713158678346382e-05,1.74183605737379e-08,0.001520555435854093,6.891647529589595e-06,5.736338887190107e-08,0.001506189970295635,7.316486460831587e-06,2.629674585581315e-08,0.001485722184028243,6.903924709413879e-06,7.172109909012873e-08,0.001495534253783012,7.481910500509915e-06
~~~

### chain-12412.csv

SHA256: cc2a4b20ecd8ee6afa524bdbbfd7ad3c1aa9a6636651a394bffd918f7d96f71e

~~~csv
8,2.7,12412,0,0.5,0.3114642485278282,0.01865105324112624,0.0003391648851646517,0.04039780296472063,2.522785225741992e-06,0.002215653430358867,3.385918541235419e-05,1.651323133584371e-07,0.001655533861400143,1.468727819577024e-05,1.89352116279988e-07,0.001645006371284646,1.474179966240174e-05,1.451364158130461e-07,0.001666931648577178,1.473150740300609e-05,1.212582212199407e-07,0.001638068868503766,1.403485231475104e-05
8,2.7,12412,1,0.5,0.3138896403744599,-0.4309892828473746,0.0002881691937340011,0.04297072829652906,2.009715238385321e-06,0.002374731982030906,2.731385106294757e-05,1.252361908845057e-07,0.001884924224514378,1.377973839589086e-05,1.254835019116048e-07,0.00184943534730833,1.323398192110209e-05,5.934354061246518e-08,0.001842510556291905,1.225190917276054e-05,1.567134059793987e-08,0.001847338274468786,1.241632670063064e-05
8,2.7,12412,2,0.5,0.3116806402067507,-0.1974816096140171,0.0002861363104977396,0.04098657433634319,2.18005253166517e-06,0.002287575726669913,2.944017214021113e-05,1.338092684071362e-07,0.001736386863303304,1.298234804449593e-05,1.295044050784825e-07,0.001685765458950554,1.131912068098288e-05,1.054545828372533e-07,0.001665385211029836,1.141432080392467e-05,6.610610367117836e-08,0.001664630749078402,1.133547528874429e-05
8,2.7,12412,3,0.5,0.3174703467274253,0.3885970011149502,0.0003616831138131228,0.04600536962466466,3.717826099318133e-06,0.00286000803122117,4.252219625574734e-05,3.088314700092784e-07,0.002204805385288436,2.053053749940419e-05,9.562376298537728e-08,0.002173225889298766,1.783602559406552e-05,7.611490588869886e-08,0.002101584207348471,1.62101903478592e-05,1.281667097535869e-07,0.002127393286024056,1.680651184457218e-05
8,2.7,12412,4,0.5,0.3164601447708478,-0.294554672137271,0.0005143109979222131,0.04738604975468143,6.665370846606932e-06,0.003044970290901442,6.648363566720992e-05,5.134457787232856e-07,0.002358203732978949,2.895535271367763e-05,1.715597269421194e-07,0.002257205113927293,2.310140242155302e-05,2.624909668858784e-07,0.002272198319152261,2.449974824134519e-05,5.202999123777739e-07,0.00225402423684647,2.542372230623493e-05
8,2.7,12412,5,0.5,0.3124313254644006,0.1300724485119852,0.0002966441637860265,0.04148392035597315,3.173254522957984e-06,0.002375767390429463,3.423535220961386e-05,8.598016153812823e-08,0.001760679937364011,1.33088116600102e-05,1.530633007970646e-07,0.001713038154981692,1.248755976817041e-05,1.178866522507827e-07,0.001770657534546385,1.383509485777171e-05,9.328509151268878e-08,0.001723988891751495,1.255183808703404e-05
8,2.7,12412,6,0.5,0.315600628961868,0.2735095776379373,0.0004127358573436026,0.04686072483301819,4.959240052657918e-06,0.003003962040983678,5.027637587957218e-05,2.257204995699031e-07,0.002218095752018011,2.061809061053463e-05,1.762192902268898e-07,0.002178485363774706,1.936755927862684e-05,1.228679684427232e-07,0.002153538037219734,1.896078180717178e-05,2.446037264772285e-08,0.002249591179019927,2.024879758517407e-05
8,2.7,12412,7,0.5,0.3193078554031467,-0.1652613818045017,0.000552364526229485,0.04850527655634781,1.278501668867954e-05,0.003476787867386078,9.196097964523948e-05,2.536688771540197e-06,0.002613063270916786,4.64728199821684e-05,2.960028051230971e-07,0.002327416480009892,2.590039010322342e-05,2.895777244356412e-07,0.002328832882183782,2.502920715543855e-05,8.452697771672738e-08,0.002364694479182044,2.587389590761231e-05
8,2.7,12412,8,0.5,0.3135502963616691,0.4420275880147568,0.0005005607376833979,0.04970238775727087,5.961451066422413e-06,0.003349694128019535,6.453451986167923e-05,3.712520440303378e-07,0.002613047896897047,3.033987804145388e-05,4.898393269786684e-07,0.002507037153200268,2.710153010356092e-05,1.991670083351995e-07,0.002452835885987919,2.35542939910004e-05,-9.336280692649268e-08,0.00246598671817461,2.42482533359737e-05
8,2.7,12412,9,0.5,0.3133897034730611,-0.2561435818519123,0.0002663052588684872,0.04173059421665986,2.646926873832952e-06,0.002311960032381656,2.952932110053659e-05,1.087478591588882e-07,0.001773412773217557,1.108720664677679e-05,3.563592570217383e-08,0.001728978603375537,1.076562892871313e-05,6.537550209750568e-08,0.001712577619928038,1.049783247025976e-05,-6.421335553702487e-09,0.001753079122806494,1.076263070503918e-05
8,2.7,12412,10,0.5,0.3127582375373548,-0.02173627624498445,0.0002833799720098526,0.04241124665930372,3.30542619070394e-06,0.002407016945258907,3.51692268437751e-05,2.150788525360033e-07,0.001856810338644238,1.504435970257509e-05,5.248628360065005e-08,0.001822374762083045,1.254835990550285e-05,1.549663365017071e-08,0.001817741617705799,1.319202214142102e-05,1.432891126426995e-07,0.001838073051875043,1.375592599310296e-05
8,2.7,12412,11,0.5,0.3109502350010508,0.1209796947113308,0.0003683661354044863,0.04388290548264179,1.080729581180257e-05,0.002720944337355941,2.81984706984693e-05,1.568960225904831e-07,0.001968814186761191,1.699277004781638e-05,2.142972576862145e-07,0.001966513398930081,1.719365103644444e-05,1.083344945043711e-07,0.001936967677047486,1.647516955580798e-05,7.274758585028391e-08,0.001938695286159317,1.781179369150465e-05
8,2.7,12412,12,0.5,0.3156489544827392,-0.03100674731160704,0.0003836291666476793,0.04398441579569152,3.56894874078438e-06,0.002598826407569421,4.010302519859348e-05,2.882738165799103e-07,0.001979367677180861,1.877968890701099e-05,1.529425038860114e-07,0.001909153320421664,1.706972824555514e-05,8.339730841380808e-08,0.001910498593880369,1.549781021669542e-05,8.990371448681156e-08,0.00194440408055825,1.737455533752636e-05
8,2.7,12412,13,0.5,0.3201672785919259,-0.1689586234226331,0.0004314188258504562,0.04545807961466368,6.436167804665211e-06,0.002921437549858269,5.945021301888502e-05,4.193281186505067e-07,0.002191413938264864,2.352123010270331e-05,2.492201717560384e-07,0.00210096888431902,2.065116125704921e-05,2.367805622935629e-07,0.002058698760888782,2.054541943000112e-05,9.500349865993516e-08,0.001999885672122582,1.673485314101362e-05
8,2.7,12412,14,0.5,0.313039495593975,-0.0479471009705266,0.0003513884578984971,0.04457347189460037,2.731065322165575e-06,0.002633921610197986,3.722906047327121e-05,1.250541578661828e-07,0.002040410729005971,1.596618376630565e-05,1.042138949881751e-07,0.002016224583098632,1.548257840357786e-05,1.239515304011497e-07,0.00200809407224046,1.646125054648206e-05,1.671645084330938e-07,0.002025987920759924,1.692794786708502e-05
8,2.7,12412,15,0.5,0.3135707553532721,-0.1391051859675682,0.0003436513751617286,0.0448216232639834,2.864396654689563e-06,0.002660100942918192,3.566243936101578e-05,1.627861530945179e-07,0.002063600911428495,1.745579163711484e-05,1.518558025549104e-07,0.001993370190939472,1.607918740377139e-05,1.619101156454075e-07,0.001985685621902997,1.499263942839728e-05,7.10919061654105e-08,0.00201982337057174,1.531099745786692e-05
8,2.7,12412,16,0.5,0.3175857886127522,-0.03160022930264537,0.0003761731990932428,0.04411999627384409,4.457633206033841e-06,0.002644186265846181,4.728371326091715e-05,9.900115689141913e-08,0.001998056866931825,1.7136848510271e-05,1.199630638893319e-07,0.001896541446635859,1.413857715335687e-05,4.598983045203788e-08,0.001934882700163502,1.494051907740749e-05,4.253473465642238e-07,0.001984657706295576,1.987420375694434e-05
8,2.7,12412,17,0.5,0.3119818450794936,-0.01732149703562566,0.0002431364229582152,0.04243748075727371,1.68213648052364e-06,0.002269843738640219,2.150159710540601e-05,9.473840725890092e-08,0.001829112233128465,1.092905191572967e-05,6.726359080559482e-08,0.00179665598893855,1.095194058230327e-05,6.953132788154127e-08,0.001779439628037768,1.021770975262679e-05,4.08194334457013e-08,0.001810384085736826,1.062091289767594e-05
8,2.7,12412,18,0.5,0.3126545803366829,0.1717628287906295,0.0003988129749523021,0.0453203390450751,3.136580601366907e-06,0.002725933988841235,4.309551048560583e-05,2.462835858412787e-07,0.002137820263669709,2.023186545654913e-05,2.160604987243222e-07,0.002086000098902965,1.900297702430669e-05,1.246192552454775e-07,0.00206637558262573,1.825210955585597e-05,-4.578930898632065e-08,0.002047462407590815,1.620969757490791e-05
8,2.7,12412,19,0.5,0.3147250131282835,0.4803635023530798,0.0003006007077367988,0.04252701592204307,3.200317365176023e-06,0.002467118906214304,3.387111579325238e-05,4.528696609185279e-08,0.001846751461614705,1.256239287457372e-05,4.154747243059605e-08,0.001787268355235957,1.169052966413508e-05,1.076568390084219e-07,0.001811049754163087,1.27002662840448e-05,-1.972251695430681e-08,0.001773928298693178,1.172508809225814e-05
8,2.7,12412,20,0.5,0.310624474008473,-0.7538026387862671,0.0004114415778517962,0.04746361251015067,7.354659432641121e-06,0.003084896749145071,5.813415960756745e-05,1.747972999603428e-07,0.002371191302873842,2.473103013060797e-05,1.708001193337153e-07,0.002265018031074091,1.85082310579391e-05,5.9397900078978e-08,0.002268731350542638,1.909109042602982e-05,-1.162022650371166e-08,0.002255241637253013,1.955427748641905e-05
8,2.7,12412,21,0.5,0.3144631106018972,-0.1995288030949625,0.0004366212888157426,0.04514089217015588,3.923008264647543e-06,0.002728473015737882,5.006719584805683e-05,2.191229334852099e-07,0.002100200319841458,2.150467172372885e-05,2.614696902165692e-07,0.002057842357034859,2.076545617045085e-05,1.38564327840564e-07,0.002016876602045166,1.861128280034488e-05,1.49422137107042e-07,0.002021670391656036,1.969202511158803e-05
8,2.7,12412,22,0.5,0.3175007472019473,0.08703777590401948,0.0004276755069018165,0.04782342217546427,3.82916536707304e-06,0.00304126580210742,4.759508889950442e-05,4.736053766026991e-07,0.002378588096012414,2.480765701911613e-05,1.469060781868663e-07,0.00231556692616157,2.099882938353575e-05,2.184722089225958e-07,0.00225353755796889,1.947623053632067e-05,1.738191157161049e-07,0.002254428665154247,1.970698807613924e-05
8,2.7,12412,23,0.5,0.3146188127479813,0.03092223989972605,0.0003402312734437452,0.04364161672924324,3.449825746356721e-06,0.002488119031122111,3.914289041184586e-05,-3.623432135786424e-09,0.00196278958375779,1.6473293796728e-05,1.785517957795311e-07,0.001939598226580855,1.540867895987379e-05,2.12157678178697e-08,0.001885066317337389,1.326591542247419e-05,8.47830584572645e-08,0.001886337309176162,1.369639129934561e-05
~~~

### chain-12413.csv

SHA256: 9e6e4975731cc74bfa372be79c938d2a214b22bed8aa02868577f910231240d6

~~~csv
8,2.7,12413,0,0.5,0.3163636656469062,0.2789084446244691,0.0002803239392990446,0.04193449647321936,2.296121659132912e-06,0.002333445706119424,2.94674093253428e-05,1.151823421143938e-07,0.001796957606182914,1.247423160258934e-05,6.937858546984419e-08,0.001751540065582302,1.14956062391743e-05,5.952918608203076e-08,0.001792104138843296,1.207085730279555e-05,6.267286360818298e-08,0.00176777178023081,1.179775304168702e-05
8,2.7,12413,1,0.5,0.3162514238199307,-0.09758087133204928,0.0004859942332353776,0.04681454565232587,4.660031221630738e-06,0.002977376365725766,6.001632021382457e-05,4.426538392392685e-07,0.002244638017261769,2.513232896547987e-05,1.546293857410287e-07,0.002163697141348701,2.138196546645146e-05,3.397350738608826e-07,0.002207967145807482,2.427986947638415e-05,1.957346357084864e-07,0.002173611449887467,2.265015797839367e-05
8,2.7,12413,2,0.5,0.3133584361586289,0.04480114906190486,0.0005948385849608711,0.04757943855936379,6.997818877511961e-06,0.003136962861818986,7.654595779304654e-05,4.966023680480458e-07,0.002351841508861424,3.186312958117189e-05,3.15641249256252e-07,0.002299750474335712,2.867330658758265e-05,4.500365811923457e-07,0.002306428908192833,3.068645985158897e-05,4.683838718327918e-08,0.002264588490059884,2.565113273664533e-05
8,2.7,12413,3,0.5,0.3090547953301881,-0.1026797196517249,0.0002835791850316869,0.04204073143283178,2.203330852253949e-06,0.002333261147853297,2.83528946970707e-05,1.566814609421442e-07,0.00182651090860411,1.321765132999151e-05,5.436976362064433e-08,0.00173783789272299,1.165164017002326e-05,6.699756130745148e-08,0.001765441620859124,1.159035767516206e-05,7.327833053821006e-08,0.00177035687002058,1.128254973479415e-05
8,2.7,12413,4,0.5,0.3151563437589193,-0.1113774990585705,0.0003979437396680928,0.04336865582884222,3.901888169247831e-06,0.002555667883777965,4.580076431708451e-05,2.723064312650119e-07,0.001955061489160922,2.017860994278793e-05,5.110825702332299e-08,0.001854719163855654,1.609351642523321e-05,5.522418483109347e-08,0.001863449384386256,1.571727094463255e-05,1.413502825148452e-07,0.001850429157591084,1.669650944899238e-05
8,2.7,12413,5,0.5,0.3177684238723677,0.2633022792998246,0.0003353789881217733,0.04306010905171042,2.845275834020028e-06,0.002477757091242713,3.626195237431732e-05,1.706166370021346e-07,0.001900197964662525,1.629521885165517e-05,3.670413639860243e-08,0.001824285012777753,1.32886399333188e-05,1.350138761200551e-07,0.001874945039604766,1.467505995135724e-05,9.551184932977656e-08,0.001859257945660678,1.340951685185007e-05
8,2.7,12413,6,0.5,0.3148475152608507,0.138831713051361,0.00033459264804836,0.04451748915987125,2.781298696831236e-06,0.002617755916109174,3.418259842797721e-05,1.378132713819506e-07,0.001985787179183341,1.511899900163766e-05,7.736159315141437e-08,0.001965393094541893,1.391988985868138e-05,1.725549582694266e-07,0.001959165664172521,1.474892754596406e-05,4.308622309629953e-08,0.002029678721531277,1.586968674905742e-05
8,2.7,12413,7,0.5,0.3153101819212269,0.1512493978654218,0.0002508789590268461,0.04265209584425302,2.032109234603869e-06,0.002366179942668006,2.50257434454904e-05,5.722676829248839e-08,0.001858119949290804,1.056325816081167e-05,6.182285705384508e-08,0.001821131209323143,1.085081901168278e-05,9.070313760122806e-08,0.001809832271410859,1.031154219412497e-05,4.072297346912154e-08,0.001805864689097814,1.117754422201421e-05
8,2.7,12413,8,0.5,0.3115749525782353,-0.4807993865303135,0.0002448133197128211,0.0415876410574328,2.91031683598789e-06,0.002367625921590606,2.978358494965681e-05,1.228642941718884e-07,0.001768503910135843,1.19364947526695e-05,-1.017830951881884e-09,0.001754038129788938,1.02947828353095e-05,4.972620381874414e-08,0.001730015716296862,9.593693941905701e-06,6.68453242100493e-09,0.001724061912717545,9.223177520522114e-06
8,2.7,12413,9,0.5,0.3097119322508329,0.07487730765637746,0.000398550629726225,0.04277161444696596,3.462328680396498e-06,0.002447816478690245,4.320457131195789e-05,2.402050269850146e-07,0.001900011504727004,1.92081194619849e-05,1.796365325592541e-07,0.001824317727124327,1.707090275483329e-05,9.707405142418262e-08,0.001802871072969981,1.645447199390866e-05,1.296701904145999e-07,0.001808221469471711,1.525932437961261e-05
8,2.7,12413,10,0.5,0.3168155600889295,0.08479586367824302,0.0004485912842749736,0.04587544403152809,5.808157127944604e-06,0.002875402893640755,6.063874526592575e-05,1.021502259835689e-06,0.002211505952646139,2.888370913577235e-05,2.734218911906905e-07,0.00216171594776168,2.318141334267275e-05,1.701507238539056e-07,0.002096065931679827,2.064013069565018e-05,1.888805637651521e-07,0.002059103778497562,1.77878485347166e-05
8,2.7,12413,11,0.5,0.3201627290762784,-0.05727934048015968,0.0003954063843957532,0.04706624989715161,3.999384063162327e-06,0.002931877036598686,4.60160038943236e-05,1.792587984732046e-07,0.002280791172647918,2.129621896469387e-05,1.283014129388612e-07,0.002251982446153513,1.980134903522424e-05,6.17680155341303e-08,0.002261869236342476,1.894063122571822e-05,2.330148505281743e-07,0.002220705436932752,1.957702729981519e-05
8,2.7,12413,12,0.5,0.3130884900909042,-0.5229571186226581,0.0004510092132998214,0.04562718570859145,4.653769895689971e-06,0.002842112664716295,5.696042829923124e-05,4.529563243955606e-07,0.002214753144637635,2.645959760654991e-05,2.039712245730333e-07,0.002085532104581518,2.063134601299748e-05,8.042189726979613e-08,0.002093662656785099,1.962844556189696e-05,2.416424674660121e-07,0.002086305385941808,1.962523387034112e-05
8,2.7,12413,13,0.5,0.3092384773312967,-0.1589318464701277,0.000284387579478261,0.04490851288077407,2.831189598991237e-06,0.002632431532389607,3.085920836712871e-05,1.878082455940689e-07,0.002102080219103615,1.486686027259296e-05,5.800005173830633e-08,0.00199325788315914,1.242192298054914e-05,7.292811269061862e-08,0.001991284718399039,1.279472092785608e-05,5.520810506782961e-08,0.002006646405524921,1.227613031137907e-05
8,2.7,12413,14,0.5,0.3130371353347494,0.2053426487754098,0.0003314281519579685,0.04303633733616248,2.776074906781677e-06,0.002436659276440931,3.46765861504478e-05,2.629407504437621e-07,0.001907793942130892,1.687882330200702e-05,1.686075407690174e-07,0.001851764468221747,1.483107277018227e-05,6.529884806564251e-08,0.001820842539283325,1.314871563703387e-05,1.326364642484847e-07,0.001837458928989327,1.403858851647721e-05
8,2.7,12413,15,0.5,0.3127039254412683,-0.03722798006816224,0.000264743031719244,0.04220761276216222,2.709315937894826e-06,0.002366947922130549,2.685636982718479e-05,1.175505839671995e-07,0.001836832559789148,1.286799961991344e-05,8.221381817718612e-08,0.001780018785027668,1.155525790132849e-05,3.89107125149354e-08,0.00175801089831426,1.097621525212913e-05,-2.115765769847168e-09,0.0017388876560654,1.050701904373625e-05
8,2.7,12413,16,0.5,0.3166020099626885,-0.459259051917945,0.0004977813888216236,0.04623049064554486,1.557803547042526e-05,0.003085397927583151,9.468874535131521e-05,4.059550610265143e-07,0.002245806980767598,2.632164406853131e-05,9.490751069988395e-08,0.002154756601371655,2.253562695586907e-05,7.017171805836564e-07,0.002204533658074899,2.847801676336635e-05,-1.269509467057856e-08,0.002188827154808471,2.441659807571124e-05
8,2.7,12413,17,0.5,0.3168196169682241,-0.2359089399583717,0.0004709568016627601,0.04722493194683494,6.697438010097314e-06,0.003067493496307274,6.423093893507746e-05,5.018606477879208e-07,0.002306629225581096,2.590239697529563e-05,5.192453101064804e-07,0.00227842606737074,2.549912350152115e-05,2.108363258971179e-07,0.002243839804256475,2.218862948110252e-05,1.935348336735431e-07,0.002219054047031179,2.234483316390835e-05
8,2.7,12413,18,0.5,0.3116501117561749,-0.5027881236825582,0.0003884222602648478,0.04508558081840719,3.975401198866483e-06,0.002772601149179277,4.487311211865083e-05,2.730773733957708e-07,0.002128976682415949,2.127109822265425e-05,1.384379956085141e-07,0.002044331860380947,1.769255346193463e-05,8.258874846460755e-08,0.001998698520757361,1.573502109760758e-05,2.029286711532195e-07,0.002003125814647751,1.736654008671718e-05
8,2.7,12413,19,0.5,0.3136100111163924,-0.0924555786252448,0.0003707624317170682,0.04486590939417762,3.431516915203931e-06,0.002699123794110773,4.036027258506365e-05,4.47288501903985e-07,0.002097209625216824,1.995974425956705e-05,3.799047733817363e-08,0.00198861878136154,1.560046850040811e-05,9.812274040329833e-08,0.002027166995426439,1.686142990933215e-05,2.049250323283269e-07,0.001989580181528688,1.714744160005425e-05
8,2.7,12413,20,0.5,0.3112001749926786,0.006293691963151598,0.0005969589666101419,0.04877148848705569,7.394788273254371e-06,0.00330619858762385,8.007779809606536e-05,4.178800993347763e-07,0.002494240116894687,3.36527427240882e-05,2.714830771284935e-07,0.002393192079812623,2.879149816846453e-05,5.215380408402491e-07,0.002352696101359896,2.959613258522268e-05,3.707607409702829e-07,0.002354685714062878,2.888830694312286e-05
8,2.7,12413,21,0.5,0.3146882710651618,-0.01613045628011435,0.0005360036481879289,0.04739179606693918,1.821566313935052e-05,0.003193372895164112,0.0001021974483042705,-3.136129208691586e-07,0.002380189095541942,3.613939030455572e-05,2.940995566515092e-07,0.002240527471725794,2.406473071270206e-05,1.833415000317091e-07,0.002230658459794408,2.302288476991497e-05,1.729237561040219e-07,0.002225359957785274,2.376976229630995e-05
8,2.7,12413,22,0.5,0.3188088288457622,-0.260853284579129,0.0004338322701806841,0.04605588626045371,5.177907530756013e-06,0.002894086633905991,5.560285249999317e-05,3.070922402730314e-07,0.002210080134110326,2.305214811194207e-05,1.85331579081108e-07,0.002159031077090396,2.107876255166305e-05,1.720303218345953e-07,0.002147707791584818,2.081602623688276e-05,1.610186488793124e-07,0.002123999411233925,1.924730092776624e-05
8,2.7,12413,23,0.5,0.3122567422760866,-0.04830521440722195,0.000398922452872911,0.04428227683021184,4.930239766056134e-06,0.002655426848292986,4.976741639644317e-05,3.509064598499516e-07,0.002035191981104338,1.980481917236155e-05,-8.379351423787458e-08,0.00195543095811895,1.570192409769112e-05,1.143173580891e-07,0.00198313225153333,1.779511910754758e-05,1.344605954758914e-07,0.001992372408097484,1.938399962477108e-05
~~~

### chain-12421.csv

SHA256: 7054cfaee9fbd88ba704c96774a65f776f95e74f797bda3a6c69a792ba778a28

~~~csv
12,2.85,12421,0,1.125,0.2926572868809009,-0.2295389555430061,2.964846452449346e-05,0.01102713014480327,2.265836645361561e-08,0.0001651702051141544,9.170542503204624e-07,1.739157540209981e-09,0.0001283326586233007,4.011403055666104e-07,7.684951541318831e-10,0.0001219019423311593,3.253814118454353e-07,8.615179913599117e-10,0.000121377777825153,3.308797822580724e-07,8.366553505585945e-10,0.000121377169278367,3.337635233243836e-07,8.595851634438478e-10,0.0001213827522778526,3.23681068140514e-07,9.196585311457331e-10,0.0001204316146435402,3.185150069577081e-07
12,2.85,12421,1,1.125,0.2952103719804327,0.2759853295843008,6.748625487959609e-05,0.01125372714098916,1.885612012028357e-06,0.0002184311230403478,9.747687284115622e-06,1.1026845539541e-08,0.0001373140852437913,9.95518594604529e-07,3.037725593235451e-09,0.0001318130620503724,9.926873798187595e-07,7.821273727639471e-09,0.0001299560372105286,9.08800484800625e-07,2.259301078285928e-09,0.0001297522471970596,8.842193207027994e-07,2.58994051253283e-09,0.0001298086076940345,7.779329786229408e-07,2.614334648562679e-09,0.0001306148057985405,8.001223522124418e-07
12,2.85,12421,2,1.125,0.2931496525873428,0.9723534743622365,4.235158354015404e-05,0.01173063329981583,4.510539386768734e-08,0.0001939562176145845,1.514995733993961e-06,3.462165695019059e-09,0.0001483954128988552,6.281020241595874e-07,1.886645077776945e-09,0.0001394600060459932,5.120254524802982e-07,1.704016542175761e-09,0.0001374673284627555,4.885986553096658e-07,2.183297730420222e-09,0.0001383643649743693,5.243306052179163e-07,1.555301462398719e-09,0.0001377466838083431,4.924698995086347e-07,2.808711436123617e-09,0.0001387456347378572,5.278239400738752e-07
12,2.85,12421,3,1.125,0.2932945418905881,-0.1220584934474596,3.692635863655766e-05,0.011890262463251,2.577045047251622e-08,0.0001906047364803378,1.131026562157536e-06,2.287878157733163e-09,0.0001488792134091743,5.134998842131598e-07,1.355018273436145e-09,0.000142195970024421,4.363128266288758e-07,1.262906150691681e-09,0.000140906021788822,4.28982459600533e-07,1.135383506969942e-09,0.0001407417221771743,4.286202564247099e-07,1.37998301311441e-09,0.0001411210867323259,4.334575875649223e-07,1.352464593637329e-09,0.0001415745314787378,4.598904712265621e-07
12,2.85,12421,4,1.125,0.2941148314026034,-0.2753524791064805,4.627005554281135e-05,0.01163335080652718,1.029253849779652e-07,0.0001981629913894182,2.132098142522103e-06,4.395800793154838e-09,0.0001437420999090019,6.602008341467121e-07,2.375370428699342e-09,0.0001375162031904593,5.978722101274361e-07,-2.537457612779799e-10,0.000136004667229421,5.689680434722932e-07,1.417023741407956e-09,0.000135780862147548,5.273447858213216e-07,1.482923163635455e-09,0.0001330150030853647,4.979321130053191e-07,9.35880564491877e-10,0.000134190258649253,5.158727476862748e-07
12,2.85,12421,5,1.125,0.2962722030218742,0.5973046871967322,3.376259623253901e-05,0.01144225514878339,2.986836623782595e-08,0.0001798753852441817,1.153118517219869e-06,3.269905628019729e-09,0.0001382141368951694,4.800405930687828e-07,3.181311646341979e-09,0.000133918179585469,4.494388696028885e-07,1.412895984541363e-09,0.0001332805166060785,4.199802404810059e-07,1.231259777172542e-09,0.0001312327984578991,3.864923010594779e-07,1.031601533791134e-09,0.0001323361113397605,3.920773679244884e-07,3.030435770099596e-09,0.0001325566840237049,4.449768489061997e-07
12,2.85,12421,6,1.125,0.2945845101060389,0.08996399447718882,3.919903104448541e-05,0.01188243601023817,3.51620452247673e-08,0.0001945113130449942,1.327794383642391e-06,2.983380416774821e-09,0.0001491771082625361,5.502949375721066e-07,1.634297049175024e-09,0.0001448392027292045,4.930228619968294e-07,1.458717144788712e-09,0.0001402954117481768,4.514547194805084e-07,1.668323753406131e-09,0.0001395915833903065,4.490534849074802e-07,1.788365805343134e-09,0.0001403196988148667,4.682654841467031e-07,1.217791665283505e-09,0.0001374591239214244,4.364705587650673e-07
12,2.85,12421,7,1.125,0.2949271553921917,-0.6314625351745755,2.659969649218472e-05,0.01116012760674946,1.70558715933776e-08,0.0001662492962235231,7.765881702054956e-07,1.952038527656178e-09,0.0001317059238613096,3.682802795854938e-07,1.658450430931867e-10,0.0001253381090207484,2.890708608468365e-07,7.484713025423599e-10,0.0001242601995266757,2.980824278895471e-07,1.064111345170264e-09,0.0001248446213928145,3.199376002170746e-07,7.932453164558531e-10,0.0001242427991073726,3.047383903629807e-07,9.655698950019125e-10,0.0001246261238902402,3.141770882033072e-07
12,2.85,12421,8,1.125,0.2934284802823464,0.1147030924129921,3.990751214836524e-05,0.01156601528364415,3.528359971344466e-08,0.0001894083219893474,1.373596709694031e-06,3.750478728762568e-09,0.000144783756483547,6.251691973611682e-07,1.665322634010544e-09,0.0001365707579034046,4.72119680666329e-07,1.507360474206678e-09,0.0001335197475153115,4.525041159211089e-07,2.492727259122005e-09,0.0001365670558146803,4.983222474389555e-07,1.277360407047972e-09,0.0001335208608629953,4.4189915207146e-07,1.290390436810039e-09,0.0001317730269176627,4.269245660422318e-07
12,2.85,12421,9,1.125,0.2949188740557674,0.8743507480653758,4.198932062397758e-05,0.01216621211274238,3.615795404498496e-08,0.0002021335560566562,1.422322158163719e-06,6.762653931445178e-09,0.0001602440329064884,7.369961194763287e-07,3.098650784438958e-09,0.0001521471558889934,5.901081650557344e-07,2.015146685294401e-09,0.0001498876817739963,5.271815655822299e-07,2.086638909503782e-09,0.0001476647430358525,5.098860496212118e-07,2.354714586376439e-09,0.0001482430703185806,5.273448300983603e-07,1.460700019499831e-09,0.0001470622517372924,5.058712329046662e-07
12,2.85,12421,10,1.125,0.2944830859775858,0.3926393488195685,3.243957902938036e-05,0.01150188406455778,2.177526154221295e-08,0.0001787946374733725,9.851112792942504e-07,2.419874146455371e-09,0.0001391391101858417,4.538624497005738e-07,9.59472348097675e-10,0.0001315991651951188,3.683091553996381e-07,7.709268816193437e-10,0.0001308188794848493,3.536810816710471e-07,1.042856690615516e-09,0.0001312703570153214,3.684968470232548e-07,6.798976995239815e-10,0.0001323588782818939,3.684728520255736e-07,6.560289649782205e-10,0.0001315718456354688,3.571482690039615e-07
12,2.85,12421,11,1.125,0.2929817538937885,-0.4026149544360982,3.687580571066044e-05,0.01132839244409389,2.544129307302024e-08,0.0001796824083709509,1.175249382653194e-06,3.82784308308831e-09,0.000138313089990685,5.433604139775481e-07,1.534203783309095e-09,0.0001295833161794154,4.347991992495875e-07,8.067360447286175e-10,0.0001291839180369402,4.129559177953675e-07,8.73444385037903e-10,0.0001272663058531104,4.019468706092775e-07,1.084519518770358e-09,0.0001263163929922164,4.010624253058369e-07,9.010609690859768e-10,0.0001262356702128971,3.984006280401737e-07
12,2.85,12421,12,1.125,0.2930707393820469,-0.2731337462797667,2.962170191783957e-05,0.01155898928468859,1.750623901295614e-08,0.0001787857623829687,8.304772421806492e-07,1.524166458582367e-09,0.0001389562687675975,3.805415394999216e-07,1.309571561743491e-09,0.0001350431968512643,3.587831723414648e-07,9.296207486288395e-10,0.000133853500350441,3.492730092647394e-07,9.351043794206144e-10,0.0001326083470958896,3.417671507799829e-07,7.860386375007115e-10,0.0001347456994556198,3.468222709473348e-07,8.286845357440953e-10,0.0001339069904430325,3.458387409601731e-07
12,2.85,12421,13,1.125,0.2929267141150163,-0.998321703026348,3.2276251088172e-05,0.01118375977062709,2.039297991236795e-08,0.0001716064331463858,9.703201091972893e-07,3.19963000352553e-09,0.0001346148773038901,4.740918454081723e-07,1.684867480766678e-09,0.0001290159777691795,4.123428901568053e-07,1.032271690357256e-09,0.0001259683897400284,3.750586028753453e-07,1.076427118921602e-09,0.0001265854404834998,3.714566805764458e-07,6.60531482055113e-10,0.0001236444652549856,3.393677801525882e-07,8.548526070623285e-10,0.0001266973693507768,3.541042270371908e-07
12,2.85,12421,14,1.125,0.2935269072946601,0.2821095006414009,3.584854333833797e-05,0.0113627757506454,2.320563069471948e-08,0.0001747575587667695,1.078212217231317e-06,2.007350062994865e-09,0.0001356514931522582,4.780701787814043e-07,2.220154814918718e-09,0.0001314157010174539,4.445950219865612e-07,1.597576421626448e-09,0.0001297650103467345,4.164695398923082e-07,1.781839432878934e-09,0.0001324245672117971,4.559095068830592e-07,1.671150869048664e-09,0.0001299314338726767,4.275627849599605e-07,1.944173311378665e-09,0.0001304402571359591,4.439295818225685e-07
12,2.85,12421,15,1.125,0.2948713638411792,-0.7803946478385487,3.155689846589373e-05,0.01131856110572846,2.530386867523031e-08,0.0001750548907017461,1.014335045242093e-06,1.630210929462134e-09,0.0001346216577342819,4.210451020610556e-07,6.167087525115364e-10,0.0001284397233657456,3.497592642048362e-07,6.983840658486202e-10,0.0001290062616100524,3.686567742285643e-07,1.026264609139419e-09,0.0001276534032772405,3.627354576394924e-07,9.33864109334519e-10,0.0001275495682313251,3.535258407617974e-07,1.450030760266514e-09,0.0001273911681179067,3.768364177907976e-07
12,2.85,12421,16,1.125,0.2946706988231672,0.3282221626957089,4.239786849317241e-05,0.01239160511639165,2.976194268102993e-08,0.0002112407583043138,1.353272444911448e-06,4.700664631987875e-09,0.0001631415728221247,6.728002007515759e-07,2.652567820194094e-09,0.0001542717893322533,5.415510468617533e-07,3.100372320715792e-09,0.0001585478979093758,6.074915934630563e-07,2.154967992709756e-09,0.0001548286078393673,5.439979472553783e-07,2.620424050112571e-09,0.0001560061588757363,5.611279887133219e-07,1.795659093263296e-09,0.0001561667795626584,5.442309387920916e-07
12,2.85,12421,17,1.125,0.2943118429571983,0.3051093981616864,3.61320215727794e-05,0.01181398085779243,2.613215492240033e-08,0.0001903829229549272,1.150222935996678e-06,3.966413784690481e-09,0.0001487530529515851,5.521388682278298e-07,9.658157701305821e-10,0.0001400545810122765,4.274237737428218e-07,1.335280005517045e-09,0.0001402223220728144,4.365279625109654e-07,1.116074211673037e-09,0.0001397012690297148,4.274058135392479e-07,1.126086231994613e-09,0.0001407481942203232,4.387013407132937e-07,1.210274585416795e-09,0.0001410563402015018,4.5452513026716e-07
12,2.85,12421,18,1.125,0.2954286682762806,0.6553358431033554,3.468616209422921e-05,0.01179236276054915,2.370033418217121e-08,0.0001874207558805752,1.074960384402233e-06,3.257570670023721e-09,0.0001485187930124946,5.124896161439454e-07,1.33955701529276e-09,0.0001419983260597321,4.350285076331373e-07,1.080607026956209e-09,0.0001402037630151013,4.08990727791083e-07,1.022968692594106e-09,0.0001393808221814455,3.980926869151909e-07,1.533278906597684e-09,0.0001405995387373443,4.18780011806073e-07,1.969504773549224e-09,0.0001403734917423894,4.259815689521971e-07
12,2.85,12421,19,1.125,0.2928724873548613,-0.1657538025343152,2.954114362849741e-05,0.01118991349527908,2.191270193399609e-08,0.0001727625675131362,9.345173327106851e-07,1.650657911745833e-09,0.0001327337152108392,3.962978247071787e-07,5.716167679898523e-10,0.0001256229329474687,3.181770049812951e-07,7.586722792042261e-10,0.0001253651563661491,3.200554144857385e-07,1.080012715866851e-09,0.0001277124778367932,3.551130919013311e-07,1.489451653663333e-09,0.000126801883456363,3.518277812124026e-07,7.337473391202137e-10,0.0001251438464033318,3.323719456369318e-07
12,2.85,12421,20,1.125,0.2950535293402266,-0.2321403046256172,2.640209149690141e-05,0.01108571187290313,1.67046752028902e-08,0.0001636854937793928,7.714605748683649e-07,2.000661702281351e-09,0.0001281616890889024,3.492952185331438e-07,1.667195445712736e-09,0.0001253206134288263,3.206112880299491e-07,1.041881934653083e-09,0.0001240839389445732,3.094675241037481e-07,5.66906886824394e-10,0.0001221983377538963,2.862932589988519e-07,8.335638040294187e-10,0.0001219014432181899,2.88091791134674e-07,3.550759443469624e-10,0.0001208904361544949,2.556302864561996e-07
12,2.85,12421,21,1.125,0.2946209953945995,1.344247650001885,4.187886536225795e-05,0.01213297684942585,5.236895377189233e-08,0.0002054545764106767,1.621899847182285e-06,5.293643663362403e-09,0.000158993125426352,6.733849022001968e-07,1.90364448729451e-09,0.0001511886889808979,5.493909472146348e-07,1.288063992992545e-09,0.0001489315589375891,5.157324751616737e-07,1.888026315632211e-09,0.0001489617385887638,5.280048918801625e-07,2.796977144017429e-09,0.0001487922252999354,5.511972001463903e-07,2.159676878569975e-09,0.0001513249078373961,5.701438700999928e-07
12,2.85,12421,22,1.125,0.2938802897754865,-0.07549582761137659,4.333944741625385e-05,0.01204972388636171,3.218610344571571e-08,0.0001995098934784019,1.417619300007758e-06,2.813473238972528e-09,0.0001533362368830489,6.117662581848304e-07,8.598949338020908e-10,0.0001432765168933933,4.725835582924977e-07,1.660125159405865e-09,0.0001448303292303925,5.209683151743537e-07,1.665521360630393e-09,0.0001436055438503968,5.036354196981913e-07,1.23322900373662e-09,0.0001422756147688144,4.767513156337693e-07,1.406127345884782e-09,0.0001431687618686451,4.842420301146409e-07
12,2.85,12421,23,1.125,0.2923791130979174,-0.253415967500819,3.226055353301575e-05,0.01094826973105322,2.731196485878745e-08,0.0001667161681356321,1.063400356128894e-06,2.507869457994577e-09,0.0001298086992218608,4.597135900927908e-07,1.197824459488586e-09,0.0001237195559995349,3.778669669137264e-07,7.922632924364444e-10,0.0001214054017519218,3.500747994295609e-07,1.141257423450735e-09,0.0001221872839628736,3.638063598429121e-07,1.210825086214965e-09,0.0001223121282707671,3.634935183672372e-07,1.244696025671327e-09,0.0001240511064195391,3.871043191137777e-07
~~~

### chain-12422.csv

SHA256: 92a2cd585960e4ed4a3dce26fa0a775fcefe0327f7884e61e79d2a91997638ec

~~~csv
12,2.85,12422,0,1.125,0.2936383522426437,-0.1383108819653997,3.086288470191661e-05,0.0110495470270783,2.309745465364226e-08,0.0001677897749638786,9.864247640649677e-07,3.295156318752159e-09,0.0001284477853907863,4.298348781262944e-07,9.475073951211901e-10,0.0001213840314015606,3.331884247318594e-07,9.963858381617954e-10,0.00012395935000313,3.580607905629029e-07,3.831364344841328e-10,0.0001220602062334973,3.307165511989196e-07,8.595404362046747e-10,0.0001211560080226091,3.380943054770607e-07,1.016346147564329e-09,0.0001221105369882286,3.329135133596667e-07
12,2.85,12422,1,1.125,0.2953124112943565,-0.3244946083436194,3.571239417624334e-05,0.01182886859159933,2.580756982354685e-08,0.0001912534554696325,1.143149774309286e-06,3.72354523462212e-09,0.0001489992923780553,5.473309761633932e-07,1.873082751495707e-09,0.0001414690424380087,4.615298629780105e-07,1.551104596457051e-09,0.0001420770779374548,4.47633555730763e-07,1.485867721071692e-09,0.0001412981519013564,4.446240955016117e-07,1.314972143501962e-09,0.0001413540315061235,4.285370894252965e-07,9.458059967886353e-10,0.0001419217173141989,4.116984452707618e-07
12,2.85,12422,2,1.125,0.2935267641522037,-0.05114759240310711,3.723074639843294e-05,0.01174334742995818,3.704276937469361e-08,0.0001934600069461182,1.301465352309173e-06,2.018224182901836e-09,0.0001468697151999602,5.262369694610977e-07,1.66646671373742e-09,0.0001404869040132969,4.738207610189407e-07,2.079302681487317e-09,0.0001401069205360597,4.746382303369038e-07,1.126152779673492e-09,0.0001368738661775428,4.164090103237218e-07,1.557518316489567e-09,0.0001352359013460181,4.210677807727854e-07,9.893491050022399e-10,0.000134964749763306,4.010273453510791e-07
12,2.85,12422,3,1.125,0.2942390248291836,0.4331383683172678,3.495714218692538e-05,0.01180416255524625,2.318414861418102e-08,0.0001893221243818521,1.080409097383756e-06,3.21606880037921e-09,0.0001481043420849909,5.165004905181749e-07,1.565940933475344e-09,0.0001422657791620602,4.376773080990047e-07,8.412827285060758e-10,0.0001387056974123096,3.935950931231323e-07,7.850033298184391e-10,0.0001402074963916276,4.13600794131605e-07,1.653600685072158e-09,0.0001394383634992067,4.119762024951669e-07,9.695937670839689e-10,0.0001394828494186397,3.76694425590678e-07
12,2.85,12422,4,1.125,0.2947843776832923,0.2656044018178481,2.630349346658377e-05,0.01148483685700533,1.528168081621867e-08,0.0001738596024163904,7.451702955335787e-07,1.078981586012902e-09,0.0001373733692339917,3.334471540587314e-07,6.617767565603577e-10,0.0001323191871871316,2.975687896064615e-07,4.881935735554958e-10,0.0001332105788779436,3.054917489043658e-07,6.328781424926124e-10,0.0001326959239069594,2.984957640653787e-07,7.171455061481323e-10,0.0001330186665376944,3.11323256722653e-07,4.747468183067446e-10,0.0001309324288831424,2.91929872443485e-07
12,2.85,12422,5,1.125,0.2956503833277083,0.2845382237372491,4.666700979051606e-05,0.0123554834847432,5.039874331357e-08,0.0002165464345322846,1.755243584441032e-06,6.065119018007139e-09,0.000166212446858032,7.607227907227875e-07,2.747967477989633e-09,0.0001559099461041752,6.010724174295441e-07,1.439818654912177e-09,0.0001511460793838755,5.204760076964774e-07,2.987011172697617e-09,0.0001543856513197597,6.064915463390331e-07,3.097685604519105e-09,0.0001534772039978633,6.01184707882317e-07,1.658087449261712e-09,0.000154976936004551,5.871031863156411e-07
12,2.85,12422,6,1.125,0.2942559877287003,1.315910151008576,4.106336278352098e-05,0.01219163363504745,3.771201685348802e-08,0.000204358516757538,1.429297176010056e-06,3.440081427122684e-09,0.0001578075979799989,6.180523741474651e-07,3.064827216537054e-09,0.0001516212459738415,5.608594981750837e-07,1.918527393670298e-09,0.0001507217649335135,5.310239782534816e-07,2.182671929531593e-09,0.0001494253381039787,5.145427508062374e-07,2.209791604980593e-09,0.0001497982878111928,5.252068775103615e-07,2.102600078817847e-09,0.0001497353535205643,5.155451314954447e-07
12,2.85,12422,7,1.125,0.2931460120461145,-0.3955840572442675,3.763832266787104e-05,0.01157518428806235,2.144113792433539e-08,0.0001815578234194745,1.087611445988227e-06,3.763510534517336e-09,0.0001426531554759953,5.556889567274903e-07,2.258145387355664e-09,0.0001367675244797112,4.70521615116492e-07,1.499873398039609e-09,0.000134257101959793,4.3936030995428e-07,1.279361429384626e-09,0.0001333464656124674,4.303953252856653e-07,1.11776701904112e-09,0.0001330367728289026,4.280852208231047e-07,1.17527181059566e-09,0.0001323582591645397,4.205033548495482e-07
12,2.85,12422,8,1.125,0.294068455952734,-0.5239533877621705,3.617580111698656e-05,0.01138878553072101,2.917181039769857e-08,0.0001778955322207739,1.179051336059586e-06,4.036978132107706e-09,0.0001387339152547802,5.49576516971067e-07,1.790392778905879e-09,0.0001310338106943309,4.292796769568032e-07,9.485414998332817e-10,0.0001291054919131898,3.986505969175542e-07,1.087972316944241e-09,0.0001283029499914663,3.90355001141156e-07,1.298965170884402e-09,0.000129746474831888,4.140790973692556e-07,1.491341130638503e-09,0.0001320508142907999,4.50230474836706e-07
12,2.85,12422,9,1.125,0.2933040296496272,0.8018562142920196,2.643929023248756e-05,0.01067176570329119,1.758001374737061e-08,0.0001551588270569305,8.048477812983507e-07,1.116868591784906e-09,0.0001193596090524819,3.168134153980326e-07,6.813167720044626e-10,0.0001138348830096396,2.774827127839892e-07,8.241862693970173e-10,0.0001131449909357278,2.742934824568969e-07,4.594792860464134e-10,0.0001130878757896121,2.649416975505418e-07,1.092250890873898e-09,0.0001137235147145876,2.845711894154762e-07,3.716489927725412e-10,0.0001148531045449288,2.844973471938963e-07
12,2.85,12422,10,1.125,0.2938039508737854,-0.1327538226385349,5.453121833377231e-05,0.01282285189726119,7.215141123850904e-08,0.0002361661017444192,2.218264815409342e-06,6.840641846822016e-09,0.0001785177421333488,9.300195928535708e-07,2.941005113428053e-09,0.0001665329704700124,7.318833256564605e-07,3.538454802018687e-09,0.0001621323283353623,6.895232954350344e-07,2.469759325286657e-09,0.000162781212669527,6.808363840013496e-07,1.706754024437044e-09,0.0001606481609772317,6.315090180353891e-07,2.469792893366869e-09,0.0001628606639164157,6.761057972800339e-07
12,2.85,12422,11,1.125,0.2943371536177746,-0.6222191513939275,3.971496393908541e-05,0.01156866784420764,3.798046222996216e-08,0.0001867820723736884,1.390949933903752e-06,3.330454227360251e-09,0.0001425718360460647,5.710095131696187e-07,1.014828100785239e-09,0.0001343662652465903,4.470561620568891e-07,2.041707189706547e-09,0.0001350574581509035,4.812647334899326e-07,1.151283539864469e-09,0.0001344346059054915,4.671592490988623e-07,1.734648294056971e-09,0.0001330112765535083,4.482454230765903e-07,1.631427489602175e-09,0.0001322485543988757,4.36389884755281e-07
12,2.85,12422,12,1.125,0.2916447055062536,0.1608904773837287,2.854978913465711e-05,0.01104336872849006,1.613542091962079e-08,0.0001667964836377459,8.116207184652077e-07,1.942877036877187e-09,0.0001294947294778646,3.885724272392449e-07,1.370852016897076e-09,0.000125774819802021,3.545839117673363e-07,1.04974905002272e-09,0.0001228135305833473,3.174205299798432e-07,1.195608769794111e-09,0.0001235628877436104,3.365076627950543e-07,1.081317945850586e-09,0.0001217855743373893,3.162318482026361e-07,1.454168515474846e-09,0.0001233804899310231,3.377449479159648e-07
12,2.85,12422,13,1.125,0.2955653392839686,-0.3968547374974452,3.286609445212243e-05,0.01193270695556415,1.980113690536814e-08,0.0001905690665801413,9.749027094226573e-07,3.339722102226398e-09,0.0001522351614059515,5.047903061650968e-07,1.437235563397438e-09,0.0001453838409917061,4.273994597787346e-07,9.005705259284057e-10,0.0001442037472388991,4.011289161552967e-07,7.26974820578352e-10,0.000142948974704505,3.850767550993043e-07,9.148644628628097e-10,0.0001424184671581766,3.860498442964098e-07,1.120626262322714e-09,0.0001438784448317193,4.075814783108054e-07
12,2.85,12422,14,1.125,0.2940884786971823,0.5318705958648139,3.40042968391893e-05,0.01173532686821193,2.401111660702128e-08,0.0001865678047105735,1.055477317413001e-06,2.590626714477294e-09,0.0001459967598495988,4.958020344540913e-07,1.587648737751427e-09,0.0001399419488191612,4.219371473168786e-07,1.029992227245759e-09,0.0001377330056716203,4.102328005841605e-07,1.163218971839681e-09,0.0001377484635863017,4.01893103239314e-07,1.184600467645345e-09,0.0001411028458825144,4.262241984311278e-07,1.964598305308566e-09,0.0001409396645157548,4.372906278092788e-07
12,2.85,12422,15,1.125,0.292653820484065,-0.2405734115928916,2.911853120565638e-05,0.01084930332545077,2.857562529240858e-08,0.0001646305786422169,1.015249944305517e-06,2.401173417179238e-09,0.0001272395976394767,4.158547007719917e-07,1.153704250142128e-09,0.0001198003477660524,3.311800250003597e-07,4.175540866918188e-10,0.0001179343471919483,3.029613441896933e-07,8.5496084099998e-10,0.0001176077991554996,3.269524823047901e-07,7.626517275549932e-10,0.0001188597305033971,3.243682742944662e-07,8.260246644766499e-10,0.0001179374481425123,3.03970030370386e-07
12,2.85,12422,16,1.125,0.2929391496509,-0.3494623550808483,5.135838805627791e-05,0.01250704328017447,1.250848994126234e-07,0.0002288765416439126,2.621685531352195e-06,2.92831218749911e-08,0.000176628173237736,1.238155667267748e-06,7.492591972230781e-09,0.0001648066219000967,8.435083969978968e-07,7.322271633563471e-09,0.0001607529634231763,8.069499505400729e-07,8.282278436520994e-09,0.000161019783066885,7.932928642730167e-07,4.380843751629578e-09,0.000157497491909886,7.086291640260787e-07,2.220386564202328e-09,0.0001544708710127369,6.29833560617068e-07
12,2.85,12422,17,1.125,0.2933673032469047,-0.6330437963099047,3.704604027105731e-05,0.01139409403822021,2.406690504476576e-08,0.0001784774686466136,1.14313856828388e-06,3.386215194010944e-09,0.0001383754054774688,5.256871269119915e-07,1.598334058292812e-09,0.0001302126018325477,4.354254686650359e-07,1.079820533276287e-09,0.000128544077937288,4.079178790673923e-07,9.974326392745724e-10,0.0001283979330478916,4.014649780656933e-07,6.09757258701001e-10,0.0001285254462935563,3.912090023971993e-07,1.005405797400587e-09,0.0001318637787027278,4.485744199090761e-07
12,2.85,12422,18,1.125,0.2944512970504405,-0.4909579323373134,3.341013576796694e-05,0.01171854449928138,2.129509672082464e-08,0.0001868628839583367,9.974410678703915e-07,2.454363258538229e-09,0.0001465865566880652,4.853191362869064e-07,1.608058591092371e-09,0.0001375490481664844,4.083434023038987e-07,1.454148514858252e-09,0.0001367537308135521,4.04734454475129e-07,1.278889145453969e-09,0.0001355898922354876,3.80427118350022e-07,1.317707859715173e-09,0.0001365306098891504,3.850312102569876e-07,1.004037203208728e-09,0.0001381384644898996,3.976790650096672e-07
12,2.85,12422,19,1.125,0.2945500175015101,-0.5682646852714738,3.091976971266488e-05,0.01136131433319904,2.144768720962308e-08,0.0001721733237125302,9.242455778454165e-07,2.24396260902216e-09,0.0001353079867027586,4.159751597817444e-07,1.282354279754186e-09,0.0001299496286191323,3.653766577796322e-07,1.026383625071201e-09,0.0001278580974904794,3.441341264567431e-07,8.543549092599522e-10,0.0001284516117928885,3.489193228469457e-07,5.006343945185904e-10,0.0001276809657865044,3.216157096098047e-07,3.761801490865778e-10,0.0001290549426518824,3.432973675656251e-07
12,2.85,12422,20,1.125,0.294143862884492,0.003314807204629945,4.486938743315393e-05,0.01209338454282008,6.836808994904509e-08,0.0002090279718594016,1.835915980646732e-06,5.372113028789348e-09,0.0001564395663454039,7.017995591536358e-07,2.230752014359968e-09,0.0001488018318762671,5.602893858080383e-07,1.675247304451618e-09,0.0001456004873597134,5.226984062485402e-07,1.925933407173214e-09,0.0001453726180217086,5.389313401468306e-07,2.345862909912023e-09,0.0001457174116532069,5.537200215633113e-07,4.524451372828164e-09,0.0001467805106125077,5.793680894166303e-07
12,2.85,12422,21,1.125,0.294205959619194,0.4814537498810505,4.106084195395036e-05,0.01160932654895614,2.961306086886058e-08,0.0001877470328203787,1.297419530342146e-06,4.280379180166285e-09,0.0001452298021152304,6.107418447115326e-07,2.098368447617805e-09,0.0001384191412619651,5.082339712146923e-07,1.864673398757264e-09,0.0001358970557474334,4.855144832058927e-07,1.655892454077015e-09,0.000134357307258452,4.661571989129905e-07,1.439446630685208e-09,0.0001341553353391527,4.602372275795942e-07,1.851750450744449e-09,0.0001351163059818954,4.72256055669542e-07
12,2.85,12422,22,1.125,0.2934247817050133,-0.2610920094773329,4.058391688159657e-05,0.01183145501851959,3.428201639822481e-08,0.0001956846153332792,1.381883860793566e-06,5.688551483358813e-09,0.0001527484383037445,6.625654097750548e-07,2.670100807497714e-09,0.0001442452543185407,5.295318972808836e-07,3.168850637747774e-09,0.0001436197673505512,5.452745675781389e-07,1.616083659597048e-09,0.0001425850681430584,4.934739771211333e-07,1.222374521323885e-09,0.0001429548463102352,4.943783286716505e-07,2.514555150804467e-09,0.0001435064880131482,5.213133434214541e-07
12,2.85,12422,23,1.125,0.2955126301940498,1.469780867342575,4.114809070107209e-05,0.01216928210153715,4.258688825875296e-08,0.0002043459546299811,1.485804615057098e-06,7.390841961899172e-09,0.0001596783978602617,7.047248253830861e-07,2.008006206345704e-09,0.0001514916053396748,5.399257938038955e-07,1.436339057593154e-09,0.0001461354043352394,4.740379718192921e-07,1.252690769474639e-09,0.000144513911413547,4.527749276237288e-07,1.441827824672374e-09,0.0001447682978018804,4.68728405876063e-07,1.203756943689296e-09,0.0001465803560361722,4.821973834960839e-07
~~~

### chain-12423.csv

SHA256: fbcd6ff9422bc5ce1aba07f12aeaa81b024f4620f0b0c71cb370164be275f0e1

~~~csv
12,2.85,12423,0,1.125,0.2931531301244451,0.4880070032083323,3.779420335375479e-05,0.01169215667427053,8.491380580321772e-08,0.0001897130436822373,1.609300421413418e-06,4.587405018792968e-09,0.0001482748691602002,5.673669918090206e-07,3.824557485036569e-09,0.0001401574108250844,5.324591903010987e-07,1.435006831667388e-09,0.0001354884455815511,4.357317800382281e-07,3.227380841342876e-09,0.0001356096372066967,4.720272975243092e-07,1.104599671332089e-09,0.0001352919172549057,4.458630377183898e-07,1.673995203047371e-09,0.0001342145563795093,4.386036093321314e-07
12,2.85,12423,1,1.125,0.2942656831783917,-0.3978207176227724,3.995916663152905e-05,0.0118974408669905,3.121408187896815e-08,0.0001928507317830832,1.301192180254195e-06,5.215978113785977e-09,0.0001517231224780575,6.181540883766588e-07,2.248880177595405e-09,0.0001469579629977081,5.245520210914584e-07,1.337178473619186e-09,0.0001433410860346192,4.699374756242394e-07,1.195752237676009e-09,0.0001421295899233861,4.682934192915935e-07,1.627372727511301e-09,0.0001422687861541708,4.799893759104601e-07,1.880720186875827e-09,0.0001434676578914871,4.921576746376345e-07
12,2.85,12423,2,1.125,0.2950434045189588,1.087390117737015,3.574480137399529e-05,0.01196290995260854,2.544007907961123e-08,0.0001940313136306378,1.121379788393887e-06,3.389745435618536e-09,0.0001525510327261089,5.439619298297888e-07,1.675485611558345e-09,0.0001455818034195584,4.458308018865588e-07,9.60405541602042e-10,0.000144390030427643,4.150042562840504e-07,1.571182221559141e-09,0.000141594171423945,4.244578577969918e-07,8.674420646679234e-10,0.0001421258126181691,4.062354380649947e-07,1.011356003097874e-09,0.0001436352428870018,4.115083879048878e-07
12,2.85,12423,3,1.125,0.2958850748663122,-0.01207792919911432,4.372411548301985e-05,0.01241080834078914,2.887584198665779e-08,0.000208637353875073,1.350652741043212e-06,4.558855987790186e-09,0.0001651363205380206,6.847451357226e-07,2.243570008114063e-09,0.0001562789225122493,5.690489704470572e-07,1.91381585600053e-09,0.0001531115966442829,5.37930551290783e-07,1.645851260496678e-09,0.0001521289078629618,5.243513415691636e-07,1.989818710649655e-09,0.0001542490892154387,5.408489483580587e-07,2.168082635528639e-09,0.0001574352308459514,5.677146268967612e-07
12,2.85,12423,4,1.125,0.2956563585025584,0.1053425913807427,3.983628693307355e-05,0.0119334561730147,3.150951526845107e-08,0.0001932731994666074,1.318382885274873e-06,6.017013670373056e-09,0.0001541011972228546,6.78932226603859e-07,1.99341465166556e-09,0.0001449064329866809,5.05275880488024e-07,1.612506317006033e-09,0.0001428745870307922,4.793403097615791e-07,2.373018225502529e-09,0.0001428041197891984,5.004314466258459e-07,1.429323647818968e-09,0.0001419721753256734,4.692635602600209e-07,1.977371757426585e-09,0.0001440832840935901,4.910508469086013e-07
12,2.85,12423,5,1.125,0.2940485341861889,-0.4040743913104632,4.158868265736535e-05,0.0118685222102601,3.432377575111686e-08,0.0001952594798071925,1.388212496767508e-06,4.299371169127252e-09,0.0001492833136615992,6.09723014670045e-07,2.164881948748932e-09,0.00014205205939443,5.069397120356582e-07,1.737717776660005e-09,0.0001402086558499351,4.768476599480351e-07,1.731105945702499e-09,0.0001402348969607226,4.862191974240324e-07,1.464949590965567e-09,0.0001390467485352673,4.552303192749632e-07,1.431439361366659e-09,0.0001386208470839617,4.451553024853986e-07
12,2.85,12423,6,1.125,0.2942794363733619,-0.2895234675226256,4.255290309080753e-05,0.01210455298144659,2.916437706200046e-08,0.0001998654834267438,1.340203349647315e-06,5.877776786858816e-09,0.00015786445524914,6.935523723123113e-07,2.648438348222859e-09,0.000149074518077296,5.63983059385071e-07,1.69789580982482e-09,0.0001456271753193912,4.94965162000623e-07,1.105841055025029e-09,0.0001456346773111546,4.80081783365252e-07,1.70589275257038e-09,0.0001457328544103308,4.995621687026469e-07,1.195564180145229e-09,0.0001450418371972487,4.883942615306177e-07
12,2.85,12423,7,1.125,0.2948973243615213,0.1736425133098097,4.15108561212147e-05,0.01182512039133079,3.635011713931846e-08,0.0001952044362520506,1.464739511488353e-06,7.46246031790163e-09,0.0001505771944951188,6.985293616479135e-07,3.852984448675176e-09,0.0001446065383791428,5.897546498112089e-07,2.626959908069664e-09,0.0001405579332600527,5.196216702543728e-07,1.595741442297049e-09,0.0001393598392158787,4.903888112814227e-07,1.6653735956686e-09,0.0001406328176373805,4.901951683279742e-07,1.628929283498069e-09,0.0001384084063592804,4.725756103804874e-07
12,2.85,12423,8,1.125,0.2941524134113772,0.05031918335605935,3.431154232026291e-05,0.0112099759403641,1.861807113625038e-08,0.0001713629970015329,9.648048525374065e-07,3.246125924831766e-09,0.0001336494393805821,4.944083908656382e-07,1.503727176073533e-09,0.0001283816617498397,4.146424757515714e-07,1.082181896086204e-09,0.0001256104830809802,3.860047332137635e-07,1.01477787996139e-09,0.0001246776083132641,3.735038481063559e-07,1.16066070604582e-09,0.0001256733949908549,3.871752041883547e-07,1.099712271474509e-09,0.000125192588686652,3.745729622823196e-07
12,2.85,12423,9,1.125,0.2949447913153658,0.3079372918348643,3.711700881972141e-05,0.01212953150831791,2.046913711968712e-08,0.0001976264642398542,1.065101550972059e-06,2.6261693928295e-09,0.000155417272590154,5.342808591285785e-07,1.228641193687741e-09,0.0001486687390195109,4.511470968040488e-07,1.269357626030713e-09,0.0001476875030095951,4.50717497730115e-07,1.193442914429938e-09,0.0001482552539934738,4.361395379319223e-07,1.242171005398842e-09,0.0001474838589460972,4.52735596803344e-07,1.781575203115423e-09,0.0001454747150842265,4.563729305650424e-07
12,2.85,12423,10,1.125,0.2954915055917271,-0.9493893052444838,3.459275332301886e-05,0.01151284077987672,2.307466699484788e-08,0.0001795541817870184,1.050659592949252e-06,2.579644406348876e-09,0.0001406218444742396,4.938056011371321e-07,8.575331338390197e-10,0.000132982437294948,3.958687234996638e-07,1.531764768610452e-09,0.000132702689335472,4.063627173756083e-07,1.473586483419834e-09,0.0001325369898590048,4.028509808441183e-07,1.388477145590897e-09,0.00013211154012236,4.056074672849056e-07,1.013227616494225e-09,0.0001318864603546922,3.948641281276707e-07
12,2.85,12423,11,1.125,0.2924857830903175,-0.3801336742792267,3.331099160841798e-05,0.0111401639201801,2.180324819055104e-08,0.0001705659846886169,1.010986976759903e-06,3.817354849394305e-09,0.000133174653473588,4.942877186768752e-07,1.832874493639505e-09,0.0001260374893416236,4.015542022548504e-07,9.529337765915831e-10,0.0001234519559202974,3.582616003917004e-07,1.054978714378238e-09,0.0001255878581296107,3.771434234260769e-07,7.224236603905471e-10,0.0001242940194058919,3.60297690476747e-07,9.234503275479168e-10,0.0001249350768523942,3.729157631514462e-07
12,2.85,12423,12,1.125,0.2935526241671422,-0.005161332182690387,3.969302678415812e-05,0.01190991924796461,2.759829043355181e-08,0.0001929263712913112,1.255834301863773e-06,2.875707404999983e-09,0.0001508348909381176,5.743469713693207e-07,1.85960313865675e-09,0.0001432461405423753,4.95041748078686e-07,1.34013939595813e-09,0.0001419005526815224,4.611883608754761e-07,1.043889013269302e-09,0.000139074091951314,4.384359661410455e-07,1.402015377277486e-09,0.0001402451785303821,4.524429278848484e-07,1.643763686264192e-09,0.000140080165594701,4.464374888625059e-07
12,2.85,12423,13,1.125,0.2949174168862673,-0.04328301943458489,3.706718112521176e-05,0.01136640798549965,2.29835126020372e-08,0.0001780161376458127,1.123972214380293e-06,3.430365340918056e-09,0.0001376434053753338,5.300448962717914e-07,1.697456008230732e-09,0.0001306682258617288,4.423403415716724e-07,1.781356982741044e-09,0.0001304597154718239,4.429761240294427e-07,1.466878359243137e-09,0.0001307034626348477,4.380798985215172e-07,1.802080413933934e-09,0.0001307797991755908,4.523068315722718e-07,1.376529373148812e-09,0.0001289466226973616,4.273419511919038e-07
12,2.85,12423,14,1.125,0.2939000087116926,0.06926950340913283,5.020301902270859e-05,0.01250380772283364,4.622754349002248e-08,0.0002201423496094473,1.791477672895705e-06,5.413093057998356e-09,0.0001651172138884099,7.595192835067291e-07,3.286642688777831e-09,0.0001589215060598244,6.647552507236061e-07,2.767846429674239e-09,0.0001573782981321188,6.41633542267595e-07,2.727942616437473e-09,0.0001573430873932122,6.43083858892479e-07,2.455173966771501e-09,0.000156065985501375,6.167798118186675e-07,4.811630035827959e-09,0.0001609171882752523,7.279181403318786e-07
12,2.85,12423,15,1.125,0.2932673320024422,0.2195984862313319,2.979741646050875e-05,0.01124350845709866,1.924726769927224e-08,0.000171295639917476,8.805269861096766e-07,2.737570694694991e-09,0.000135633560215089,4.381168978905983e-07,1.47892139284039e-09,0.0001300320777735237,3.755069106959846e-07,8.532225595296573e-10,0.0001258201259328854,3.401001319624533e-07,9.114156812896822e-10,0.0001247130674036766,3.204031560859656e-07,1.149951648750959e-09,0.000126696330020892,3.472719029261964e-07,1.35597294433816e-09,0.0001260409978434965,3.406155120680473e-07
12,2.85,12423,16,1.125,0.2932823971666484,0.06251267931991375,3.414348278355268e-05,0.01171094569918874,2.395564781160811e-08,0.0001891623093156785,1.062090792010699e-06,2.760756135373559e-09,0.0001454754484266216,4.974542355302895e-07,8.801758826421414e-10,0.0001389442474095259,4.084706139004774e-07,1.076212807181007e-09,0.000134749232194027,3.778207645533723e-07,1.044778028156521e-09,0.0001363765170146322,3.816586720219769e-07,7.39219426999167e-10,0.0001318621051797616,3.518477199471089e-07,1.05259848132816e-09,0.0001358119209140624,3.982088815590131e-07
12,2.85,12423,17,1.125,0.2931424260556983,0.3252073609206051,3.958257932920322e-05,0.01176813300567833,2.572443919146821e-08,0.0001890661115107906,1.217004784857607e-06,5.039993654678791e-09,0.0001491424512677282,6.246710686191718e-07,1.912989813353591e-09,0.0001412806815139679,4.956368491915168e-07,1.548370969837758e-09,0.0001391188725809215,4.635152902379946e-07,1.985583172139747e-09,0.0001382350846449564,4.714936067421533e-07,2.305173057343704e-09,0.0001386883041392866,4.843782571050129e-07,1.725181134662541e-09,0.0001376180258300249,4.552850644851811e-07
12,2.85,12423,18,1.125,0.2941103821284764,0.1554977754387286,3.682964168190351e-05,0.01222795174119103,3.396689774782482e-08,0.0002026165745809817,1.25650254904538e-06,3.00254590608643e-09,0.000159150625165545,5.461240142970221e-07,1.032466452997426e-09,0.000150296688459864,4.427976293536502e-07,1.107046917682953e-09,0.0001486026940879355,4.444397997182966e-07,1.350308717492714e-09,0.0001490327894317918,4.610952255580774e-07,9.503540292820135e-10,0.0001462166807822131,4.295921860466057e-07,1.675650058673524e-09,0.0001462851206324471,4.318054433770986e-07
12,2.85,12423,19,1.125,0.2947344699102458,0.3059423817046072,3.816307367746319e-05,0.01176067180135013,2.84593021068067e-08,0.0001883343757225369,1.201675313553817e-06,3.769915724996574e-09,0.0001479807684999481,5.720676530733973e-07,2.720807880278167e-09,0.0001406835581198011,5.027977272171113e-07,1.74820876292452e-09,0.0001395340261003271,4.631731084497809e-07,1.671497699929239e-09,0.0001376350759015333,4.52916024337249e-07,1.031040927963578e-09,0.0001367918114464054,4.187009266485967e-07,1.375131225798664e-09,0.0001369465432247218,4.210680420964007e-07
12,2.85,12423,20,1.125,0.2939265265963499,0.183634065734648,3.412028733255497e-05,0.01160563846208781,1.755096563893193e-08,0.0001801845152898867,9.422884357181468e-07,2.220301082562457e-09,0.0001439552473338844,4.82543953672647e-07,1.197089358735762e-09,0.0001358612436511965,4.034888140220981e-07,1.048164487024521e-09,0.000134690272867906,3.841926752301433e-07,1.328434565743033e-09,0.0001341770002524856,4.047573281406891e-07,1.334388822891259e-09,0.0001352576920783205,4.086756740212475e-07,1.257708606466843e-09,0.000133933058164286,3.814250784795329e-07
12,2.85,12423,21,1.125,0.2954533043111002,-0.805785101936178,2.926008832203821e-05,0.01120442534478104,1.857263475205203e-08,0.0001699056913748581,8.770160052094482e-07,2.538494263123836e-09,0.000134276728689128,4.280628542490396e-07,1.031247089704322e-09,0.0001269861362774057,3.521358189775763e-07,5.848861032677797e-10,0.0001267305756213167,3.357228172174937e-07,4.634342689370515e-10,0.0001255881279650314,3.242158529753703e-07,8.006665187785825e-10,0.0001267630800322081,3.354693270120435e-07,8.932115657430568e-10,0.0001269716450741929,3.383627543326737e-07
12,2.85,12423,22,1.125,0.2946002875017847,0.2295518549833531,3.083544003263841e-05,0.01144450953330339,1.820141957572647e-08,0.0001747176664556479,9.024375511988024e-07,1.92726825839964e-09,0.00013747853872533,4.209571424202752e-07,8.581540005363252e-10,0.0001312360995931152,3.529159174474038e-07,8.754656146336851e-10,0.0001307900422223253,3.535167431010296e-07,6.10322114390923e-10,0.000130132986118677,3.378152500756459e-07,5.238975647989129e-10,0.000130752184567494,3.407298060916058e-07,4.598120382481598e-10,0.000128663836638083,3.218113957469535e-07
12,2.85,12423,23,1.125,0.2937528883095119,-0.5109195502192819,3.162723177596358e-05,0.01152262577472934,2.032956031486677e-08,0.0001778611893217586,9.625521355214617e-07,2.628623005295168e-09,0.0001401876882586595,4.613219996672164e-07,1.203316053522833e-09,0.0001341268400628857,3.778609445457385e-07,7.955346268525284e-10,0.0001329503299982283,3.659074833458582e-07,8.648461664349181e-10,0.0001340122762311259,3.792567172390894e-07,1.085117878632347e-09,0.0001333310495317582,3.679995546473343e-07,1.050816801793035e-09,0.0001391535680198541,4.18613014800131e-07
~~~
