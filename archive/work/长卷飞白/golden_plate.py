"""A single, still woodblock portrait for the Chang'an passage. No camera or pose keys."""
from ink import *

def engraving(c):
 night='0a1419';iron='14282e';shadow='42261e';rust='a84922'
 brass='d69740';amber='ffcb66';sun='ffe6a1';rim='fff0b6'
 def shard(color,*p):poly(c,color,p)
 def quill(color,w,*p):line(c,color,w,p)
 def ray(color,a,b,w=2):stroke(c,color,a,b,w,.08)
 def bead(x,y,r):
  oval(c,night,x+1,y+2,r+1)
  oval(c,brass,x,y,r);oval(c,sun,x+1,y-2,r*.60);oval(c,W,x+3,y-3,r*.23)
 def tuck(x,y,s):
  with at(c,x,y,s):
   shard(shadow,(-36,-48),(36,-48),(35,10),(0,28),(-35,10))
   shard(brass,(-34,-46),(34,-46),(34,8),(0,24),(-34,8))
   shard(iron,(-30,-45),(28,-45),(29,6),(0,19),(-30,5))
   shard(night,(-22,-21),(25,-26),(25,0),(1,16),(-22,3))
   ray(amber,(-26,-16),(6,-19),3)
   for u in (-19,19):bead(u,-6,3.2)
 # Flow of the long silk crest. The gold line is left intact along its upper edge.
 shard('631c19',(445,110),(301,-19,190,-18,97,24),(20,57,-34,36,-112,-52),(-63,146),(149,214,241,18,411,144))
 shard('b72919',(416,99),(239,17,169,157,-87,110),(-49,214),(178,158,220,17,417,122))
 shard('ed5521',(403,89),(263,-13,188,30,106,51),(5,75,-45,17,-99,-33),(-43,90),(153,111,183,-19,403,89))
 for i in range(13):
  j=i*6
  quill('e26422' if i%3 else amber,1.6,(405,100+i),(264,-42+j,111,178-j,-20,60+j))
 # Large silhouette cut against the city.
 shard(night,(-18,578),(142,483),(175,364),(226,266),(374,199),(593,227),(642,458),(553,602),(588,632),(742,715),(847,922),(-40,1000))
 shard(iron,(56,576),(164,492),(185,336),(339,306),(374,521))
 for j in range(4,-1,-1):
  with at(c,226-j*12,355+j*45,.93,-.22):
   for i in range(4):tuck(i*59,0,.81)
 shard('711f18',(-10,508),(136,473),(336,540),(521,595),(692,710),(758,925),(-16,920))
 # Neck and inner collar.
 shard('9d3f1e',(356,402),(471,344),(596,502),(579,627),(501,684),(353,567))
 shard('521f1c',(380,447),(531,482),(597,539),(577,610),(459,558))
 shard(iron,(298,480),(407,563),(571,640),(530,681),(286,590))
 # The profile, with a narrow band of light on the brow and bridge of the nose.
 shard(night,(367,309),(585,256),(654,297),(667,347),(658,373),(731,448),(692,465),(693,480),(699,490),(685,507),(688,521),(671,543),(672,564),(628,594),(473,528),(384,445))
 shard('b35326',(391,313),(563,263),(644,300),(661,348),(652,378),(721,448),(682,460),(687,482),(667,498),(676,537),(619,574),(499,520),(410,431))
 shard('eb8a3b',(472,337),(637,296),(656,346),(647,375),(720,446),(669,447),(663,459),(678,476),(677,493),(657,524),(597,529),(498,462))
 shard(amber,(511,333),(635,301),(651,342),(640,369),(646,399),(611,421),(659,455),(647,466),(584,458),(525,421),(537,399))
 shard('fff0ae',(541,329),(634,304),(649,335),(611,345),(577,335))
 shard('fce08a',(522,378),(604,390),(563,414),(542,403))
 shard('eeaa52',(599,423),(645,384),(671,439),(649,433))
 shard(sun,(649,372),(726,448),(693,444),(669,418))
 ray(rim,(661,392),(722,445),6)
 shard('813119',(705,452),(671,458),(681,467),(660,465),(644,449),(663,457),(680,448))
 # Eye in the cast shadow.
 shard('a84122',(508,321),(606,348),(657,337),(638,361),(597,382),(549,366))
 shard(night,(497,305),(543,313),(601,338),(645,339),(617,355),(571,344),(539,327))
 ray(night,(564,316),(612,344),5);ray(night,(536,330),(592,346),3)
 shard(night,(548,349),(600,353),(645,347),(627,372),(591,374))
 shard('fff4c3',(578,358),(632,355),(621,368),(601,371))
 oval(c,night,615,359,11,10);oval(c,'ce742e',618,358,5,6);oval(c,rim,622,356,2.2)
 ray(shadow,(566,370),(607,381),3.5);ray(shadow,(589,380),(627,379),2.1)
 for j in range(6):ray(rust,(542+j*6,382+j*2),(564+j*5,390+j*2),1.2)
 ray('91411e',(555,424),(597,444),4)
 ray('ae4e26',(611,443),(628,455),3)
 # Beard and moustache are separate charcoal cuts.
 shard(night,(433,381),(488,387),(526,442),(591,489),(628,507),(682,517),(674,543),(677,562),(715,644),(643,610),(689,693),(582,640),(486,569),(447,506),(430,440))
 shard('1c2a29',(471,438),(561,506),(627,558),(590,552),(646,634),(548,574),(515,534))
 shard('49221b',(614,487),(696,484),(686,504),(698,518),(636,509))
 shard('f1a052',(629,485),(692,485),(669,491),(642,493))
 shard('d87c37',(651,501),(682,501),(690,514),(646,507))
 shard(night,(682,460),(659,467),(624,462),(555,433),(599,467),(577,457),(624,486),(655,481),(687,484),(708,494),(690,470))
 for j in range(16):
  d=j/15
  ray('92512b' if j%4 else brass,(472+157*d,438+92*d),(507+175*d,515+138*d),1.2+j%3)
  ray('341f18',(494+2*j,398+3*j),(495+j*2,414+3.2*j),2.7)
 for j in range(5):ray(shadow,(663,471+2*j),(598-6*j,448+4*j),1.65)
 ray(brass,(666,547),(695,614),3.5)
 # Gilt cheek guard and the fluted helmet.
 shard(night,(342,299),(471,284),(505,326),(486,378),(476,483),(427,554),(316,498))
 shard(brass,(348,302),(451,292),(487,334),(465,379),(453,472),(421,532),(326,490))
 shard(iron,(359,311),(440,302),(477,334),(453,382),(442,465),(411,513),(336,484))
 for j in range(6):quill('977b49',2.5,(349,356+25*j),(401,383+22*j),(459-4*j,357+20*j))
 for j in range(5):bead(449-j*4,382+j*21,5)
 shard(amber,(385,280),(418,283),(440,429),(407,457),(381,412))
 shard('76341d',(389,286),(411,286),(432,425),(409,448),(390,407))
 bead(406,389,17);bead(410,427,7)
 shard(night,(121,312),(165,260),(192,158,307,109,404,108),(528,104,630,185,646,250),(678,291),(335,365),(174,345))
 shard('233c40',(159,306),(179,219,253,139,383,120),(520,113,601,168,634,264),(258,330))
 shard('16282e',(186,300),(200,194,326,118,424,120),(318,149,267,220,276,288))
 shard('733420',(431,116),(518,123,616,171,637,262),(565,279),(540,196,506,149,431,116))
 shard('d48232',(472,126),(548,148,607,194,628,250),(607,253),(555,183,535,163,472,126))
 for j in range(4):
  x=[188,275,427,573][j]
  p=[(410,115),(342+j*56,136, x-25+j*11,185,x,305-j*14)]
  for col,w in [(night,24),(brass,17),('7d4221',9),(sun,3)]:quill(col,w,*p)
 for i in range(11):ray('476265',(339+6*i,180-i*3),(296+i*8,267-i*4),1.2)
 shard(brass,(381,117),(385,87),(414,46),(447,90),(450,119))
 shard(shadow,(393,110),(414,60),(428,107));bead(417,96,14)
 quill(night,19,(367,127),(410,106),(466,123));quill(amber,10,(367,127),(410,106),(466,123))
 # Brow plate and plume reflection.
 shard(brass,(131,293),(322,265),(525,242),(626,238),(726,207),(694,253),(649,289),(446,300),(371,345),(221,346),(127,322))
 shard(night,(152,302),(413,261),(608,248),(712,218),(681,249),(634,273),(443,290),(365,335),(216,334),(137,316))
 quill(sun,4,(348,267),(614,245),(725,208),(698,245))
 for i in range(9):bead(181+29*i,311-3*i,6)
 for i in range(5):bead(469+i*33,275-i*3,4)
 shard(amber,(537,252),(551,226),(565,190),(604,221),(616,242),(586,267))
 shard('99321d',(552,249),(566,204),(602,238),(582,254));bead(577,236,10)
 # Silk wrap and lacquered lamellar plates.
 shard(night,(48,502),(278,459),(417,514),(514,611),(603,657),(675,666),(803,928),(-30,937))
 shard('b52c18',(-16,485),(288,468),(401,518),(534,635),(610,669),(565,716),(281,551),(15,585))
 shard('f15921',(256,476),(396,521),(493,607),(365,532))
 quill(amber,7,(284,489),(358,515),(517,638),(592,675))
 shard('741d18',(300,512),(529,687),(571,712),(459,671))
 for j in range(5,-1,-1):
  with at(c,453+j*34,716+j*49,1,-.31):
   for i in range(4):tuck(i*62,0,.91)
 shard(night,(402,687),(683,597),(723,683),(699,699),(670,626),(423,714))
 shard(brass,(399,691),(682,604),(715,674),(696,663),(672,619),(403,706))
 quill(amber,3,(494,664),(682,605),(709,661))
 for j in range(6):bead(480+36*j,680-11*j,3.8)
 with at(c,205,801,1,.11):
  for j in range(5,-1,-1):
   for i in range(-4,5):tuck(i*67,-100+55*j+.020*(i*25)**2,1.04)
  shard(night,(-372,-38),(-193,-222,-27,-266,229,-182),(339,-45),(217,-76),(-77,-117,-174,-70,-372,-38))
  shard(brass,(-341,-51),(-172,-224,7,-231,223,-173),(318,-58),(190,-96),(-17,-124,-198,-90,-341,-51))
  shard(iron,(-300,-72),(-139,-218,42,-212,219,-161),(289,-79),(167,-114),(-44,-134,-216,-88,-300,-72))
  for i in range(12):bead(-188+38*i,-118-42*sin(i*.28),7)
  # A chrysanthemum hammered into the shoulder, echoing the head of the windmill.
  with at(c,57,-112,1.28):
   oval(c,night,0,0,83);oval(c,'883719',0,0,76)
   for n in (26,16):
    for j in range(n):
     with at(c,0,0,n/26,j*TAU/n+.21*n):
      shard(brass,(0,0),(-12,-43,-12,-56,0,-73),(9,-53,11,-37,0,0))
      ray(sun,(0,-67),(-5,-10),5)
      ray(shadow,(4,-14),(2,-68),3)
   bead(0,0,18)
 # Gold edge against the light of the avenue.
 quill(amber,5,(699,671),(759,754),(830,900))

@lru_cache(maxsize=2)
def print_layer(w,h):
 # The engraved block remains fixed. All movement is on independent foreground planes.
 f,c=surface(w,h);engraving(c);f.flush()
 arr=np.frombuffer(f.get_data(),np.uint8).reshape(h,w,4)
 mask=arr[:,:,3].astype('i2')
 grain=np.random.default_rng(875).normal(0,5,mask.shape)
 col=arr[:,:,:3].astype('i2')+(grain*mask/255).astype('i2')[:,:,None]
 arr[:,:,:3]=np.minimum(mask[...,None],np.maximum(0,col))
 f.mark_dirty()
 return f

def petal(c,x,y,size,ang,tint_id,turn):
 # A curled tongue has a darker underside and a pale outer ridge.
 shade,light=[('ab3811','ff9826'),('ce4813','ffbe2b'),('e57112','ffe254'),('cf5c11','fff183')][tint_id%4]
 with at(c,x,y,size,ang,size*(.65+.34*sin(turn)**2)):
  poly(c,grad(0,8,26,-113,shade,light),[(-41,27),(-16,-65,47,-105,112,-103),(66,-82,69,-6,2,32)])
  poly(c,shade,[(-41,27),(8,-69,32,-59,93,-98),(23,-57,59,-18,2,32)],.54)
  line(c,'ffdc57',1.35,[(-40,27),(-16,-65,47,-105,112,-103)],.85)
  line(c,'ffec97',3,[(114,-104),(86,-90,52,-89,25,-36)],.82)
  stroke(c,'fff3b3',(-12,4),(60,-72),5,.18,.76)

def pass_flowers(c,t,enter):
 # Follow the diagonal of the large flower on the pauldrons. Conceal the cut
 # under three banks of real petals, leaving the sun and the east gate visible.
 v=lin(t,170.57,171.81) if enter else lin(t,173.52,174.71)
 progress=.58*v+.42*S(v)
 def ridge(x):
  if enter:return L(1205,-835,progress)+x*.48+95*sin(.006*x-1.2-3*v)
  return L(1630,-635,progress)-x*.59+101*sin(.007*x-2.9*v)
 # The matte passes underneath the opaque part of the curled petals.
 edge=[(i,ridge(i)) for i in range(-20,922,8)]
 return ridge,edge,v

def cover(c,ridge,v,t,enter):
 from capital_city import goldleaf,bloom
 rng=random.Random(857 if enter else 879)
 for row in range(2):
  for j in range(22):
   x=j*53-132+31*row+166*(v-.5)+rng.uniform(-31,30)
   y=ridge(x)+61*row-39+rng.uniform(-87,73)
   k=(.53+.53*rng.random()+row*.25)*(1-S(x,762,1057))
   a=rng.uniform(-.58,.89)+.24*sin(t*9+j)
   hue=rng.randrange(3)
   if -220<y<1180 and k>.035:
    if not enter:a-=.49
    petal(c,x,y,k,a,row+hue,v*4+j*7)
 for j in range(8):
  x=138*j+68*sin(5*j+3*v)-49+73*v
  y=ridge(x)+73*cos(1.8*j+4*v)
  size=(76+68*sin(j*23.2)**2)*(1-S(x,835,1091))
  if -160<y<1080 and size>1:
   bloom(c,x,y,size,.76+.24*sin(j*17)**2,t,j+.78*v)
 for j in range(112):
  x=rng.uniform(-285,1037)+125*v
  y=ridge(x)+rng.uniform(-301,263)
  if -150<y<1040:
   goldleaf(c,x,y,rng.uniform(.3,1.55),j+3.7*v,j*3+8*v,j)
 # The first head contracts onto the gilt flower, at the same screen centre.
 if enter and v<.54:
  u=S(v,.034,.478)
  x=269-185*(1-u);y=693+514*(1-u)
  with at(c):
   c.push_group();bloom(c,x,y,226-118*u,1,t,.79*(1-u))
   c.pop_group_to_source();c.paint_with_alpha(1-S(v,.37,.54))

def insert(data,w,h,t):
 from capital_city import goldleaf
 raw=bytearray(data)
 arr=np.frombuffer(raw,np.uint8).reshape(h,w,4)
 arr[:,:,[0,2]]=arr[:,:,[2,0]]
 frame=cairo.ImageSurface.create_for_data(raw,cairo.FORMAT_RGB24,w,h)
 c=cairo.Context(frame)
 c.scale(w/1600,h/900)
 c.set_line_join(cairo.LINE_JOIN_ROUND);c.set_line_cap(cairo.LINE_CAP_ROUND)
 enter=t<172.65
 ridge,edge,v=pass_flowers(c,t,enter)
 with at(c):
  # A short feather beneath the petal bank keeps the fixed woodcut from showing a rule.
  c.identity_matrix()
  c.set_source_surface(print_layer(w,h))
  if 0<v<1 and min(y for x,y in edge)<1045 and max(y for x,y in edge)>-145:
   m=cairo.ImageSurface(cairo.FORMAT_A8,w,h)
   a=cairo.Context(m);a.scale(w/1600,h/900)
   a.set_operator(cairo.OPERATOR_SOURCE)
   for j in range(19):
    closing=1110 if enter else -200
    boundary=[(x,y+(-1 if enter else 1)*(9-j)*13) for x,y in edge]
    path(a,boundary+[(916,closing),(-20,closing)])
    a.set_source_rgba(1,1,1,S(j,-1,18));a.fill()
   c.mask_surface(m)
  elif (enter and ridge(270)<0) or (not enter and ridge(270)>900):
   c.paint()
 if 0<v<1:cover(c,ridge,v,t,enter)
 # A handful of petals close to the lens pass through the lower foreground.
 for j in range(29):
  u=lin(t,170.7+j*.086,172.2+j*.086)
  if 0<u<1:
   x=-144+1302*u+64*sin(j*13+4*u)
   y=1046-580*u+129*sin(3*u+j*13)
   goldleaf(c,x,y,(.32+1.31*sin(j*11)**2)*sin(u*pi)**.56,j*4+3*u,j+6*u,j)
 frame.flush()
 arr[:,:,[0,2]]=arr[:,:,[2,0]]
 arr[:,:,3]=255
 return bytes(raw)
