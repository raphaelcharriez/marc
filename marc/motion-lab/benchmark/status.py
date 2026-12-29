from bench import *
from collections import Counter
def main():
    folder=ROOT/'hardware'
    runs=Counter()
    for f in sorted(folder.glob('*/meta.json')):
        try:
            name,*_,m=read(f.parent,'bench')
            print(m['run'],round(m['rpm_mae'],2),'rpm MAE',round(m['pitch_target_error_deg'],2),'deg MAE')
            runs[name]+=1
        except Exception as e:print('Review',f.parent,e)
    for name in marc.MOVES:print(name,runs[name],'/ 3')
    print(len(list(folder.glob('aborted-*'))),'aborted files excluded')
    print('Spring',spring(folder/'spring.csv'))
if __name__=='__main__':main()
