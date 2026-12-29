from learn import *
policy=json.load(open('policy.json'))
poses=[]
for task in ['dance','spin','split']:
 print(task,run(policy,task=task,poses=poses,split=4 if task=='split' else 0))
json.dump(poses,open('poses.json','w'))
