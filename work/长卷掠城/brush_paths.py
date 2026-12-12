"""Full-size ink boundaries, in writing order. Each cross section runs from one edge of the brush to the other."""
from ink import *
# A stroke is keyed by its first and last exposure in frames. The two sides
# are separate curves, so a hook can gather ink before the other edge turns.
LINES=[
 [ # 上 — head held high, wrist released at lower left
 (47.0,51.3,[(196,197,197,197),(188,209,236,246),(191,255,274,269),(187,328,265,319),(180,416,243,407),(164,514,214,499),(159,555,190,544),(166,565,188,553),(179,557,179,557)]),
 (49.2,53.7,[(202,398,202,398),(235,375,239,417),(291,346,288,388),(305,344,324,380),(336,363,323,380),(303,379,305,380),(264,392,264,392)]),
 (50.5,57.5,[(39,587,39,587),(88,556,66,604),(146,516,114,626),(211,483,174,580),(273,472,244,529),(310,464,337,509),(337,474,352,517),(366,490,389,534),(420,499,420,499)])],
 [ # 下 — enter sideways and finish with a hanging needle
 (48.3,53.6,[(304,276,304,276),(331,291,317,320),(398,265,382,349),(486,230,479,302),(528,214,538,273),(552,204,576,251),(583,205,584,229),(603,214,603,214)]),
 (51.2,56.9,[(452,272,452,272),(460,289,513,284),(466,347,539,308),(441,456,510,415),(414,576,475,548),(396,665,432,652),(401,695,420,675),(385,762,385,762)]),
 (53.0,56.8,[(506,362,506,362),(546,360,515,393),(587,377,540,434),(609,402,588,461),(604,432,608,462),(612,476,612,476)])],
 [ # 五 — one deep counter, a folded third stroke and the big sweep
 (46.8,52.3,[(562,263,562,263),(597,266,618,315),(708,222,696,303),(818,194,796,267),(863,186,867,254),(877,188,880,249),(921,205,902,242),(931,215,931,215)]),
 (50.7,55.6,[(730,235,730,235),(740,264,782,250),(720,345,830,281),(682,467,772,435),(627,570,691,550),(584,641,623,623),(562,657,562,657)]),
 (52.7,58.2,[(588,426,588,426),(612,419,629,467),(721,363,707,441),(816,320,793,405),(859,291,838,385),(897,298,819,419),(940,338,798,479),(913,399,786,536),(828,532,769,572),(766,602,748,588),(741,614,741,614)]),
 (54.4,62.6,[(407,733,407,733),(470,672,479,703),(592,609,568,695),(680,564,708,632),(812,507,823,594),(869,492,908,561),(930,497,961,550),(969,507,985,550),(1018,525,999,541),(1021,540,1021,540)])],
 [ # 千 — right-to-left flick above a falling vertical
 (50.6,54.5,[(1141,134,1141,134),(1128,183,1203,191),(1096,213,1207,228),(1021,273,1137,267),(980,310,1049,301),(953,324,980,324),(919,332,919,332)]),
 (52.1,56.7,[(904,433,904,433),(930,431,946,482),(1045,385,1044,448),(1127,343,1149,408),(1174,329,1170,389),(1195,342,1192,359),(1210,352,1210,352)]),
 (54.0,60.5,[(1053,274,1053,274),(1064,291,1117,275),(1064,351,1152,298),(1036,506,1110,461),(1015,588,1071,599),(992,699,1027,687),(975,724,1002,717),(969,793,969,793)])],
 [ # 年 — a short upper cluster and an open, flung-out crossbar
 (51.9,55.7,[(1335,169,1335,169),(1331,203,1372,188),(1296,260,1392,216),(1268,302,1344,291),(1239,341,1280,338),(1191,369,1191,369)]),
 (53.4,56.9,[(1316,270,1316,270),(1346,262,1335,315),(1436,224,1427,278),(1471,220,1467,265),(1504,243,1488,251),(1451,269,1451,269)]),
 (54.9,58.2,[(1264,360,1264,360),(1303,345,1299,388),(1393,319,1390,363),(1449,302,1446,346),(1478,324,1465,332),(1434,348,1434,348)]),
 (55.5,58.9,[(1251,352,1251,352),(1257,378,1293,359),(1246,423,1310,377),(1234,483,1284,454),(1250,483,1250,483)]),
 (56.3,61.7,[(1130,475,1130,475),(1153,486,1154,523),(1211,454,1200,512),(1325,417,1301,477),(1432,377,1427,445),(1496,370,1502,428),(1520,372,1539,414),(1550,380,1572,421),(1580,401,1552,422),(1531,431,1531,431)]),
 (57.5,63.3,[(1378,254,1378,254),(1386,271,1439,264),(1374,353,1449,300),(1346,472,1409,440),(1336,573,1389,553),(1333,641,1359,636),(1345,668,1356,644),(1357,658,1358,658)])]
]
CENTRES=[(203,435),(470,456),(776,461),(1078,438),(1362,405)]
# Horizontal compression, height, roll, side-bearing, vertical baseline.
POSE=[(.965,.972,-.08,-15,33),(.87,.918,.076,-4,20),(.955,.975,-.028,0,27),(.91,.95,-.06,7,19),(.928,.96,.12,11,34)]
# Fine dry brush streaks are generated in the same coordinates as the two edges.
@lru_cache(None)
def rails(i,j):
 nodes=np.array(LINES[i][j][2],float)
 # Non-uniform intervals approximate the speed of the wrist.
 lengths=np.linalg.norm(np.diff(nodes.reshape(-1,2,2),axis=0),axis=2).mean(1)
 times=np.r_[0.,np.cumsum(np.maximum(lengths,21.)**.71)]
 times/=times[-1]
 from scipy.interpolate import CubicHermiteSpline
 d=np.gradient(nodes,times,axis=0)
 path=CubicHermiteSpline(times,nodes,d*.86,axis=0)
 p=np.linspace(0,1,105)
 blade=path(p).reshape(-1,2,2)
 middle=blade.mean(axis=1,keepdims=True)
 thickness=[(.95,.93,1),(.97,.91,.96),(.95,.89,.86,1.05),(.96,.92,.95),(.92,.94,.89,.83,.94,.86)][i][j]
 return p,middle+thickness*(blade-middle)

@lru_cache(None)
def cuts(i,j):
 p,pair=rails(i,j)
 seed=1138+271*i+19*j
 rng=np.random.default_rng(seed)
 delta=pair[:,1]-pair[:,0]
 mid=pair.mean(axis=1)
 tangent=np.gradient(mid,axis=0)
 tangent/=np.maximum(1.e-5,np.linalg.norm(tangent,axis=1,keepdims=True))
 def filament(bias,wobble):
  bend=bias+wobble*np.sin(p*9+rng.uniform(0,6))+.005*rng.standard_normal(len(p))
  return pair[:,0]+delta*bend[:,None]
 def ribbon(bias,start,end,width,bend,rough):
  a=int(104*start);b=min(105,max(a+3,int(105*end)))
  s=filament(bias,bend)[a:b]
  wid=(np.sin(np.linspace(0,pi,b-a))**.53)*(width*(1+rough*rng.random(b-a)))
  q=delta[a:b];dr=q/np.maximum(1,np.linalg.norm(q,axis=1,keepdims=True))
  return a,s-dr*wid[:,None],s+dr*wid[:,None]
 strips=[]
 # The body has a sawtooth edge at bristle scale.
 left,right=pair[:,0].copy(),pair[:,1].copy()
 for side in (left,right):
  side+=rng.standard_normal(side.shape)*1.22
  side+=tangent*rng.standard_normal((len(p),1))*2.26
 strips.append(('body',(0,left,right)))
 for side in (0.,1.):
  for k in range(12):
   a=rng.random()*.81
   strips.append(('hair',ribbon(side+rng.uniform(-.125,.125),a,a+rng.uniform(.08,.51),rng.uniform(.15,1.44),.025,.47)))
 # Separate bundles of fibres reveal the underlying ink where the wrist lifts.
 for k in range(64):
  a=rng.uniform(.02,.86)
  if k<13:a=rng.uniform(.38,.83)
  bias=rng.uniform(.03,.96)
  if k<12:bias=rng.choice([.09,.23,.81,.95])+rng.uniform(-.052,.052)
  end=a+rng.uniform(.07,.33) if k>13 else rng.uniform(.82,1.)
  kind='split' if k<9 else 'dry' if k<24 else 'silk'
  width=rng.uniform(.69,3.58) if k<9 else rng.uniform(.22,1.15)
  strips.append((kind,ribbon(bias,a,end,width,.014,.63)))
 # Broken, parallel tails go beyond the wet tip. The long sweeps have the longest threads.
 for k in range(10):
  a=rng.integers(65,85)
  end=pair[a:,0]+delta[a:]*rng.uniform(.11,.94)
  length=len(end)
  u=np.linspace(0,1,length)
  tip=mid[-1]-mid[-9]
  normal=np.array([-tip[1],tip[0]])/(np.linalg.norm(tip)+.1)
  end=end+(u**2)[:,None]*(tip*rng.uniform(.03,.72)+normal*rng.uniform(-15,15))
  widths=(.28+np.sin(pi*u)**.4)*rng.uniform(.25,1.4)
  strips.append(('hair',(a,end-normal*widths[:,None],end+normal*widths[:,None])))
 return [(k,(a,lo.tolist(),hi.tolist()))for k,(a,lo,hi) in strips]

def visible(section,q):
 start,lo,hi=section
 end=1+round(q*104)-start
 if end<2:return []
 return lo[:end]+hi[:end][::-1]
