import os, numpy as np, pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
plt.rcParams.update({'axes.spines.top':False,'axes.spines.right':False,'axes.grid':True,'grid.color':'#e8edf3','figure.facecolor':'white'})
NAVY,GREEN,GOLD='#25466e','#3e8a76','#d9a441'
OUT='charts'; os.makedirs(OUT,exist_ok=True)
DATA='data'

df=pd.read_csv(f"{DATA}/housing.csv"); n_raw=len(df)
miss=int(df.total_bedrooms.isna().sum())
df['total_bedrooms']=df.total_bedrooms.fillna(df.total_bedrooms.median())
capped=int((df.median_house_value>=500001).sum()); df=df[df.median_house_value<500001]
df['rooms_per_hh']=df.total_rooms/df.households; df['bedrooms_ratio']=df.total_bedrooms/df.total_rooms; df['pop_per_hh']=df.population/df.households
df=df[(df.rooms_per_hh<20)&(df.pop_per_hh<20)]; n_clean=len(df)
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_squared_error, r2_score
X=pd.get_dummies(df.drop(columns='median_house_value'),columns=['ocean_proximity']); y=df.median_house_value
Xtr,Xte,ytr,yte=train_test_split(X,y,test_size=0.2,random_state=42)
# ---SNIP---
lr=LinearRegression().fit(Xtr,ytr)
rf=RandomForestRegressor(n_estimators=120,max_depth=18,n_jobs=1,random_state=42).fit(Xtr,ytr)
res={}
for name,mdl in [('Linear regression',lr),('Random forest',rf)]:
    p=mdl.predict(Xte); res[name]=(float(np.sqrt(mean_squared_error(yte,p))),float(r2_score(yte,p)))
imp=pd.Series(rf.feature_importances_,index=X.columns).sort_values(ascending=False).head(8)
# ---SNIP---
byprox=df.groupby('ocean_proximity').median_house_value.agg(['median','count']).sort_values('median',ascending=False)
fig,ax=plt.subplots(1,2,figsize=(11,4))
ax[0].barh(imp.index[::-1],imp.values[::-1],color=NAVY); ax[0].set_title('Random forest: feature importance',loc='left',fontweight='bold')
ax[1].bar(byprox.index,byprox['median'],color=GREEN); ax[1].set_title('Median house value by proximity to ocean',loc='left',fontweight='bold'); plt.setp(ax[1].get_xticklabels(),rotation=20,ha='right')
fig.tight_layout(); fig.savefig(f'{OUT}/models.png',dpi=130,bbox_inches='tight')
fig,ax=plt.subplots(figsize=(7,5)); s=df.sample(6000,random_state=1); sc=ax.scatter(s.longitude,s.latitude,c=s.median_house_value,s=6,cmap='viridis'); plt.colorbar(sc,label='Median house value (USD)'); ax.set_title('Block-group house values across California',loc='left',fontweight='bold'); ax.set_xlabel('Longitude'); ax.set_ylabel('Latitude')
fig.savefig(f'{OUT}/map.png',dpi=130,bbox_inches='tight')
