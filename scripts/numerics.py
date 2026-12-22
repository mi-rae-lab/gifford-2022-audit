"""Evaluate positive distribution tails with real shape parameters and explicit enclosures."""
from flint import arb as A, ctx
from scipy import stats
import mpmath as mp
from decimal import Decimal as D, getcontext
import csv, math, itertools
from pathlib import Path
ctx.dps=82
mp.mp.dps=64
getcontext().prec=60
def save(name,head,rows):
    with open('results/'+name+'.csv','w') as f:
        w=csv.writer(f,lineterminator='\n')
        w.writerow(head.split())
        w.writerows(rows)
def box(x):
    v=D(x); h=D(5).scaleb(v.as_tuple().exponent-1)
    return v-h,v+h
def ball(v):
    return A(str(v))
def grid(x,n=30):
    k=(x*10**n).floor().unique_fmpz()
    assert k is not None
    return D(int(k)).scaleb(-n),D(int(k)+1).scaleb(-n)
def sf(x,u,v):
    return (v/(v+u*x)).beta_lower(v/2,u/2,regularized=True)
def ttail(t): return sf(t*t,A(1),A(9))
def crit(f,target,hi):
    a,b=D(0),D(hi)
    assert f(ball(b))<target
    for _ in range(65):
        m=(a+b)/2; val=f(ball(m))
        if val>target:a=m
        else:
            assert val<target
            b=m
    assert b-a<D('1e-12') and f(ball(a))>target and f(ball(b))<target
    return a,b
def integral(x,u,v):
    # Independent quadrature of the F density, x to infinity.
    x,u,v=map(mp.mpf,map(str,[x,u,v]))
    def fun(q):
        return (u/v)**(u/2)*q**(u/2-1)/(1+u*q/v)**((u+v)/2)/mp.beta(u/2,v/2)
    return mp.quad(fun,[x,2*x,mp.inf])
def lookup(task):
    return {r['variable']:r['display'] for r in ledger if r['task']==task and r['variable'] in ('F','df1','df2','eta_p2','t','d','r')}
ledger=list(csv.DictReader(open('data/ledger.csv')))
means=list(csv.DictReader(open('data/means.csv')))
prob=[];critical=[];checks=[];effect=[];eq=[];adj=[];psd=[];model=[];trans=[]
for task in ['CNC','BabyBio']:
    d=lookup(task)
    F,u,v,t,r=map(D,(d[k] for k in ('F','df1','df2','t','r')))
    fl,fh=box(F);ul,uh=box(u);vl,vh=box(v);tl,th=box(t);rl,rh=box(-r)
    target=ball('.05')
    # Beta CDF increases with z and its second shape, decreases with first shape.
    zl=ball(vl)/(ball(vl)+ball(uh)*ball(fh))
    zh=ball(vh)/(ball(vh)+ball(ul)*ball(fl))
    frange=(zl.beta_lower(ball(vh)/2,ball(ul)/2,regularized=True), zh.beta_lower(ball(vl)/2,ball(uh)/2,regularized=True))
    for key,x,p,q,pr in [('F',F,u,v,frange),('t',t*t,1,9,(ttail(ball(th)),ttail(ball(tl)))),('r',7*r*r/(1-r*r),1,7,tuple((1-ball(y)**2).beta_lower(A(7)/2,A(1)/2,regularized=True) for y in (rh,rl)))]:
        tail=sf(ball(x),ball(p),ball(q)) if key!='r' else (1-ball(r)**2).beta_lower(A(7)/2,A(1)/2,regularized=True)
        a,b=grid(tail)
        m=integral(x,p,q)
        sp=stats.f.sf(float(x),float(p),float(q))
        assert mp.mpf(str(a))<m<mp.mpf(str(b)) and abs(float(m)-sp)<1e-13
        reported=next(row['display'] for row in ledger if row['task']==task and row['variable']=='p' and row['map_or_pair']=={'t':'M8:M16','F':'five maps','r':'distance and maxima benefit'}[key])
        lo,hi=grid(pr[0])[0],grid(pr[1])[1]
        assert (hi<D(reported) if key=='F' else lo<box(reported)[1] and hi>box(reported)[0])
        prob.append([task,key,'<'+reported if key=='F' else reported,a,b,mp.nstr(m,38),format(sp,'.15g'),lo,hi])
    critical.append([task,'F',.05,*crit(lambda x:sf(x,ball(u),ball(v)),target,32)])
    epslo=max(ul/4,vl/36); epshi=min(uh/4,vh/36)
    assert epslo<=epshi
    lower=fl*ul/(fl*ul+vh);upper=fh*uh/(fh*uh+vl)
    etalo,etahi=box(d['eta_p2'])
    checks.append([task,epslo,epshi,F*u/(F*u+v),lower,upper,fl/(fl+9),fh/(fh+9),etalo,etahi,9*etalo/(1-etalo),9*etahi/(1-etahi)])
    pairs=[D(m['RAU']) for m in means if m['task']==task and m['analysis']=='paired']
    diff=float(pairs[1]-pairs[0]); sd=diff*math.sqrt(10)/float(t); sav=diff/float(d['d'])
    rho=1-sd**2/(2*sav**2)
    assert abs(rho)<=1
    err=stats.t.ppf(.975,9)*diff/float(t)
    effect.append([task,d['d'],float(t)/math.sqrt(10),float(tl)/math.sqrt(10),float(th)/math.sqrt(10),sd,sav,rho,diff-err,diff+err,1-(1-float(ttail(ball(t))))**2])
    from scipy.optimize import brentq
    for s in [2,5,10,15,20]:
        delta=4.2 if task=='CNC' else 1.1
        se=s/math.sqrt(10); z=stats.t.ppf(.95,9); z2=stats.t.ppf(.975,9)
        ncp=brentq(lambda h: stats.nct.sf(z2,9,h)+stats.nct.cdf(-z2,9,h)-.80,0,10)
        for margin in [2,5,10]:
            pv=max(stats.t.sf((delta+margin)/se,9),stats.t.cdf((delta-margin)/se,9))
            eq.append([task,delta,s,margin,delta-z*se,delta+z*se,delta-z2*se,delta+z2*se,pv,pv<.05,z2*se,ncp*se])
    # A balanced five-level univariate F fixes the average variance across ten pair differences.
    mu=[D(m['RAU']) for m in means if m['task']==task and m['analysis']=='main']
    def variance(ms,f):
        return sum((x-y)**2 for x,y in itertools.combinations(ms,2))/f
    vv=[variance(x,y) for x in itertools.product(*map(box,mu)) for y in [fl,fh]]
    # True lower bound by minimizing each gap separately.
    vmin=sum(max(abs(x-y)-D('.1'),0)**2 for x,y in itertools.combinations(mu,2))/fh
    vmax=max(vv)
    maps=['C4','C8','C12','C16','M16']
    for i,k in itertools.combinations(range(5),2):
        g=mu[k]-mu[i]
        for df in [9,36]:
            def test(gap,var):
                raw=2*stats.t.sf(abs(float(gap))*math.sqrt(10/float(var)),df)
                return -math.expm1(10*math.log1p(-raw)) if raw<1 else 1
            model.append([task,maps[i],maps[k],df,vmin,vmax,test(g,variance(mu,F)),test(max(g-D('.1'),0),vmax),test(g+D('.1'),vmin)])
    # Equal-sized centered rows can realize these covariance matrices (rank <= 5 < 10).
    import numpy as np
    for label,sds in [('common',[10]*5),('heterogeneous',[18,12,7,9,10])]:
        mat=np.diag(np.array(sds,dtype=float)**2)
        mat*=float(variance(mu,F))/(2*np.mean(np.diag(mat)))
        assert np.linalg.eigvalsh(mat).min()>0
        for i,k in itertools.combinations(range(5),2):
            vv=mat[i,i]+mat[k,k]-2*mat[i,k]
            psd.append([task,label,maps[i],maps[k],mat[i,i],mat[k,k],mat[i,k],vv,np.linalg.eigvalsh(mat).min(),test(mu[k]-mu[i],vv)])
for m in [1,2,4,10,20]:
    alpha=1-(1-A('0.05'))**(A(1)/m)
    critical.append(['both','t9 two-sided family '+str(m),.05,*crit(ttail,alpha,32)])
    for p in ['.0001','.001','.004','.01','.011','.018','.02','.039','.05','.141']:
        z=ball(p)
        adj.append([m,p,float(1-(1-z)**m),float(1-(1-z)**(A(1)/m)),float(alpha)])
critical.append(['both','t9 two-sided',.10,*crit(ttail,A('.10'),32)])
# Under a finite-count angular transform check every integer numerator, including endpoints.
def rau(k,n):
    return A('46.47324337')*((k/(n+1)).sqrt().asin()+((k+1)/(n+1)).sqrt().asin())-23
for n in range(25,201):
    for k in range(n+1):
        assert rau(A(k),n) >= A(130)*k/n-27
        if n>=100: assert rau(A(k),n)>=A(130)*k/n-A("25.2")
for row in means:
    x=ball(row['percent'])
    for n in [20,25,50,100,138,200]:
        trans.append([row['task'],row['analysis'],row['map'],row['percent'],row['RAU'],n,float(rau(x*n/100,n)),float(rau(A(0),n)),float(rau(A(n),n))])
save('tails','task test printed grid_low grid_high density_quadrature scipy display_p_low display_p_high',prob)
save('critical','task test alpha low high',critical)
save('eta','task epsilon_low epsilon_high center free_low free_high common_low common_high report_low report_high inverse_common_F_low inverse_common_F_high',checks)
save('paired','task printed_d dz dz_low dz_high implied_change_sd equal_marginal_sd implied_r CI95low CI95high sidak2_at_display_t',effect)
save('equivalence','task pp hypothetical_paired_sd margin low90 high90 low95 high95 TOST_p pass_TOST just_significant_abs_pp MDE80_pp',eq)
save('sidak','family input adjusted_if_raw raw_if_adjusted raw_cutoff_05',adj)
save('common','task start end df variance_low variance_high adjusted adjusted_high adjusted_low',model)
save('covariance','task example start end var1 var2 cov var_difference eigen_min adjusted_df36',psd)
save('transform','task analysis map percent reported_RAU N transform_of_mean_continuous_extension endpoint0 endpoint100',trans)
print('Verified fixed tail cells and critical brackets. Checked all integer scores for N = 25 through 200.')
# Two named CNC adjusted p bins. Quantile ratio is greatest at opposite box edges.
ratios=[]
for m in (2,10):
    for nu in ['9','18.4','36']:
        def tails(t):return sf(t*t,A(1),ball(nu))
        c1=crit(tails,1-(1-ball('.0035'))**(A(1)/m),32)
        c2=crit(tails,1-(1-ball('.0185'))**(A(1)/m),32)
        upper=grid(ball(c1[1])/ball(c2[0]),18)[1]
        if m==10: assert upper<D(31)/24
        ratios.append([m,nu,*c1,*c2,upper,'31/24'])
save('ratio','family df t1_lo t1_hi t2_lo t2_hi max_ratio_upper necessary_ratio_lower',ratios)
