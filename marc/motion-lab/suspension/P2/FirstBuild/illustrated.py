import zipfile,xml.etree.ElementTree as ET,collections
from html import escape
roles="""Horn hole pattern|Heat-set trial|Bearing and nut gauge|Keep for front wheel
Cosmetic only|Mount to test bracket|Join plates 01 and 02|Through pivot bearing|Against horn
Moving servo cradle|Bearing retainer|Guide base|Inside spring · 15.4 mm|Below land · 1.4 mm|Under base · 2 mm|Upper lock · 17.6 mm|Lower lock · 3.6 mm
Motor side|Outside face|Front tire support|Free rear wheel|Before locknut · 4 mm
Powered wheel tread"""
role=iter(roles.replace('\n','|').split('|'))
cards={}
for f in sorted(P('.').glob('*.3mf')):
 x=ET.fromstring(zipfile.ZipFile(f).read('3D/3dmodel.model'))
 names={o.get('id'):o.get('name') for o in x.findall('.//{*}object')}
 cards[f.name[0]]=''
 for name,q in collections.Counter(names[o.get('objectid')] for o in x.findall('.//{*}item')).items():
  cards[f.name[0]]+=f'<article>{img("art/"+name+".png")}<strong>{f.name[0]}　{name}　×{q}</strong><br>{next(role)}</article>'
def grid(k):return '<main>'+''.join(cards[j] for j in k)+'</main>'
def fig(k,cap):return '<figure>'+img('art/step'+k+'.png')+'<figcaption>'+cap+'</figcaption></figure>'
base=pages[6:];del pages[6:]
def body(i):return base[i].split('</h1>')[1].split('</section>')[0]
page('A + B　Fit and integration','Print A first. Match the labels to the STL filenames. Views are enlarged individually for recognition. Follow the plate layout for print orientation.'+grid('AB')+'<aside>□ Keep the disc. Set aside the three gauges. Only print B once the checks on page 6 pass.</aside>')
page('C　Sort the suspension','Make two matching sets of five small pieces. Each guide uses one nut spacer in both configurations.'+grid('C')+'<div>FIRST　 Use lock_top and lock_bottom. Store springs, stop and lower separately.<br>LATER　 Remove both locks. Fit the stop inside the spring above the carrier land and the lower ring beneath it.</div>')
page('D + E　Identify the wheels','Plate D is rigid PETG. Only the driven front wheel gets the flexible tread on E.'+grid('DE')+'<h2>Orient the module</h2>'+img('../open.png').replace('<img','<img style="height:270px"')+'<p>The motor identifies the front. The free wheel is at the rear. The top mount is hidden here to expose the spring guides.</p>')
a=body(0)
page('Build the powered end',a[a.index('<h2>'):].replace('<h2>03',fig('drive','Bridge at left • gold hub on the motor shaft at right')+'<h2>03')+fig('wheel','From left　 TPU tread · keyed core · disc · hub'))
a=body(1);i=a.index('<h2>06')
page('Fit the servo pivot',a[:i].replace('9–10','14–15').replace('<aside>',fig('pivot','From left　 Boss · keeper · bearing · carrier · backer · round horn · servo')+'<aside>')+'<div>□ No seal contact　 □ Center screw accessible　 □ Neutral recorded<br>□ Harness slack through travel　 □ No movement at the case mounts</div><p>Illustrations show selected components separated for visibility. Use the stated fastener order.</p>')
page('Install both axles',a[i:].replace('<h2>07',fig('front','Outer plate at left • short sleeve shown below the bolt axis')+'<h2>07').replace('<aside>',fig('axle','Bolt enters from left • plates omitted • slide the long sleeve through the center')+'<aside>'))
a=body(2);i=a.index('<h2>08');j=a.index('<h2>09')
page('Mount the bench fixture',a[i:j]+img('../inside.png').replace('<img','<img style="height:300px"')+'<aside>First tests use solid locks. The render shows springs for the later conversion. Keep the cosmetic cover off.</aside>'+fig('slide','Later spring setup • top plate lifted for visibility • follow step 13 after testing'))
page('Connect the two supplies',a[:i]+a[j:]+'<div>Korad KA3005P → pole 1 → wheel driver only. Use manual controls initially.<br>Separate 12 V supply → pole 2 → servo adapter only. Leave both outputs off during setup.</div>')
page('Commission one axis at a time',body(3))
pages[0]=pages[0].replace('7–10','7–15').replace('CAD checked only.', 'Right bench module only. P2 and V4.1 share 111 mm axle spacing. Use a shared chassis for two modules.')
