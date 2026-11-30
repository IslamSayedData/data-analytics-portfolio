import os, numpy as np, pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
plt.rcParams.update({'axes.spines.top':False,'axes.spines.right':False,'axes.grid':True,'grid.color':'#e8edf3','figure.facecolor':'white'})
NAVY,GREEN,GOLD='#25466e','#3e8a76','#d9a441'
OUT='charts'; os.makedirs(OUT,exist_ok=True)
DATA='data'

red=pd.read_csv(f"{DATA}/winequality-red.csv",sep=';'); white=pd.read_csv(f"{DATA}/winequality-white.csv",sep=';')
red['type']='red'; white['type']='white'; df=pd.concat([red,white]); n_raw=len(df)
n_dup=int(df.duplicated().sum()); df=df.drop_duplicates()
for c in ['residual sugar','free sulfur dioxide','total sulfur dioxide']: df=df[df[c]<=df[c].quantile(0.999)]
n_clean=len(df); df['good']=(df.quality>=7).astype(int)
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import roc_auc_score, accuracy_score
X=pd.get_dummies(df.drop(columns=['quality','good']),columns=['type'],drop_first=True); y=df.good
Xtr,Xte,ytr,yte=train_test_split(X,y,test_size=0.25,random_state=3,stratify=y)
# ---SNIP---
rf=RandomForestClassifier(n_estimators=250,max_depth=14,random_state=3,n_jobs=1,class_weight='balanced').fit(Xtr,ytr)
lg=LogisticRegression(max_iter=3000,class_weight='balanced').fit((Xtr-Xtr.mean())/Xtr.std().replace(0,1),ytr)
pr=rf.predict_proba(Xte)[:,1]; pl=lg.predict_proba((Xte-Xtr.mean())/Xtr.std().replace(0,1))[:,1]
res={'Random forest':(roc_auc_score(yte,pr),accuracy_score(yte,pr>0.5)),'Logistic regression':(roc_auc_score(yte,pl),accuracy_score(yte,pl>0.5))}
# ---SNIP---
imp=pd.Series(rf.feature_importances_,index=X.columns).sort_values(ascending=False).head(8)
corr=df.drop(columns='type').corr()['quality'].drop(['quality','good']).sort_values(); dist=df.quality.value_counts().sort_index(); base=float(y.mean())
bytype=df.groupby('type').quality.mean()
fig,ax=plt.subplots(1,2,figsize=(11,4)); ax[0].bar(dist.index.astype(str),dist.values,color=NAVY); ax[0].set_title('Quality score distribution',loc='left',fontweight='bold')
ax[1].barh(corr.index,corr.values,color=[GREEN if v>0 else '#c0504d' for v in corr.values]); ax[1].set_title('Correlation with quality',loc='left',fontweight='bold'); fig.tight_layout(); fig.savefig(f'{OUT}/quality.png',dpi=130,bbox_inches='tight')
fig,ax=plt.subplots(figsize=(6,4)); ax.barh(imp.index[::-1],imp.values[::-1],color=GOLD); ax.set_title('Random forest: what separates good wines',loc='left',fontweight='bold'); fig.savefig(f'{OUT}/importance.png',dpi=130,bbox_inches='tight')
