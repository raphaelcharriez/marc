from spring_check import *
rows=np.loadtxt(out/'tests.csv',skiprows=1,delimiter=',')
A=rows[:1440].reshape(144,10,-1)
B=rows[1440:].reshape(144,2,2,-1)
rig=A[:,0];spring=A[np.arange(144),[r[0]+1 for r in archive]]
ok=(B[:,:,:,3].min(axis=(1,2))*rig[:,3]*spring[:,3]).astype(bool)
if __name__=='__main__':
 print(len(json.load(open(out/'bank.json'))),ok.sum())
 for i in range(10):
  a=A[:,i];v=a[a[:,3]==1];print(i-1,len(v),np.round(np.median(v[:,[6,14,15,16,17]],axis=0),2))
 for val in [spring[:,17]-rig[:,17],spring[:,14],spring[:,15],rig[:,6]-spring[:,6],spring[:,4]]:
  for j in np.argsort(val*ok)[-2:]:
   print(j, np.round(spring[j,[1,4,5,6,7,13,14,15,16,17]],2),np.round(rig[j,[6,16,17]],2))
