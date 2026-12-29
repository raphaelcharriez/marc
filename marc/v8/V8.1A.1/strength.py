import csv,math
data=list(csv.DictReader(open('replay.csv')))
peak=max(float(r['torque_Nm']) for r in data)
# Thin-wall closed-section estimate. Use N mm, mm and MPa.
A=4.5*8.5; t=1.5; G=26000; J=4*A**2*t/(2*(4.5+8.5))
with open('loads.csv','w') as f:
 w=csv.writer(f);w.writerow('case torque_Nm tube_shear_MPa tube_twist_deg horn_force_N_each_if_equal socket_avg_MPa'.split())
 for n,T in [('neutral',.11648),('simulation_peak',peak),('qualification_target',peak*2.5)]:
  w.writerow([n,T,1000*T/(2*A*t),math.degrees(1000*T*137/(G*J)),1000*T/(4*7),1000*T/(10*6*11.1)])
print('tube J',J,'rotational free play to contact',math.degrees(math.asin(6.3/math.hypot(10,6))-math.atan2(6,10)))
