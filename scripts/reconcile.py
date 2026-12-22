"""Build a long ledger from the two unedited extracts. Run from the project root."""
import csv, hashlib, itertools
from decimal import Decimal as D
from pathlib import Path
def load(name,sha,sep=','):
    path=Path('data',name)
    assert hashlib.sha256(path.read_bytes()).hexdigest()==sha
    return {row[0]:row for row in list(csv.reader(path.open(),delimiter=sep))[1:]}
a=load('alpha.csv','b4446b725020e558da825f3c010f4bf8c54ba13af6fe381569132cf6b55c3640')
b=load('extraction_B.tsv','e7203b6cd13d6308ead4b7b1f8279df8303167a5eeab3a7136ee16b4079a6c56','\t')
assert (len(a),len(b))==(198,191)
def save(p,head,rows):
    with open(p,'w') as f:
        w=csv.writer(f,lineterminator='\n')
        w.writerow(head.split())
        w.writerows(rows)
data=[]; edges=[]; means=[]
maps=['C4','C8','C12','C16','M16']
def record(alpha,beta,task,where,measure,unit,value,relation='=',method='text',direction='level'):
    source=b[beta]
    lo=hi=''
    if relation=='=' and '.' in value and value.replace('-','').replace('.','').isdigit():
        d=D(value); h=D(5).scaleb(d.as_tuple().exponent-1); lo=d-h; hi=d+h
    data.append([f'G{len(data)+1:03}',alpha,beta,'10.1121/10.0013428','PMC journal PDF',source[3],source[1],source[2],source[4],source[5],task,where,direction,measure,unit,relation,value,lo,hi,method,'display only','collated',source[14]])
for j,task in enumerate(['CNC','BabyBio']):
    pre='B'+task[0]
    first=88+16*j
    table=[]
    for i,m in enumerate(maps+['M8','M16']):
        beta=pre+('M'+str(i+1) if i<5 else 'P'+str(i-4))
        k=first+2*i if i<5 else 126+j*9+2*(i-5)
        pair=b[beta][10].split(' | ')
        assert pair==[a['A%03d'%q][11] for q in [k,k+1]]
        means.append([task,m,'main' if i<5 else 'paired',*pair,beta])
        for v,u,n in zip(pair,['percent','RAU'],[k,k+1]):
            record('A%03d'%n,beta,task,m,'mean',u,v)
        table.append(list(map(D,pair)))
    for z,values,arow in [('F',[['77.41','2.1','18.4','0.89','0.0001'],['112.8','1.7','15.4','0.93','0.0001']][j],first+10),
                         ('T',[['2.4','9','0.039','0.68'],['1.62','9','0.141','0.25']][j],130+9*j),
                         ('R',[['-0.30','0.43'],['-0.58','0.10']][j],173+j)]:
        fields={'F':['F','df1','df2','eta_p2','p'],'T':['t','df','p','d'],'R':['r','p']}[z]
        for field,v in zip(fields,values):
            assert v in b[pre+z][12].replace('−','-')
            record(f'A{arow:03d}',pre+z,task,{'F':'five maps','T':'M8:M16','R':'distance and maxima benefit'}[z],field,'dimensionless',v,'<' if field=='p' and z=='F' else '=',direction={'F':'omnibus','T':'second minus first','R':'association'}[z])
    for i in range(4):
        alpha='A%03d'%(69+j*10+i);beta=pre+'S'+str(i+1)
        symbol=b[beta][12]
        assert symbol==a[alpha][11]
        record(alpha,beta,task,maps[i]+':'+maps[i+1],'bracket','RAU test',symbol,'label','printed symbol','two-sided assumed')
        beta=pre+'I'+str(i+1);alpha='A'+str(122+9*j+i)
        assert b[beta][10]==a[alpha][11]
        record(alpha,beta,task,'C8:'+['C12','C16','M8','M16'][i],'above line','children',b[beta][10],direction='improved')
    for i,k in list(itertools.combinations(range(5),2))+[(5,6)]:
        u,v=(maps+['M8','M16'])[i],(maps+['M8','M16'])[k]
        if i==5:
            beta=pre+'T'; stat=['=0.039','=0.141'][j]; provenance='separate t'
        elif i<2:
            beta=pre+'G'+str(4+4*i);stat=b[beta][12].replace('p ','').replace(' ','');provenance='group bound'
        elif k==4 and not j:
            beta=pre+'A'+u[1:];stat=b[beta][12].replace('p ','').replace(' ','');provenance='named'
        else:
            beta=pre+'N'; stat='NS';provenance='explicit residual'
        if i!=5:
            aid={'G4':99+16*j,'G8':100+16*j,'A12':101,'A16':102,'N':103+14*j}[beta[2:]]
            record('A%03d'%aid,beta,task,u+':'+v,'post hoc p','RAU test',stat[1:] if stat!='NS' else stat,stat[0] if stat!='NS' else 'decision',provenance,'two-sided assumed')
        if i==0 and k==1:
            second=pre+'G8'
            other=b[second][12].replace('p ','').replace(' ','')
            record('A%03d'%(100+16*j),second,task,u+':'+v,'post hoc p','RAU test',other[1:],'<',provenance,'two-sided assumed')
            if j: stat=other
            beta+='+'+second
            provenance='tighter of two group bounds'
        bracket=b[pre+'S'+str(k)][12] if i<4 and k==i+1 else '.'
        disc='yes' if i==1 or (k==4 and i in [2,3]) else '.'
        later=[{'C8:C12':'yes','C8:C16':'no','C12:C16':'no gain','C12:M16':'yes','C16:M16':'yes','M8:M16':'yes'},
               {'C4:C8':'yes','C8:C12':'no gain','C8:C16':'no','C8:M16':'no gain','M8:M16':'no'}][j].get(u+':'+v,'.')
        summary='plateau' if i==2 and k==3 else 'yes' if i==5 and not j else '.'
        edges.append([task,u,v,*[table[k][q]-table[i][q] for q in (0,1)],stat,provenance,bracket,disc,later,summary,beta])
for n in range(1,6):
    z=b['BT0'+str(n)]
    assert a['A0'+str(22+n)][11]==z[10]
    record('A0'+str(22+n),z[0],'sample','Table 1 mean row',z[9],z[11],z[10])
assert all((not row[1] or row[1] in a) and row[2] in b for row in data)
save('data/ledger.csv','id A B DOI edition page section locator object panel task map_or_pair direction variable unit relation display lower upper method uncertainty status URL',data)
save('data/means.csv','task map analysis percent RAU B',means)
save('results/contrasts.csv','task start end pp RAU results basis figure2 discussion_open later_discussion summary B',edges)
print('Two locked extracts,',len(data),'source fields,',len(edges),'contrasts')
