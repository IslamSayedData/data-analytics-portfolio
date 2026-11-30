import pandas as pd, numpy as np, re
from common import *
r=pd.read_pickle('retail.pkl'); F={}; log=[]
n0=len(r); log.append(('Raw rows',n0))
dup=r.duplicated().sum(); r=r.drop_duplicates(); log.append(('Exact duplicate rows removed',int(dup)))
r['inv']=r.InvoiceNo.astype(str); r['cancel']=r.inv.str.startswith('C')
canc=r[r.cancel].copy()
r=r[~r.cancel]; log.append(('Cancellation invoices (start with C) set aside for returns analysis',len(canc)))
nonprod=~r.StockCode.astype(str).str.match(r'^\d{5}')
log.append(('Non-product lines removed (postage, fees, manual, samples, gift vouchers, bank charges)',int(nonprod.sum())))
r=r[~nonprod]
bad=(r.Quantity<=0)|(r.UnitPrice<=0); log.append(('Zero/negative quantity or price lines removed (stock adjustments, write-offs)',int(bad.sum()))); r=r[~bad]
r['rev']=r.Quantity*r.UnitPrice
log.append(('Clean sales lines kept',len(r)))
nocust=r.CustomerID.isna().sum(); log.append(('...of which have no CustomerID (kept for revenue, excluded from customer analysis)',int(nocust)))
F['log']=log; F['clean_rows']=len(r); F['raw_rows']=n0
F['revenue']=float(r.rev.sum()); F['invoices']=int(r.inv.nunique()); F['customers']=int(r.CustomerID.nunique()); F['countries']=int(r.Country.nunique())
F['nocust_rev_share']=float(r[r.CustomerID.isna()].rev.sum()/r.rev.sum())
r['month']=r.InvoiceDate.dt.to_period('M')
m=r.groupby('month').rev.sum()
F['monthly']={str(k):float(v) for k,v in m.items()}
fig,ax=plt.subplots(figsize=(8,4)); cols=[BLUE]*len(m); cols[-1]=GREY
ax.bar([str(x) for x in m.index],m.values/1e3,color=cols); ax.set_ylabel('Revenue (GBP thousands)'); ax.set_title('Monthly revenue (Dec 2011 is a partial month, ends 9 Dec)')
plt.xticks(rotation=60,fontsize=9); save(fig,'rt_monthly')
full=m.iloc[:-1]; F['nov_rev']=float(m['2011-11']); F['avg_other']=float(m['2011-01':'2011-08'].mean())
F['uk_share']=float(r[r.Country=='United Kingdom'].rev.sum()/r.rev.sum())
ctry=r[r.Country!='United Kingdom'].groupby('Country').rev.sum().sort_values(ascending=False)
F['top_nonuk']=[(k,float(v)) for k,v in ctry.head(5).items()]
prod=r.groupby('Description').rev.sum().sort_values(ascending=False); F['top_products']=[(k,float(v)) for k,v in prod.head(5).items()]
# returns
c=canc[canc.StockCode.astype(str).str.match(r'^\d{5}')]; c=c[c.UnitPrice>0]
F['return_value']=float((c.Quantity*c.UnitPrice).abs().sum()); F['return_rate']=F['return_value']/F['revenue']
# customers/RFM
cu=r.dropna(subset=['CustomerID']); snap=cu.InvoiceDate.max()+pd.Timedelta(days=1)
g=cu.groupby('CustomerID').agg(recency=('InvoiceDate',lambda s:(snap-s.max()).days),frequency=('inv','nunique'),monetary=('rev','sum'))
g['R']=pd.qcut(g.recency.rank(method='first'),5,labels=[5,4,3,2,1]).astype(int)
g['F']=pd.qcut(g.frequency.rank(method='first'),5,labels=[1,2,3,4,5]).astype(int)
g['M']=pd.qcut(g.monetary.rank(method='first'),5,labels=[1,2,3,4,5]).astype(int)
def seg(x):
    if x.R>=4 and x.F>=4: return 'Champions'
    if x.R>=3 and x.F>=3: return 'Loyal'
    if x.R>=4 and x.F<=2: return 'New / recent'
    if x.R<=2 and x.F>=3: return 'At risk'
    if x.R<=2 and x.F<=2: return 'Lost / low value'
    return 'Needs attention'
g['segment']=g.apply(seg,axis=1)
sg=g.groupby('segment').agg(customers=('monetary','size'),revenue=('monetary','sum')); sg['rev_share']=sg.revenue/sg.revenue.sum(); sg['cust_share']=sg.customers/sg.customers.sum()
sg=sg.sort_values('revenue',ascending=False); F['segments']=sg.reset_index().to_dict('records')
g=g.sort_values('monetary',ascending=False); cs=g.monetary.cumsum()/g.monetary.sum()
F['top20_share']=float(cs.iloc[int(len(g)*0.2)-1]); F['top1pct_share']=float(cs.iloc[int(len(g)*0.01)-1])
F['one_time_share']=float((g.frequency==1).mean()); F['median_orders']=float(g.frequency.median())
fig,ax=plt.subplots(figsize=(8,4)); s=sg.sort_values('revenue')
ax.barh(s.index,s.revenue/1e3,color=BLUE); ax.set_xlabel('Revenue (GBP thousands)'); ax.set_title('Revenue by RFM customer segment')
for i,(v,cn) in enumerate(zip(s.revenue/1e3,s.customers)): ax.text(v,i,f'  {cn:,} customers',va='center',fontsize=9)
ax.set_xlim(0,s.revenue.max()/1e3*1.3); save(fig,'rt_segments')
# cohort retention
cu=cu.copy(); cu['cm']=cu.InvoiceDate.dt.to_period('M'); first=cu.groupby('CustomerID').cm.min(); cu['coh']=cu.CustomerID.map(first)
cu['age']=(cu.cm-cu.coh).apply(lambda x:x.n)
ct=cu.groupby(['coh','age']).CustomerID.nunique().unstack(); ret=ct.div(ct[0],axis=0)
ret=ret.iloc[:-1]  # drop partial last cohort
fig,ax=plt.subplots(figsize=(8,4.6)); im=ax.imshow(ret.iloc[:,:12].values,cmap='Blues',vmin=0,vmax=0.5,aspect='auto')
ax.set_yticks(range(len(ret))); ax.set_yticklabels([str(x) for x in ret.index],fontsize=8); ax.set_xlabel('Months since first purchase'); ax.set_title('Monthly customer retention by first-purchase cohort')
plt.colorbar(im,ax=ax,format='%.0f%%'.replace('%.0f%%','%.1f')); save(fig,'rt_cohort')
F['ret_m1']=float(ret[1].mean()); F['ret_m3']=float(ret[3].dropna().mean()); F['ret_m6']=float(ret[6].dropna().mean())
F['dec10_cohort_size']=int(ct.loc[pd.Period('2010-12'),0]); F['dec10_m11']=float(ret.loc[pd.Period('2010-12'),11])
dump('p1',F)
g.to_csv('out/p1_customer_rfm.csv'); m.rename('revenue_gbp').to_csv('out/p1_monthly_revenue.csv'); sg.to_csv('out/p1_segments.csv')
pd.DataFrame(log,columns=['step','rows']).to_csv('out/p1_cleaning_log.csv',index=False)
