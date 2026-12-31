import numpy as np,csv
d=np.load('bank.npz');a,b=d['a'],d['b']
clear=np.ones(len(a))*999
for r in list(csv.reader(open('Floor.csv')))[1:]:
 i=int(r[0]);clear[i]=min(clear[i],float(r[3]))
ok=(clear>1)&(b[:,15]<=11.8)
print(ok.sum())
for mask in [ok,ok&(np.maximum(a[:,10],b[:,10])<.48),ok&(np.maximum(a[:,10],b[:,10])<.38)&(np.maximum(a[:,11],b[:,11])<.168)]:
 for j in [9,2,16,1,0,3]:
  if not mask.any() or not (mask*np.minimum(a[:,j],b[:,j])).any():continue
  i=np.argmax(mask*np.minimum(a[:,j],b[:,j]));print(mask.sum(),i,round(clear[i],2),np.round(a[i,[2,9,10,15]],4),round(b[i,9],4))
