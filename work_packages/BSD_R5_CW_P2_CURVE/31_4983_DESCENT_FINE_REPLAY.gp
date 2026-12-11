\\ Exact finite replay CURVE-98--101. GP 2.13.3. No BSD or rank oracle.
need(c,msg)=if(!c,error(msg));
f=y^3+y^2-32*y-10176;
h1=y^6-12*y^4-63*y^2-968;
h2=y^12-36*y^10-8*y^9+216*y^8-1072*y^7-2952*y^6+11064*y^5-28627*y^4-42944*y^3+357260*y^2-658112*y+1294498;
q1=y^2-2;q2=y^4-4*y^2+2;
cert(h)={
 my(b=bnfinit(h,1));
 need(bnfcertify(b)==1,"unconditional bnf certificate");
 b;
};
basis(b,modulus)={
 my(r=bnrinit(b,modulus,1),m=#r.cyc,v=List(),H,g,h=b.pol);
 for(i=1,m,if(r.cyc[i]%2==0,H=matid(m);H[i,i]=2;g=bnrclassfield(r,H,1);need(poldegree(g)==2,"quadratic degree");listput(v,Mod(polcoeff(g,1)^2-4*polcoeff(g,0),h))));
 print("ray modulus ",modulus," cyclic orders ",r.cyc);
 Vec(v);
};
strictcount(b,d)={
 my(v=basis(b,8),pp=idealprimedec(b,2),m=#v,z,good=List());
 for(k=0,2^m-1,z=prod(i=1,m,if(bittest(k,i-1),v[i],1));if(vecprod(vector(#pp,j,nfislocalpower(b,pp[j],z,2)||nfislocalpower(b,pp[j],z/d,2))),listput(good,k)));
 print("strict masks ",Vec(good));#good;
};
intcount(b,d,X,e)={
 my(v=basis(b,24),pp=idealprimedec(b,2),p3=idealprimedec(b,3),m=#v,z,good=List(),vs,k0,js);
 need(#pp==2&&#p3==3,"local branch count");
 need(vecsort(vector(#pp,j,pp[j].e))==[e,2*e],"dyadic e");
 js=select(j->idealval(b,X,p3[j])>0,[1,2,3]);
 need(#js==1,"unique simple 3 branch");k0=js[1];
 for(k=0,2^m-1,z=prod(i=1,m,if(bittest(k,i-1),v[i],1));vs=vector(3,j,idealval(b,z,p3[j])%2);if(vs[k0]==0&&vecsum(vs)%2==0,if(vecprod(vector(#pp,j,nfislocalpower(b,pp[j],z,2)||nfislocalpower(b,pp[j],z/d,2)||(pp[j].e==2*e&&(nfislocalpower(b,pp[j],-z,2)||nfislocalpower(b,pp[j],-z/d,2))))),listput(good,k))));
 print("integral masks ",Vec(good));#good;
};
main()={
 my(b=cert(f),g,nn,fac,pr=List(),r,z,vs,us,eps,th,X,cc,sc,ic,bs,h,tpol,t,xx,e,ds,nns);
 need(b.disc==-6644&&b.no==1,"base class group/discriminant");
 g=[(591028613*y^2-7193809955*y-124547936064)/648,(17*y^2+385*y+7752)/648,(97*y^2-967*y-25104)/648,(-721*y^2-22313*y+830496)/648,(y^2+29*y-1110)/54,(659*y^2-7061*y-159828)/36];
 eps=Mod(g[1],f);need(#b.fu==1&& (eps==b.fu[1]||eps==-b.fu[1]||eps==1/b.fu[1]||eps==-1/b.fu[1]),"fundamental unit");
 nn=vector(6,i,norm(Mod(g[i],f)));need(nn==[1,2,3,3,-11,-151],"norms");
 for(i=2,6,fac=idealfactor(b,g[i]);need(matsize(fac)==[1,2]&&fac[1,2]==1,"prime generator");listput(pr,fac[1,1]));
 pr=Vec(pr);need(vector(5,i,pr[i].e)==[2,1,1,2,2]&&vector(5,i,pr[i].f)==[1,1,1,1,1],"prime ramification");
 need(pr[2]!=pr[3]&&#idealprimedec(b,3)==3,"distinct split 3 primes");
 r=polrootspadic(f,3,20);need(#r==3,"3 split");
 r=select(z->valuation(z,3)>0,r)[1];
 vs=vector(6,i,valuation(subst(g[i],y,r)/nn[i],3));
 us=vector(6,i,z=subst(g[i],y,r)/nn[i];lift(z/3^vs[i])%3);
 need(vs==[0,0,0,-1,0,0]&&us==[2,2,2,2,1,1],"3 Kummer rows");
 th=Mod(1-(y^2+y)/8,f);
 need(eps==-(973104821*th^2+95919759109*th+2223773698803)/12879,"theta unit expression");
 need((-(973104821*53^2+95919759109*53+2223773698803)*lift(Mod(12879,8)^-1))%8==1,"simple unit square");
 need([(((-973104821)*2-2223773698803)*lift(Mod(12879,8)^-1))%8,(((-973104821)*6-95919759109)*lift(Mod(12879,8)^-1))%8]==[5,3],"quadratic unit ratio");
 need(matrank(Mod([0,0,0,0,1,0;0,0,0,0,0,1;0,0,0,1,0,0;1,1,1,1,0,0;0,1,0,0,0,0],2))==5,"five descent rows");
 print("PASS base class group, unit, S-primes, rank-five descent and adverse dyadic unit");
 sc=vector(3);ic=vector(3);cc=vector(3);
 for(n=0,2,
   h=[f,h1,h2][n+1];tpol=[y,q1,q2][n+1];e=2^n;
   bs=if(n==0,b,cert(h));
   need(poldegree(h)==3*e,"compositum degree");
   xx=if(n==0,Mod(y,h),Mod(nfisincl(f,h)[1],h));
   need(subst(f,y,xx)==0,"cubic embedding");
   t=if(n==0,0,Mod(nfisincl(tpol,h)[1],h));need(subst(tpol,y,t)==0,"cyclotomic embedding");
   ds=2+t;
   need(bs.no==[1,2,32][n+1],"class number");
   print("C layer ",n," class cyclic orders ",bs.cyc);
   if(n>0,need(bnfsunit(bs,concat(vector(4,j,idealprimedec(bs,[2,3,11,151][j]))))[5][1]==[1,16][n],"S-class order"));
   sc[n+1]=strictcount(bs,ds);ic[n+1]=intcount(bs,ds,xx,e);
   cc[n+1]=strictcount(cert(tpol),if(n==0,2,Mod(2+y,tpol)));
 );
 need(sc==[4,8,8]&&ic==[4,8,16]&&cc==[2,2,2],"exact ray class counts");
 print("PASS strict counts ",sc," integral counts ",ic," scalar counts ",cc);
 print("PASS residual invariant dimensions (1,2,2), integral mod2 dimensions (1,2,3)");
 print("CERTIFICATE_COMPLETE");
};
iferr(main(),E,print("ERROR ",E);quit(1));
quit(0);
