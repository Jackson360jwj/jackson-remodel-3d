import math as m, random, json
parts=[]
materials=[]
layer=0
def mat(name,col,metal=0,rough=.43,glow=0,grain=None):
 materials.append([name,col,metal,rough,glow])
 return len(materials)-1
def box(x,y,z,w,d,h,a,r=.06,name='Joinery',ang=0):
 parts.append([x,z,y,w,h,d,a,ang,layer,0])
def cyl(x,y,z,r,h,a,name='Detail'):
 parts.append([x,z,y,r*2,h,r*2,a,0,layer,1])
oak=mat('Warm pale greige satin enamel',(.795,.745,.655),rough=.35);panel=oak;wall=mat('Plaster',(.75,.71,.64));white=mat('Trim',(.92,.9,.83));stone=mat('Granite',(.92,.84,.71),rough=.27,grain=(3,3,3));steel=mat('Brushed steel',(.56,.58,.59),.78,.29);black=mat('Glass',(.018,.021,.026),.35,.2);dark=mat('Walnut',(.15,.065,.025));blue=mat('Blue',(.025,.09,.15));cloth=mat('Linen',(.76,.64,.5));glass=mat('Daylight',(.72,.86,1),glow=2.2);lamp=mat('Light',(1,.79,.52),glow=5)
random.seed(4)
floors=[mat('Cherry',(.105*k,.026*k,.015*k),rough=.33,grain=(.06,1.8,1)) for k in [.7,.85,1,1.2,1.32]]
def seg(p,q,z,h,a=wall,d=4,name='Wall'):
 x,y=p;u,v=q;return box((x+u)/2,(y+v)/2,z,m.hypot(u-x,v-y),d,h,a,0,name,m.atan2(v-y,u-x))
def W(p,q,name='Wall',h=120):seg(p,q,h/2,h,wall,4,name)
def win(p,q,l=33,u=98,H=120,shut=False):
 seg(p,q,l/2,l);seg(p,q,(u+H)/2,H-u);seg(p,q,(l+u)/2,u-l,glass,.4,'Window')
 for z in [l,u]:seg(p,q,z,2,white,5)
 for f in [0,.5,1]:box(p[0]+(q[0]-p[0])*f,p[1]+(q[1]-p[1])*f,(u+l)/2,1.7,1.7,u-l,white)
 for z in (range(l+3,u,4) if shut else [(u+l)/2]):seg(p,q,z,.9,white,2)
# x east, y south in inches. Room-side finished wall faces at x=230 and y=144.
W((0,-2),(234,-2));W((-2,0),(-2,131));W((70,0),(70,131),'Solid mudroom partition')
W((0,131),(26,131));W((49,131),(72,131));seg((26,131),(49,131),102,36)
W((-2,164),(-2,210));W((-2,240),(-2,305));seg((-2,210),(-2,240),102,36);W((42,177),(42,297),'Detached counter wall')
# Window starts at the refrigerator door plane, excluding projecting handles.
door_center,door_depth=31,3
left=door_center+door_depth/2
right=left+36
sill=42
head=sill+30
W((232,0),(232,left))
W((232,right),(232,144),'East wall ends here')
a,b=(232,left),(232,right)
seg(a,b,sill/2,sill)
seg(a,b,(120+head)/2,120-head)
seg(a,b,(sill+head)/2,head-sill,glass,.4)
for y in [left,right]:box(231.5,y,57,6,2,34,white)
for z in [sill,head]:box(231.5,50.5,z,6,36,2,white)
for j in [1,2,3]:box(231,left+9*j,57,1,.5,30,white)
for z in [52,62]:seg(a,b,z,.5,white,2)

W((234,142),(236,142));win((236,142),(276,142),30,94,120,True);W((276,142),(283,142))
for p,q in [((282,142),(316,176)),((316,176),(316,250)),((316,250),(282,284))]:win(p,q,30,94,120,True)
W((282,284),(276,284));win((276,284),(240,284),6,94);W((240,284),(230,284));W((232,284),(232,315))
box(14,60,9,16,104,18,oak);box(7,60,57,2,104,78,oak)
for y in range(8,113,21):box(14,y,57,16,1,78,oak)
for y in range(0,565,5):
 x=-150 if y>=305 else (-42 if 189<=y<282 else 0)
 limit=230 if y<144 or y>=282 else min(314,282+y-144,282+282-y)
 while x<limit:
  w=min(random.randint(38,92),limit-x);box(x+w/2,y+2.5,-.5,w-.02,4.98,1,random.choice(floors),.02,'Cherry plank');x+=w
def front(x,y,z,w,h,side='S',drawer=False):
 def part(u,v,k,L,D,H,a):return box(*((x+u,y+v) if side=='S' else (x+(v if side=='E' else -v),y+u)),z+k,*((L,D) if side=='S' else (D,L)),H,a)
 part(0,0,0,w-.16,.65,h-.16,oak)
 for sign in [-1,1]:
  part(sign*(w/2-1.1),.46,0,2,.29,h-.18,oak)
  part(0,.46,sign*(h/2-1.1),w-4.21,.29,2,panel)
 if drawer:part(0,1,0,5,1,.42,steel)
 else:part(w*.34,1,0,.45,1,5,steel)
def drawers(x,y,w,side='S',n=3):
 for j in range(n):front(x,y,4+(j+.5)*30/n,w,30/n,side,True)
def upper(x,y,w,side='S'):
 for z,h in [(76,44),(108,20)]:front(x,y,z,w,h,side)
def counter(a,w):
 x=a+w/2;box(x,15.5,17, w,31,34,oak);box(x,16,35,w,32,2,stone);drawers(x,31.3,w)
 box(x,7,87,w,14,66,oak);upper(x,14.4,w);box(x,10,53.9,w-1,1,.2,lamp)
counter(105,20.25);counter(155.25,20);counter(211.25,15)
box(88.5,16,60,33,32,120,oak)
for z in [30,60]:
 box(88.5,32,z,30,2,29,steel);box(88.5,33.1,z,26,.4,22,black);box(88.5,34,z+8,26,2,1,steel)
front(88.5,32,9,32,11,'S',True)
for x in [80.5,96.5]:front(x,32,96,16,41)
box(140.25,16,17,30,32,34,oak);drawers(140.25,32,30);box(140.25,16,35,30,32,2,stone);box(140.25,16,36.6,29,21,1,black)
for x in [133,147]:
 for y in [11,21]:cyl(x,y,37.3,4,.5,steel)
box(140.25,12,69,30,24,4,steel);box(140.25,7,95.5,16,14,49,steel)
box(193.25,15,36,36,30,72,black)
for x,k in [(184.4,1),(202.1,-1)]:box(x,door_center,46,17.45,door_depth,51,steel,.4);box(x+6*k,33,45,.8,1.7,30,steel);front(x,30,96,17.7,47)
box(193.25,31,11,35.6,3,18,steel);box(193.25,15,96,36,29,48,oak)
box(56,237,17,24,120,34,oak);box(56,237,35,24,120,2,stone);box(51,237,87,14,120,66,oak)
for y in range(189,297,24):drawers(67.6,y,24,'E');upper(58,y,24,'E')
box(133,188,17,36,192,34,oak);box(158.5,129.5,17,15,75,34,oak);box(140.25,100.5,35,52,17,2,stone);box(140.25,212.5,35,52,143,2,stone);box(115.875,125,35,3.25,32,2,stone);box(151.375,125,35,29.75,32,2,stone)
for y in [104.5,129.5,154.5]:drawers(165.6,y,25,'E')
for y,w,n in [(99.5,15,1),(179,24,3),(209,36,2),(245,36,2),(272,18,1)]:drawers(115,y,w,'W',n)
for y in [116,134]:front(115,y,19,18,30,'W')
box(114.7,155,18,1,24,33,steel);box(113.6,155,31,1,21,1,steel)
box(127,125,34.1,19,32,.2,steel);cyl(127,125,34.25,1.8,.1,black);cyl(139,125,43,1,14,steel);box(134,125,50,11,1.5,1.5,steel);cyl(129,125,48,.75,4,steel)
def chair(x,y,h,a):
 for i in [-6,6]:
  for j in [-6,6]:box(x+i,y+j,h/2,1.35,1.35,h,dark)
 box(x,y,h,17,17,3,cloth,1.4);box(x+8*m.cos(a),y+8*m.sin(a),h+7,2.5,17,14,cloth,1,'Seat',a)
for j in range(5):chair(174,177.5+24*j,25,0)
cyl(252,213,29,24,2,dark);cyl(252,213,14,8,28,dark)
for j in range(4):
 a=j*m.pi/2;chair(252+33*m.cos(a),213+33*m.sin(a),18,a)
# adjoining room estimated from videos
W((0,565),(232,565),h=240)
drape=mat('Taupe',(.29,.26,.24))
for y in [315,440]:
 W((232,y),(232,y+17),h=240);W((232,y+108),(232,y+125),h=240)
 a=(232,y+17);d=(232,y+108);win(a,d,24,105,178)
 seg(a,d,195,34,glass,.5);seg(a,d,226,28)
 for z in range(178,213,4):seg(a,d,z,1.6,white,3)
 for u in (17,62,108):box(231,y+u,195,3,2,35,white)
 for u in [9,109]:
  for j in range(6):cyl(226+j%2,y+u+j*2,66,1.55,130,drape)
 box(226,y+62,132,1,123,1,dark)
box(128,439,.3,145,163,.6,cloth)
box(69,556,48,47,12,96,dark)
for z in range(3,99,15):box(69,546,z,46,10,1.4,dark)
for x in [46,69,92]:box(x,546,48,1,10,96,dark)
for y in [384,501]:
 cyl(132,y,220,.8,40,white);cyl(132,y,200,5,5,white)
 for i in range(5):
  a=i*m.tau/5;box(132+17*m.cos(a),y+17*m.sin(a),201,26,5,.7,white,.3,'Fan',a)
for x in (241,275):box(x,282,48,3,3,96,white)
box(258,282,5,36,3,10,white);cyl(271,279,37,1.3,3,steel)

# Continuous painted drywall with nested picture-frame molding
box(136,556,120,80,14,240,white)
box(136,548,22,39,2,36,black,.3,'Firebox')
box(136,548,76,56,2,33,black,.3,'Television')
box(136,541,1,72,22,2,white,.25,'Hearth')
def frame(x,y,w,lo,hi):
 for inset,depth,t in [(0,.9,1.25),(1.05,.58,.55)]:
  for k in [-1,1]:
   box(x+k*(w/2-inset),y-depth/2,(lo+hi)/2,t,depth,hi-lo-2*inset+t,white,.16,'Box trim')
  for z in [lo+inset,hi-inset]:box(x,y-depth/2,z,w-2*inset-t,depth,t,white,.16,'Box trim')
for l,h in [(99,139),(145,233)]:frame(136,549,70,l,h)
for x,w in [(68,45),(203,44)]:
 box(x,562,120,54,2,240,white)
 for l,h in [(10,41),(48,139),(145,233)]:frame(x,561,w,l,h)
 box(x,560,3,54,2,6,white)
for x,y,w in [(136,549,80),(68,561,54),(203,561,54)]:
 for z,d in [(237,2),(239,3)]:box(x,y-d/2,z,w,d,2,white,.15)
for x in [54,201]:
 box(x,443,10,35,94,20,cloth,4);box(x+(13 if x>120 else -13),443,25,10,94,27,cloth,4)
for x in [108,147]:box(x,366,12,32,30,24,blue,4);box(x,354,25,32,8,25,blue,3)
box(127,440,18,36,56,3,dark)
for x in [112,142]:
 for y in [415,465]:box(x,y,9,2,2,18,dark)
# Bathroom, garage threshold and open entry
W((-44,189),(-44,282));W((-44,189),(0,189));W((-44,282),(0,282))
box(-33,207,17,18,34,34,blue);box(-33,207,35,19,35,2,stone)
box(-41,207,62,1,25,36,steel);cyl(-27,267,9,9,18,white);box(-37,267,15,7,17,30,white)
box(-19,147,-.5,38,33,1,dark);seg((-2,131),(-2,164),102,36)
W((-150,305),(0,305),h=240);W((-150,565),(0,565),h=240)
for y in [305,350,395,440,485,530]:
 win((-150,y),(-150,min(565,y+45)),24,100,240)
box(-147,422,48,6,40,96,oak)
box(-12,386,60,8,8,120,white)
for j in range(18):
 x,y=(-12-j*10,490) if j<9 else (-92,490+(j-8)*6)
 h=(j+1)*132/18
 box(x,y,h/2,11 if j<9 else 42,40 if j<9 else 7,h,white)
 box(x,y,h,11 if j<9 else 42,40 if j<9 else 7,1,dark)
 cyl(x if j<9 else x+20,y-19 if j<9 else y,h+18,.75,36,white)
 box(x if j<9 else x+20,y-19 if j<9 else y,h+36,11 if j<9 else 2,2 if j<9 else 7,2,dark)
for x in [54,201]:
 for y in [400,486]:box(x,y,22,35,8,18,cloth)
for y in [189,237,285]:box(57,y,53,1,46,.6,lamp)
# Removable upper storey and ceilings
layer=1
box(-20,440,126,120,250,12,white)
for y in range(316,565,5):box(40,y,150,1,1,36,white)
for y in [316,397,478,563]:box(40,y,151,3,3,40,dark)
for z in [133,168]:box(40,440,z,3,250,3,dark)
seg((-150,315),(232,315),180,120)
box(136,157,121,364,316,2,white);box(40,440,241,386,250,2,white)
for x in [21,88,188,267]:
 for y in [58,153,248]:cyl(x,y,119,3,1,lamp)
with open('model.json','w') as f:json.dump([materials,parts],f,separators=(',',':'))
