import pandas as pd, numpy as np
from common import *
b=pd.read_csv('bank-additional/bank-additional-full.csv',sep=';'); F={'log':[]}; L=F['log']
L.append(('Raw rows',len(b))); d=b.duplicated().sum(); b=b.drop_duplicates().reset_index(drop=True); L.append(('Exact duplicate rows removed',int(d)))
unk=int((b[['job','marital','education','default','housing','loan']]=='unknown').any(axis=1).sum()); L.append(('Rows with at least one "unknown" category (kept as its own category, not dropped)',unk))
b['never_contacted']=(b.pdays==999); L.append(('pdays=999 means "not previously contacted": converted to a flag, not treated as 999 days',int(b.never_contacted.sum())))
b['y1']=(b.y=='yes').astype(int); L.append(('Rows kept',len(b)))
F['rows']=len(b); F['rate']=float(b.y1.mean()); F['yes']=int(b.y1.sum())
def rate(col,order=None):
    t=b.groupby(col).y1.agg(['mean','size']); return t if order is None else t.loc[order]
mo=['mar','apr','may','jun','jul','aug','sep','oct','nov','dec']; tm=rate('month',mo); F['month']={k:[float(v['mean']),int(v['size'])] for k,v in tm.iterrows()}
fig,ax=plt.subplots(figsize=(8,4)); ax.bar(tm.index,tm['mean']*100,color=BLUE)
for i,(v,s) in enumerate(zip(tm['mean']*100,tm['size'])): ax.text(i,v+0.8,f'n={s:,}',ha='center',fontsize=7)
ax.axhline(F['rate']*100,color=ORANGE,ls='--'); ax.set_ylabel('Subscription rate (%)'); ax.set_title('Subscription rate by contact month (dashed = overall)'); save(fig,'bk_month')
tp=rate('poutcome'); F['poutcome']={k:[float(v['mean']),int(v['size'])] for k,v in tp.iterrows()}
tj=rate('job').sort_values('mean'); F['job']={k:[float(v['mean']),int(v['size'])] for k,v in tj.iterrows()}
fig,ax=plt.subplots(figsize=(8,4.4)); ax.barh(tj.index,tj['mean']*100,color=BLUE); ax.axvline(F['rate']*100,color=ORANGE,ls='--'); ax.set_xlabel('Subscription rate (%)'); ax.set_title('Subscription rate by job'); save(fig,'bk_job')
b['calls']=b.campaign.clip(upper=10); tc=b.groupby('calls').y1.agg(['mean','size']); F['calls']={int(k):[float(v['mean']),int(v['size'])] for k,v in tc.iterrows()}
b['eur']=pd.cut(b.euribor3m,[0,1,2,4,6],labels=['<1%','1-2%','2-4%','>4%']); te=b.groupby('eur',observed=True).y1.agg(['mean','size']); F['eur']={k:[float(v['mean']),int(v['size'])] for k,v in te.iterrows()}
tcon=rate('contact'); F['contact']={k:[float(v['mean']),int(v['size'])] for k,v in tcon.iterrows()}
# duration leakage
q=b.groupby(pd.qcut(b.duration,5,duplicates='drop'),observed=True).y1.mean(); F['dur_q_first']=float(q.iloc[0]); F['dur_q_last']=float(q.iloc[-1])
# logistic regression, numpy, time ordered split, NO duration
feat=['age','job','marital','education','default','housing','loan','contact','month','day_of_week','campaign','previous','poutcome','never_contacted']
X=b[feat].copy(); X['age']=(X.age-X.age.mean())/X.age.std(); X['campaign']=np.log1p(X.campaign); X['previous']=np.minimum(X.previous,3)
X['never_contacted']=X.never_contacted.astype(int); X=pd.get_dummies(X,drop_first=True).astype(float); mu=X.mean(); sd=X.std().replace(0,1); X=(X-mu)/sd
X.insert(0,'b',1.0); A=X.values; y=b.y1.values
cut=int(len(b)*0.7); tr,te_=slice(0,cut),slice(cut,None)
w=np.zeros(A.shape[1])
for it in range(25):
    p=1/(1+np.exp(-A[tr]@w)); Wt=p*(1-p); H=(A[tr].T*Wt)@A[tr]+np.eye(A.shape[1])*1.0; g=A[tr].T@(y[tr]-p)-1.0*w; w+=np.linalg.solve(H,g)
s=A[te_]@w; yt=y[te_]
def auc(s,y):
    from scipy.stats import rankdata
    rk=rankdata(s); n1=y.sum(); n0=len(y)-n1; return (rk[y==1].sum()-n1*(n1+1)/2)/(n1*n0)
F['auc']=float(auc(s,yt)); F['test_rows']=int(len(yt)); F['test_rate']=float(yt.mean())
order=np.argsort(-s); k=len(yt)//10; top=yt[order[:k]]; F['top_decile_rate']=float(top.mean()); F['top_decile_lift']=float(top.mean()/yt.mean())
dec=[float(yt[order[i*k:(i+1)*k]].mean()) for i in range(10)]; F['deciles']=dec
cum=np.cumsum(yt[order])/yt.sum(); F['top30_capture']=float(cum[int(len(yt)*0.3)-1]); F['top10_capture']=float(cum[k-1])
fig,ax=plt.subplots(figsize=(8,4)); ax.bar(range(1,11),np.array(dec)*100,color=BLUE); ax.axhline(yt.mean()*100,color=ORANGE,ls='--'); ax.set_xlabel('Score decile on later, unseen calls (1 = highest predicted)'); ax.set_ylabel('Actual subscription rate (%)'); ax.set_title('Logistic model, tested on the last 30% of calls'); save(fig,'bk_deciles')
dump('p2',F)
b.drop(columns=['calls','eur']).to_csv('out/p2_bank_clean.csv.gz',index=False,compression='gzip')
pd.DataFrame(L,columns=['step','rows']).to_csv('out/p2_cleaning_log.csv',index=False)
