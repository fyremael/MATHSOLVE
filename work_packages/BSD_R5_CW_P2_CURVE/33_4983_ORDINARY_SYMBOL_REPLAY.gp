\\ Exact Neron-normalized modular symbol replay, GP 2.13.3.
need(c,msg)=if(!c,error(msg));
main()={
my(E=ellinit([1,0,0,-2,-159]),M,s,q,prev,alpha=1,B=2^16,v,P,der,D=-263);
need(ellglobalred(E)[1]==4983&&ellap(E,2)==-1,"conductor/ordinary");
need(#ellisomat(E)[1]==1&&elltors(E)[1]==1,"unique rational isogeny class; torsion");
need(isprime(-D)&&D%8==1&&vector(4,j,kronecker(D,[2,3,11,151][j]))==[1,1,1,1],"Heegner split");
[M,s]=msfromell(E,-1);
need(sum(a=1,-D-1,kronecker(D,a)*mseval(M,s,[oo,a/(-D)]))==16,"normalized twist16");
print("PASS exact negative symbol twist central value16");
for(j=2,16,if((alpha^2+alpha+2)%2^j,alpha+=2^(j-1)));
need((alpha^2+alpha+2)%B==0&&alpha%2==1,"unit root");
alpha=Mod(alpha,B);
[M,s]=msfromell(E,1);
need(mseval(M,s,[oo,0])==0,"augmentation");
prev=[2*mseval(M,s,[oo,1/2])];
for(n=2,6,
 q=vector(2^(n-2),i,2*mseval(M,s,[oo,lift(Mod(5,2^n)^(i-1))/2^n]));
 need(vecprod(vector(#q,i,denominator(q[i])==1)),"half integrality");
 v=vector(#q,i,alpha^-n*(q[i]-alpha^-1*prev[(i-1)%#prev+1]));
 P=sum(i=1,#q,Mod(lift(v[i])%2,2)*(1+x)^(i-1));
 der=sum(i=1,#q,(i-1)*v[i]);
 need(sum(i=1,#q,v[i])==0,"augmentation compatibility");
 if(n==5,need(P==Mod(1,2)*(x^4+x^5+x^7),"analytic lambda4"));
 if(n==6,need(lift(der)%16==8,"leading valuation3"));
 print("n=",n," leading residue=",lift(der)%2^(n-2)," mod2 polynomial=",P);
 prev=q;
);
print("PASS primitive ordinary analytic mu0 lambda4 leading valuation3");
print("CERTIFICATE_COMPLETE");
};
iferr(main(),E,print("ERROR ",E);quit(1));quit(0);
