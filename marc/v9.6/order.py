import csv,html
from pathlib import Path
from decimal import Decimal as D
rows=list(csv.reader(open('../v9.5/Order.csv')))
header=rows.pop(0)
for r in rows:
 if r[1].startswith('Per-cell'):
  r[1]='Custom protected 3S assembly or validated protection harness'
  r[4]='https://www.batteryspace.com/custom-battery-pack.aspx'
  r[6]='Quote only. If replacing Palm pack remove that charge and any duplicated hardware.'
 if r[1].startswith('DC fuse'):r[1]='Switch access, insulation and any additional branch protection'
 if r[1].startswith('Harness'):r[1]='Connectors, additional wire, heat shrink and strain relief'
 if r[1].startswith('FingerTech'):r[6]='Hold. Confirm DC rating, insulation and physical access.'
rows += [
 ['Hold','Littelfuse 029707.5WXNV MINI 7.5 A',1,'0.39','https://www.mouser.com/ProductDetail/Littelfuse/029707.5WXNV?qs=vco6xy%252BeH1rKHIL2HOGn8Q%3D%3D','Mouser','Candidate only. Requires fault current and time-current review.'],
 ['Hold','Littelfuse 0FHM0001XP inline MINI holder',1,'7.16','https://www.mouser.com/en/ProductDetail/Littelfuse/0FHM0001XP?qs=Vv6sT79n3zR2hoGMVkL68g%3D%3D','Mouser','14 AWG leads. Verify volume and routing.'],
 ['Hold','18 AWG red and black silicone power wire, 1 m each',1,'9.99','https://pyrodrone.com/collections/wiring-and-capacitors/products/1ft-silicone-wire-choose-color-and-gauge','Pyrodrone','Upper listing range. Confirm selected gauge price and ratings.'],
 ['Hold','Adafruit 1881 black silicone 26 AWG, 2 m',1,'0.95','https://www.adafruit.com/product/1881','Adafruit','Signal mockup only. Label ends. Confirm lengths.']]
with open('Order.csv','w') as f:
 w=csv.writer(f,lineterminator='\n');w.writerows([header]+rows)
total=sum(D(r[3] or 0) for r in rows if r[0]!='Workshop')
assert total==D('368.23')
with open('Scenarios.csv','w') as f:
 w=csv.writer(f,lineterminator='\n');w.writerow(['Assumption','Priced USD','NYC estimate','Pre-tax headroom before open costs'])
 for name,amount in [('All candidates',total),('Low wire listing price only',total-6),('Office covers 3 dedicated M3 packs',total-D('18.44')),('Office covers M3 packs and both wire orders',total-D('29.38')),('Custom pack replaces Palm pack, office M3 and wire',total-D('42.37'))]:
  w.writerow([name,amount,round(amount*D('1.08875'),2),round(D('400')/D('1.08875')-amount,2)])
s=Path('../v9.4/budget.py').read_text()
s=s[s.index('doc=['):s.index('for extra in')].replace('V9.4','V9.6').replace('9.4　','9.6　').replace('Battery and charging lines compare a third supplier pending approval.','Hold lines are comparison parts, not approved for installation. Set the Palm pack to zero if a protected pack replaces it. Keep the cutoff quote open until verified.').replace('Include charger + adapter','Include workshop')
items=rows
exec(s)
