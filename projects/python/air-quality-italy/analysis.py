import os, numpy as np, pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
plt.rcParams.update({'axes.spines.top':False,'axes.spines.right':False,'axes.grid':True,'grid.color':'#e8edf3','figure.facecolor':'white'})
NAVY,GREEN,GOLD='#25466e','#3e8a76','#d9a441'
OUT='charts'; os.makedirs(OUT,exist_ok=True)
DATA='data'

df=pd.read_csv(f"{DATA}/AirQualityUCI.csv",sep=';',decimal=',').dropna(axis=1,how='all').dropna(how='all'); n_raw=len(df)
df['dt']=pd.to_datetime(df.Date+' '+df.Time.str.replace('.',':'),format='%d/%m/%Y %H:%M:%S',errors='coerce'); df=df.dropna(subset=['dt'])
num=['CO(GT)','C6H6(GT)','NOx(GT)','NO2(GT)','T','RH','AH']
miss_pct={c:float((df[c]==-200).mean()*100) for c in num}
df[num]=df[num].replace(-200,np.nan)
df['hour']=df.dt.dt.hour; df['dow']=df.dt.dt.dayofweek; df['month']=df.dt.dt.to_period('M').astype(str)
n_clean=len(df)
# ---SNIP---
hourly=df.groupby('hour')[['CO(GT)','NO2(GT)']].mean()
wk=df.groupby('dow')['CO(GT)'].mean(); monthly=df.groupby('month')['CO(GT)'].mean()
corr=df[num].corr()['CO(GT)'].drop('CO(GT)')
# ---SNIP---
fig,ax=plt.subplots(1,2,figsize=(11,4)); ax[0].plot(hourly.index,hourly['CO(GT)'],color=NAVY,lw=2.4,label='CO (mg/m3)'); ax[0].set_title('Average CO by hour of day',loc='left',fontweight='bold'); ax[0].set_xlabel('Hour')
ax[1].bar(['Mon','Tue','Wed','Thu','Fri','Sat','Sun'],wk.values,color=GREEN); ax[1].set_title('Average CO by weekday',loc='left',fontweight='bold'); fig.tight_layout(); fig.savefig(f'{OUT}/profile.png',dpi=130,bbox_inches='tight')
fig,ax=plt.subplots(1,2,figsize=(11,3.8)); ax[0].bar(range(len(monthly)),monthly.values,color=GOLD); ax[0].set_xticks(range(len(monthly))); ax[0].set_xticklabels(monthly.index,rotation=45,ha='right'); ax[0].set_title('Average CO by month',loc='left',fontweight='bold')
m=pd.Series(miss_pct).sort_values(); ax[1].barh(m.index,m.values,color='#c0504d'); ax[1].set_title('Share of readings missing (-200 marker, %)',loc='left',fontweight='bold'); fig.tight_layout(); fig.savefig(f'{OUT}/monthly_missing.png',dpi=130,bbox_inches='tight')
