import os,json
t,=os.listdir('/input')
b,n=json.load(open('/input/'+t)).values()
i=sorted(n)
for a in range(len(i)-1,-1,-1):
    if n[a]<i[len(i)//2]/3:del b[a],n[a]
i=sorted(n)
c,e=None,'no_change'
for a in range(len(i)-2,6,-1):
    if n[a]>i[len(i)//4]*1.2<n[a:a+3][-1]:c,e=b[a],'spike_recovery'if i[-2]>1.7*n[-1]else'sustained_rise'if n[-1]>2*n[a:a+3][-1]else'step_stable'
if not(len(i)>14<=b[-1]-b[0]) or c and b[-1]-c<7:c,e=None,'insufficient_data'
json.dump(dict(label=e,onset_time=c),open('/output/'+t[:-2]+'out','w'))