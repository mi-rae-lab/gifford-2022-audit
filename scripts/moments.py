"""Sensitivity models. Only the displayed five-map aggregates are inputs."""
from scipy import stats,optimize
import numpy as np
import itertools,csv
def read(n):return list(csv.DictReader(open(n)))
def emit(name,head,rows):
    with open('results/'+name+'.csv','w') as f:
        w=csv.writer(f,lineterminator='\n')
        w.writerow(head.split())
        w.writerows(rows)
shapes=[]; bounds=[]; matrices=[]; fit=[]
def sdrau(p,s,y,n,tol):
    k=np.arange(n+1)
    x=k*100/n
    r=46.47324337*(np.arcsin(np.sqrt(k/(n+1)))+np.arcsin(np.sqrt((k+1)/(n+1))))-23
    # Relax ten equal weights to arbitrary probabilities and widen outer product boxes.
    A=np.array([x,x**2,r]);lo=[p-.05,(p-.05)**2+.9*max(s-tol,0)**2,y-.05]
    hi=[p+.05,(p+.05)**2+.9*(s+tol)**2,y+.05]
    vals=[]
    for sign in [1,-1]:
        z=optimize.linprog(sign*(r-y)**2,np.r_[A,-A],np.r_[hi,-np.array(lo)],np.ones((1,n+1)),[1])
        if z.status==2:return ['infeasible','','']
        assert z.success
        vals.append(np.sqrt(max(0,(sign*z.fun-(.05**2 if sign==1 else 0))/.9)))
    return ['feasible',*vals]
for task,F,eps in [('CNC',77.41,.5125),('BabyBio',112.8,.428)]:
    source=[r for r in read('data/means.csv') if r['task']==task and r['analysis']=='main']
    sd=[float(r['sd_pp_est']) for r in read('data/fig2.csv') if r['task']==task]
    tol=[float(r['sd_tolerance_pp']) for r in read('data/fig2.csv') if r['task']==task]
    mu=np.array([float(r['RAU']) for r in source])
    labels=[r['map'] for r in source]
    for i,r in enumerate(source):
        for n in [20,25,50,100,138,200]:
            bounds.append([task,r['map'],n,*sdrau(float(r['percent']),sd[i],mu[i],n,tol[i])])
    # Can a covariance structure fit the complete text pattern without assuming common SE?
    # Pairwise t with df 9, ten Sidak tests. Preserve the balanced omnibus SS ratio and epsilon.
    pairs=list(itertools.combinations(range(5),2))
    H=np.eye(5)-np.ones((5,5))/5
    tr=10*sum((mu-np.mean(mu))**2)/F
    g=np.array([mu[j]-mu[i] for i,j in pairs])
    low=np.zeros(10)
    high=np.full(10,np.inf)
    def vlim(q):
        return 10*g**2/stats.t.isf(-np.expm1(np.log1p(-q)/10)/2,9)**2
    high[:4]=vlim(.00009 if task=='CNC' else .019)[:4]
    if task=='BabyBio': high[0]=vlim(.0039)[0]
    high[4:7]=vlim(.0108 if task=='CNC' else .0039)[4:7]
    low[7:]=vlim(.052)[7:]
    if task=='CNC':
        high[8:]=low[8:]=[vlim(.004)[8],vlim(.018)[9]]
    def get(x):
        B=x.reshape(5,5)
        S=B@B.T+np.eye(5)*5
        C=H@S@H
        V=np.array([S[i,i]+S[j,j]-2*S[i,j] for i,j in pairs])
        return S,np.trace(C),np.trace(C)**2/(4*np.trace(C@C)),V
    high[0]=vlim(.00009)[0]
    if task=='CNC':high[4]=vlim(.009)[4]
    minib=np.array([r[4] for r in bounds if r[0]==task and r[2]==(50 if task=="CNC" else 20)])
    maxib=np.array([r[5] for r in bounds if r[0]==task and r[2]==(50 if task=="CNC" else 20)])
    def residual(x):
        S,t,e,V=get(x)
        sigmas=np.sqrt(np.diag(S))
        return np.r_[np.minimum(sigmas-minib-.01,0)+np.maximum(sigmas-maxib+.01,0),100*(e-eps),t-tr,np.maximum(V-high,0)+np.minimum(V-low,0)]
    X=optimize.least_squares(residual,np.diag(sd).flatten(),max_nfev=1500,gtol=1e-13,ftol=1e-13,xtol=1e-13)
    S,t,e,V=get(X.x)
    assert abs(X.fun).max()<1e-6 and np.linalg.eigvalsh(S).min()>4.99
    print(task,'residual max',abs(X.fun).max(),'epsilon',e,'F',10*sum((mu-mu.mean())**2)/t)
    print('marginal SD',np.sqrt(np.diag(S)))
    eig=np.linalg.eigvalsh(S)
    for i in range(5):matrices.append([task,labels[i],*S[i,:]])
    for (i,j),vv,delta in zip(pairs,V,g):
        raw=2*stats.t.sf(delta*np.sqrt(10/vv),9)
        pv=-np.expm1(10*np.log1p(-raw)) if raw<1 else 1
        fit.append([task,labels[i],labels[j],delta,vv,pv,10*sum((mu-mu.mean())**2)/t,e,eig.min(),abs(X.fun).max(),raw])
    print([round(x[5],7) for x in fit[-10:]])
emit('moment_relaxation','task map assumed_N linear_program outer_sd_min_RAU outer_sd_max_RAU',bounds)
emit('candidate','task row C4 C8 C12 C16 M16',matrices)
emit('candidate_check','task start end RAU variance adjusted_P F epsilon min_eigen max_constraint_residual raw_P',fit)
# Discrete sensitivity. Enumerate sorted integer outcomes without saving any score vector.
def counts(k,total,cap):
    if k==0:
        if total==0:yield ()
        return
    for i in range((total+k-1)//k,min(total,cap)+1):
        for rest in counts(k-1,total-i,i):yield (i,)+rest
freq=0; matching=[]
for a in counts(10,173,20):
    q=np.array(a)
    s=np.std(5*q,ddof=1)
    if abs(s-11.56)<=1.1:
        freq+=1
        y=np.mean(46.47324337*(np.arcsin(np.sqrt(q/21))+np.arcsin(np.sqrt((q+1)/21)))-23)
        if 87.05<=y<=87.15:matching.append(y)
assert freq==265 and len(matching)==3
emit('short_denominator','map assumed_N mean_percent sd_eligible also_RAU_eligible min_eligible_RAU max_eligible_RAU',
     [['BabyBio_C16',20,86.5,freq,len(matching),min(matching),max(matching)]])
