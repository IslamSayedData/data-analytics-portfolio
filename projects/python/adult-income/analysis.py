import os, numpy as np, pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
plt.rcParams.update({'axes.spines.top':False,'axes.spines.right':False,'axes.grid':True,'grid.color':'#e8edf3','figure.facecolor':'white'})
NAVY,GREEN,GOLD='#25466e','#3e8a76','#d9a441'
OUT='charts'; os.makedirs(OUT,exist_ok=True)
DATA='data'

cols=['age','workclass','fnlwgt','education','education_num','marital_status','occupation','relationship','race','sex','capital_gain','capital_loss','hours_per_week','native_country','income']
df=pd.read_csv(f"{DATA}/adult.data",names=cols,skipinitialspace=True,na_values='?'); n_raw=len(df)
n_dup=int(df.duplicated().sum()); df=df.drop_duplicates()
n_na=int(df.isna().any(axis=1).sum()); df=df.dropna(); n_clean=len(df)
df['high_income']=(df.income=='>50K').astype(int)
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import GradientBoostingClassifier
from sklearn.metrics import roc_auc_score, accuracy_score
X=pd.get_dummies(df.drop(columns=['income','high_income','fnlwgt','education']),drop_first=True); y=df.high_income; base=float(y.mean())
Xtr,Xte,ytr,yte=train_test_split(X,y,test_size=0.25,random_state=7,stratify=y)
# ---SNIP---
lg=LogisticRegression(max_iter=2000).fit((Xtr-Xtr.mean())/Xtr.std().replace(0,1),ytr)
gb=GradientBoostingClassifier(n_estimators=150,max_depth=3,random_state=7).fit(Xtr,ytr)
pl=lg.predict_proba((Xte-Xtr.mean())/Xtr.std().replace(0,1))[:,1]; pg=gb.predict_proba(Xte)[:,1]
res={'Logistic regression':(roc_auc_score(yte,pl),accuracy_score(yte,pl>0.5)),'Gradient boosting':(roc_auc_score(yte,pg),accuracy_score(yte,pg>0.5))}
# ---SNIP---
edu=df.groupby('education').high_income.agg(['mean','count']); edu=edu[edu['count']>=300].sort_values('mean',ascending=False)
sex=df.groupby('sex').high_income.mean()*100; hrs=df.groupby(pd.cut(df.hours_per_week,[0,20,40,50,100],labels=['<=20','21-40','41-50','50+'])).high_income.mean()*100
imp=pd.Series(gb.feature_importances_,index=X.columns).sort_values(ascending=False).head(8)
fig,ax=plt.subplots(1,2,figsize=(11,4))
ax[0].barh(edu.index[::-1],edu['mean'].values[::-1]*100,color=NAVY); ax[0].set_title('Share earning over 50K by education (%)',loc='left',fontweight='bold')
ax[1].barh(imp.index[::-1],imp.values[::-1],color=GREEN); ax[1].set_title('Gradient boosting: feature importance',loc='left',fontweight='bold')
fig.tight_layout(); fig.savefig(f'{OUT}/drivers.png',dpi=130,bbox_inches='tight')
fig,ax=plt.subplots(1,2,figsize=(9,3.6)); ax[0].bar(hrs.index.astype(str),hrs.values,color=GOLD); ax[0].set_title('Over 50K by weekly hours (%)',loc='left',fontweight='bold'); ax[1].bar(sex.index,sex.values,color=NAVY); ax[1].set_title('Over 50K by sex (%)',loc='left',fontweight='bold'); fig.tight_layout(); fig.savefig(f'{OUT}/hours_sex.png',dpi=130,bbox_inches='tight')
