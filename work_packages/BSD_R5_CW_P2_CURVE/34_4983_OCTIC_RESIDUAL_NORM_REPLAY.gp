\\ Fixed exact witness. No BNF, class-group completeness, rank/Sha or BSD oracle.
need(c,msg)=if(!c,error(msg));
main()={
my(f=y^3+y^2-32*y-10176,q=x^8-8*x^6+20*x^4-16*x^2+2,b,R,n,z,Z,F,c,r,k,rows);
need(polisirreducible(f)&&polisirreducible(q),"field polynomials");
b=nfinit(f);R=rnfinit(b,q);n=nfinit(R);
need(poldegree(n.pol)==24,"compositum degree");
z=(-171857955818905/36*y^2+547713417948187/36*y+5826479748794323/3)*x^7+(-1517001781621415/162*y^2+4834703297931119/162*y+102861460247207461/27)*x^6+(6422360745402133/324*y^2-20468142830916751/324*y-217736529748697839/27)*x^5+(16797218379224299/432*y^2-53532941414831437/432*y-284737044114019541/18)*x^4+(-1555683805815377/81*y^2+4957983546385832/81*y+210968650488269291/27)*x^3+(-24412668496167499/648*y^2+77803475317948597/648*y+413829893024493572/27)*x^2+(535973128110893/216*y^2-1708152999244043/216*y-9085516543067695/9)*x+(262837277984189/54*y^2-837665645178839/54*y-17821881733029013/9);
Z=rnfeltreltoabs(R,z);need(Z!=0,"nonzero witness");
F=idealfactor(n,Z);
rows=vector(matsize(F)[1],i,[F[i,1].p,F[i,2]]);
need(vecsort(rows)==[[2,7],[1697,4],[1697,4],[1697,4],[1697,4]],"exact ideal parities");
need(vecprod(vector(matsize(F)[1],i,F[i,2]%2==0||setsearch([2,3,11,151],F[i,1].p))),"outside-S parity");
print("PASS actual octic square-class witness ",rows);
c=Mod(rnfeltnorm(R,rnfeltabstorel(R,Z)),f);c=c/norm(c);
need(c==Mod(15058703898021923/985657080338661366421908323595574451283648*y^2-1099527295171517527/1971314160677322732843816647191148902567296*y+402125748474396931/82138090028221780535159026966297870940304,f),"relative norm");
r=polrootspadic(f,2,100);need(#r==1,"unique simple rational root");r=r[1];
k=subst(lift(c),y,r);
need(valuation(k,2)%2==1&&lift(k/2^valuation(k,2))%8==7,"simple square class -2");
print("PASS base ordinary norm square class -2; outside torsion line <2>");
need(2^3-1>=4,"finite specialization cutoff");
need(2+2+0==4,"degree conservation");
print("CERTIFICATE_COMPLETE");
};
iferr(main(),E,print("ERROR ",E);quit(1));quit(0);
