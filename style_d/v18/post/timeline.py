'''Frame numbers refer to V18, zero based. All movement is bound to a single take.'''
from compositor import *

def protect(f):
 return any(a<=f<=b for a,b in [(224,231),(1226,1234),(1540,1556),(1657,1658),(1773,1780),(1840,1842),(2091,2094),(2306,2309)])

def grade(q):
 f=q.f
 if f<810: q.tone=[.47,1.028,.25,.36];v=8
 elif f<1500:q.tone=[.58,1.021,-.3,.53];v=11
 elif f<1971:q.tone=[.62,1.028,.55,.05];v=13
 elif f<2136:q.tone=[.36,1.014,.31,.05];v=7
 elif f<2306:q.tone=[.9,1.062,.46,.24];v=14
 elif f<2561:q.tone=[.52,1.035,.43,.04];v=11
 elif f<2838:q.tone=[.85,1.058,.22,-.05];v=12
 else:q.tone=[.49,1.05,-.54,.46];v=7
 q.shade-=v*EDGE

def arena(q,f):
 if f<48:
  q.specks(1,0,46,45,SUN,.72,(.43,-.24),.61,blurred=True)
  if f<=15:q.glint(160,50,ICE,.54*sin(f*.2),11,.48)
  if 16<=f<=43:q.rush(16,43,202,62,WHITE,45,.47,True)
 if 50<=f<=105 or 130<=f<=181 or 212<=f<=223:
  q.bloom('fire',FIRE,63)
  q.specks(4,51,104,72,GOLD,.93,(3.8,-1.7),.58,(0,0,310,134),.73)
  q.specks(8,132,178,79,GOLD,.98,(4.9,-1.4),.75,(0,0,320,134),.87)
  q.spray(89,176,68,93,GOLD,13,.16,15,arc=2*pi)
  q.kick(90,4,2,6);q.shock(89,176,68,133,9,1,4.8,SUN,25)
  q.spray(153,178,79,84,FIRE,11,.2,16,-.57,3.6,scale=1.14)
  q.kick(155,4,1,6)
  if f>=218:q.spot(155,69,72,51,GOLD,(f-217)*10)
 if 179<=f<=211:
  q.specks(12,180,211,41,SUN,.51,(-2.4,.35),.53,(0,40,320,92),1.7)
 if 248<=f<=292:
  x,y=track(f,[(248,160,92),(256,160,91),(269,160,83),(278,160,60),(291,160,56)])
  g=window(f,248,292,6);q.spot(x,y,30,39,PURPLE,g*65);q.bloom('violet',PURPLE,53*g,np.exp(-((X-x)/26)**2))
  q.glint(x,y,(198,150,255),g*(.5+.44*cos((f-253)*.34)),21,0)
  q.spray(251,160,92,66,(209,157,255),6,.18,15,arc=pi*1.13)
 if 291<=f<327:
  q.bloom('fire',FIRE,38);q.kick(292,1,-4,6);q.shock(292,160,56,173,9,.83,4,PURPLE,26)
  if f>303:q.bloom('violet',PURPLE,86,abs(X-160)<20)
 if 350<=f<=417:q.bloom('violet',PURPLE,64*window(f,350,417), ((X-178)**2+(Y-64)**2<130**2).astype('f'))
 if 360<=f<=388:
  q.spray(363,188,58,81,PURPLE,11,.13,15,.2,2*pi);q.kick(363,4,-2,6);q.shock(363,188,58,153,10,1,5,PURPLE,47)
 if 418<=f<=443:
  q.spray(419,175,57,118,SUN,11,.29,17,-1.96,2*pi);q.shock(419,175,57,135,10,.96,5,GOLD,33);q.kick(419,-6,3,7)
  q.spot(175,57,73,69,GOLD,60*window(f,418,433,3))
 if 450<=f<=488:
  q.bloom('fire',GOLD,65,np.clip((Y-69)/33,0,1))
  q.spray(456,165,125,70,GOLD,10,.48,13,-2.74,.94,scale=.73,spread=42,delay=4)
 if 486<=f<496:q.glint(160,61,CYAN,.68*window(f,486,495,4),23)

def sea(q,f):
 q.strokes(494,14,160,99,209,42,ICE,11,1.1)
 if 493<=f<=532 or 566<=f<=598 or 614<=f<=684:
  g=window(f,493,532,8)+window(f,566,598,9)+window(f,614,684,14)
  xx=151 if f<=598 else 69
  q.bloom('white',(156,236,255),g*48,np.exp(-((X-xx)/92)**2-((Y-78)/45)**2))
 q.specks(110,494,556,95,ICE,.65,(1.6,.72),.89,blurred=True)
 if f<558:
  q.kick(494,1,-6,9);q.shock(494,160,97,176,13,.35,7,CYAN,50)
  q.spray(493,160,94,215,ICE,12,.61,27,-pi/2,2.69,scale=1.35,power=.97,mode='drop',spread=30,delay=6)
  q.spray(510,148,75,142,CYAN,11,.65,21,-pi/2,2.8,mode='drop',spread=86,delay=5)
  q.spray(540,149,71,158,ICE,9,.44,21,-1.3,2.32,mode='drop',spread=100,delay=7)
  q.spot(158,102,132,57,CYAN,47*window(f,493,526,8))
 if 558<=f<=603:
  q.spray(572,111,71,156,ICE,8,.56,20,-1.01,1.78,mode='drop',spread=90,delay=7,wind=2.2)
  q.specks(551,561,602,102,ICE,.74,(3.25,1.2),1.1,blurred=True)
  q.spot(134,84,132,72,(109,224,255),48*window(f,570,600,8))
 if f>=604:
  for i,x,y in [(611,7,82),(624,61,63),(635,89,63),(647,102,69),(661,65,74),(676,30,76)]:
   q.spray(i,x,y,81,ICE,6.55,.45,18,-.91,1.77,scale=1.23,power=1.16,mode='drop',spread=58,delay=5,wind=1.05)
  q.specks(12,626,699,60,(190,240,255),.62,(3.,.45),1.76,(0,0,220,134),blurred=True)
  q.spot(57,74,136,94,(108,211,255),45*window(f,611,694,21));q.kick(644,-3,1,6)
  q.spray(647,118,81,26,SUN,6,.43,19,-1.05,2.6,scale=1.15,power=.9,mode='ice',spread=40)

def chains(q,f):
 if f<833:
  q.shade-=12*EDGE*window(f,803,835,9);q.bloom('violet',PURPLE,44*window(f,809,831))
 if 826<=f<890:
  q.kick(831,0,5);q.kick(842,1,6);q.shock(842,80,110,143,11,.24,4,PURPLE,38);q.shock(842,230,108,138,11,.25,4,GOLD,35)
  for x in [79,232]:q.spray(842,x,108,65,SUN,6,.38,15,arc=3.2,seed=842+x)
  q.specks(14,833,888,70,GOLD,.62,(.53,-.85),.69)
 if 888<=f<901:q.spray(888,141,101,62,ICE,9,.51,13,-2,2.7,mode='drop');q.kick(890,2,3,5)
 if 906<=f<954:q.specks(919,906,953,37,SUN,.61,(-.81,-.42),.86,blurred=True)
 if 965<=f<=1009:q.bloom('fire',GOLD,42*window(f,965,1009,7));q.specks(111,964,1007,71,GOLD,.82,(.53,1.88),.61,slope=1)
 if 1013<=f<=1056:
  q.strokes(1022,10,152,99,154,105,SUN,7,.93)
  q.shade-=9*window(f,1015,1021,3)
  q.kick(1022,5.5,7,9);q.shock(1022,152,99,175,10,.87,8,GOLD,46)
  q.spray(1022,152,99,159,GOLD,16,.48,24,-1.68,4.12,scale=1.15,power=1.19)
  q.spray(1023,152,99,97,FIRE,10,.52,21,arc=pi*2,scale=1.14,mode='ice')
  q.spray(1041,151,90,95,SUN,14,.32,14,.34,2.5)
  if f>=1022:
   x,y=track(f,[(1022,152,99),(1042,150,90),(1048,68,85),(1055,-42,85)])
   q.spot(x,y,76,63,FIRE,64+21*cos((f-1022)*.42));q.bloom('gold',SUN,51);q.glint(x,y,GOLD,.79*window(f,1022,1028,2),33,-.6)
 if 1056<=f<=1098:
  q.bloom('gold',GOLD,72);q.spray(1066,206,80,97,GOLD,10,.37,14,-2.1,3.3);q.kick(1067,4,2)
  q.spray(1080,190,72,108,FIRE,11,.36,18,-1.45,2*pi,scale=1.1);q.shock(1080,191,72,143,9,1,5,GOLD,25)
 if 1100<=f<=1157:
  q.bloom('blue',CYAN,83*window(f,1102,1155),np.clip((X-44)/55,0,1));q.specks(567,1106,1156,48,ICE,.66,(2.9,-.69),.54,(52,7,254,121),1.05)
 if 1152<=f<=1171:
  q.shock(1153,208,56,159,11,.95,7,CYAN,32);q.spray(1153,208,56,148,GOLD,16,.57,20,arc=pi*2,mode='ice',scale=1.19);q.kick(1153,6,-3)
 if 1161<=f<1210:
  q.bloom('fire',FIRE,44*window(f,1161,1172));q.spray(1205,49,85,79,GOLD,14,.4,8,-.92,3.6);q.kick(1205,4,6)
 if 1209<=f<1226:
  q.strokes(1213,12,126,69,106,101,CYAN,11,1.32);q.strokes(1213,12,193,69,115,109,PURPLE,11,1.43,610)
  g=window(f,1209,1228,4);q.shade-=13*g*EDGE
  q.spot(125,70,81,57,CYAN,57*g);q.spot(192,70,80,52,PURPLE,71*g)
  for x,c,d in [(126,CYAN,-pi/2),(193,PURPLE,pi/2)]:
   q.shock(1213,x,69,119,13,1.09,7,c,16,.37);q.spray(1213,x,70,84,c,12,.11,15,d,4.6,power=.77,seed=x)
  q.kick(1213,-3,-2,6)
 if 1235<=f<1259:q.spray(1236,82,113,83,ICE,9,.48,14,-1.52,3,mode='drop',spread=72);q.kick(1237,0,4,6)
 if 1261<=f<=1318:
  q.bloom('violet',PURPLE,59*window(f,1263,1301));q.rush(1275,1300,0,0,PURPLE,68,.75,True);q.spray(1301,246,95,57,SUN,7,.32,17,-1.7,2.52)
 if 1320<=f<=1380:q.specks(92,1322,1378,34,SUN,.62,(.36,-.92),.8,(86,3,207,125),blurred=True)
 if 1430<=f<=1499:q.rush(1440,1499,0,0,ICE,39,.44,True)

def abyss(q,f):
 if (1500<=f<1522) or (1590<=f<=1611):
  x,y=track(f,[(1500,80,23),(1512,84,14),(1521,86,13)]) if f<1522 else (160,28)
  t=f-1500 if f<1522 else f-1590;a=1.0 if f>=1590 else .72;g=window(t,0,21,5)
  q.shade-=14*g*EDGE;q.spot(x,y,74*a,42*a,PURPLE,g*30)
  dx=X-x;dy=Y-y;factor=g*np.exp(-(dx**2+dy**2)/(55*a)**2)*.104
  q.dist=cv.merge((-dy*factor,dx*factor))
  for k,(u,v,r,b,l,j,h,i,o) in enumerate(seeds(513,99)):
   angle=6.28*u+.064*t;radius=(12+83*r)*(1-.021*t)*a
   p=x+radius*cos(angle);w=y+radius*.52*sin(angle)
   cv.line(q.ink,loc(p,w),loc(p+radius*.07*sin(angle),w-radius*.036*cos(angle)),col((196,120,255),g*(.12+.76*b)),1+int(v*2),cv.LINE_AA)
 if 1522<=f<1540:
  g=window(f,1522,1541,5);q.shade-=EDGE*g*11;q.bloom('green',JADE,g*139);q.spot(154,107,91,25,JADE,41*g)
  q.spray(1526,155,109,68,JADE,4,.19,15,-1.58,2.4,spread=90,mode='ice',scale=.72)
 if 1557<=f<1590:
  g=window(f,1557,1592,5);q.spot(146,115,174,42,FIRE,37*g);q.bloom('fire',RED,g*80);q.kick(1563,2,3,8)
  q.specks(21,1559,1589,148,FIRE,1.1,(1.15,-2),.79,(0,32,320,102),.54)
 if 1612<=f<=1656:
  q.specks(915,1612,1656,61,SUN,.64,(1,2),.69);q.bloom('gold',GOLD,74*window(f,1623,1656));q.shock(1642,204,51,98,9,.86,4,GOLD,38);q.kick(1642,-4,3,6)
 if 1659<=f<=1704:
  q.spray(1659,144,55,161,JADE,16,.51,24,-1.44,2*pi,mode='ice',scale=1.68);q.kick(1659,6,1,7)
  q.spray(1660,144,55,123,GOLD,11,.24,19,-1.61,pi*2,scale=.94);q.shock(1659,144,55,168,10,.91,7,SUN,40)
  q.bloom('fire',GOLD,56*window(f,1672,1701))
 if 1705<=f<1773:q.specks(415,1714,1771,63,(204,159,255),.66,(.38,-.52),.7,blurred=True)
 if 1781<=f<1826:
  g=window(f,1781,1826,6);q.bloom('gold',GOLD,g*88);q.bloom('blue',CYAN,g*51);q.shade-=g*EDGE*9
  q.specks(34,1781,1822,74,SUN,.96,(.27,-1.35),.66,(52,0,210,134),.63)
 if 1826<=f<=1863:
  q.bloom('green',JADE,126*window(f,1830,1862));q.bloom('wall',RED,49*window(f,1844,1862));q.kick(1836,2,5,7)
  q.spray(1843,159,74,64,JADE,9,.15,11,arc=pi*1.6,mode='ice');q.shock(1856,160,57,124,9,1,5,GOLD,30)
  q.spray(1856,160,57,101,SUN,12,.19,10,arc=2*pi);q.kick(1856,-5,0,6)
 if 1864<=f<=1898:
  q.bloom('gold',GOLD,73*window(f,1864,1879));q.spray(1867,169,46,105,GOLD,13,.31,16,-1.76,4.6)
  q.shock(1886,154,91,202,12,.41,7,ICE,41);q.kick(1886,0,5)
 if 1899<=f<1916:
  q.bloom('green',JADE,100);q.glint(174,60,JADE,window(f,1906,1915)*.76,19,.21)
 if 1916<=f<=1970:
  q.spot(161,110,131,49,SUN,52*window(f,1916,1942,6));q.bloom('gold',SUN,47*window(f,1921,1943));q.kick(1922,0,4,7)
  q.spray(1918,160,116,124,SUN,9,.12,24,arc=2.62,spread=84,delay=7);q.specks(40,1937,1970,61,ICE,.66,(.4,1.75),.72,slope=.65)
 if 1971<=f<2091:
  q.specks(72,1971,2091,68,ICE,.62,(-.48,.71),.59);q.bloom('gold',GOLD,49*window(f,2024,2090))
  q.shock(2025,160,100,161,12,.48,5,SUN,43);q.kick(2025,1,4,6);q.spray(2025,160,112,88,GOLD,9,.26,18,arc=2.59,spread=60)
 if 2095<=f<2136:q.specks(113,2095,2135,38,WHITE,.61,(.27,.71),.53)

def chase(q,f):
 if f<2221:
  q.specks(2143,2136,2218,74,ICE,.64,(-.74,.82),.76,slope=.65)
  q.shade-=EDGE*window(f,2146,2218,12)*16
  q.spot(205,19,67,29,(157,142,255),window(f,2148,2180,10)*33)
  q.bloom('wall',RED,76*window(f,2166,2183,4));q.spray(2171,263,83,62,FIRE,9,.34,12,arc=3.26);q.kick(2171,4,-2,6)
  q.bloom('wall',RED,61*window(f,2195,2220,6))
 if 2221<=f<=2305:
  # Red seal gives way to the cool wake from screen left.
  q.bloom('wall',RED,54*window(f,2221,2305),np.clip((X-46)/136,0,1));q.specks(2221,2221,2254,50,FIRE,.76,(1.3,-.54),.62)
  q.spot(249,74,61,61,RED,43*window(f,2241,2304,8));q.spot(57,74,105,84,ICE,54*window(f,2247,2274,6))
  q.rush(2247,2292,0,0,ICE,125,.82,True)
  q.spray(2251,7,113,69,ICE,10,.36,15,-.42,1.46,spread=31,wind=4,mode='drop')
  if f>=2278:
   x,y=track(f,[(2278,87,64),(2286,97,62),(2294,93,61),(2304,111,61),(2305,200,70)])
   q.spot(x,y,54,45,SUN,66*window(f,2279,2306,7));q.glint(x,y,WHITE,.73*window(f,2296,2306,6),14,.18)
   q.shade-=16*window(f,2297,2305,3)*EDGE
 if 2310<=f<2334:
  q.strokes(2310,11,211,73,172,149,WHITE,9,1.32)
  q.kick(2310,-7,4,10);q.shock(2310,211,73,227,12,.98,9,ICE,51)
  q.spray(2310,207,72,170,SUN,14,.37,18,0,2*pi,scale=1.22,power=1.14)
  q.spray(2311,211,72,94,RED,12,.45,17,.3,4.5,mode='ice',scale=1.37)
  q.spot(211,73,96,67,SUN,78*window(f,2310,2321,3))
 if 2331<=f<2366:
  q.spot(160,56,41,152,SUN,55*window(f,2332,2347));q.bloom('white',SUN,85*window(f,2332,2365),np.clip(1-abs(X-156)/107,0,1))
  q.spray(2332,161,113,92,GOLD,10,.24,23,-pi/2,1.35,scale=.81,spread=18)
  q.rush(2333,2364,160,27,WHITE,77,.81)
 if 2366<=f<2445:
  q.rush(2367,2440,159,66,ICE,102,.78)
  q.bloom('white',ICE,69*window(f,2395,2439,9),np.clip((Y-44)/22,0,1))
  for i in (2411,2424,2434):
   q.shock(i,160,79,172,8,.49,4.2,ICE,33);q.spray(i,161,79,86,ICE,19,.07,9,0,pi*2,.64,1.41,1.1,'ice',48);q.kick(i,0,4,5)
 if 2445<=f<2504:
  q.bloom('white',ICE,77*window(f,2464,2495),abs(Y-65)<14)
  q.rush(2447,2477,0,0,ICE,69,.58,True)
  q.shock(2486,191,65,107,12,1.01,6.8,ICE,55);q.glint(192,65,WHITE,window(f,2485,2496,4)*.94,25,0)
  q.spray(2487,192,65,65,ICE,9,.11,13,arc=pi*2,mode='ice')
 if 2504<=f<2561:
  q.specks(2504,2504,2559,41,ICE,.63,(-1.96,1.14),.62,slope=.81)
  q.bloom('blue',CYAN,49*window(f,2513,2559,10),np.exp(-((X-126)/55)**2))
 if 2561<=f<2604:
  x,y=track(f,[(2561,100,81),(2565,130,66),(2569,138,74),(2573,177,60),(2577,164,58),(2581,191,51),(2585,193,46),(2589,172,40),(2593,166,33),(2597,153,38),(2601,102,78)])
  # Weighted light centroid follows the spinning shard within the keyframed gate.
  r,g,b,l=q.img;mask=np.clip((g+b-2*r-24)*.035,0,1)*np.clip((l-105)/80,0,1)*np.exp(-((X-x)/28)**2-((Y-y)/18)**2)
  mass=mask.sum();x=(np.sum(mask*X)+2*x)/(mass+2);y=(np.sum(mask*Y)+2*y)/(mass+2)
  q.spot(x,y,25,17,CYAN,68*window(f,2561,2603));q.glint(x,y,CYAN,.84*window(f,2588,2598),9,.39)
 if 2601<=f<2634:
  q.spot(79,85,22,16,CYAN,49*window(f,2604,2633,7));q.specks(232,2602,2633,51,ICE,.61,(-.72,.44),.52)

def snow(q,f):
 if f<=2659:
  q.bloom('white',SUN,96*window(f,2634,2659));q.rush(2636,2659,0,0,ICE,80,.56,True)
  q.spot(206,95,96,25,SUN,59*window(f,2641,2658,6))
 if 2655<=f<2676:
  q.strokes(2656,17,183,98,127,21,ICE,12,1.14)
  q.shock(2655,183,98,119,17,.215,4.5,ICE,63)
  for i in (2656,2662):q.spray(i,183,94,101,ICE,13,.23,15,0,pi*2,.175,1.06,1,'drop',16)
  q.shade-=7*window(f,2669,2676,3)
 if 2676<=f<2698:
  q.strokes(2676,17,158,108,234,49,WHITE,14,1.5)
  q.shock(2676,158,108,214,16,.255,8,ICE,68);q.kick(2676,1,-8,10)
  q.spray(2676,154,108,168,ICE,15,.43,22,0,pi*2,.335,1.58,1.32,'ice',36)
  q.spray(2677,158,109,132,(197,225,255),9,.42,21,-pi/2,pi,scale=1.13,power=1.12,mode='drop',spread=64,delay=4)
  q.spot(158,108,144,34,ICE,72*window(f,2676,2697,5))
  # Wind-driven snow on the ground, never in the sky.
  t=f-2676
  for sign in [-1,1]:
   for a,b,d,e,h,m,p,_,j in seeds(289+sign,17):
    dx=(12+a*10)*t*(1-.022*t)+d*28
    q.spot(155+sign*dx,108+(b-.5)*30-t*.81,14+11*e,3+.44*t,ICE,25*window(f,2676,2696,6))
 if 2698<=f<=2733:
  q.specks(2711,2698,2733,74,ICE,.91,(2.5,-.38),.7,(5,56,315,76),1.11)
  q.spray(2718,219,112,105,ICE,12,.41,17,-.54,1.17,scale=1.46,mode='ice',spread=41,delay=5)
  q.spot(180,55,54,43,WHITE,51*window(f,2711,2734,7))
 if 2733<=f<=2791:
  g=window(f,2733,2786,6);x,y=track(f,[(2733,101,73),(2735,98,70),(2742,102,70),(2769,99,72),(2776,98,78),(2785,116,66)])
  # Localise emission to the existing scarlet plane. Follow perspective during collapse.
  r,g0,b,l=q.img;mask=np.clip((r-g0-39)/70,0,1)*np.exp(-((X-x)/29)**2)
  q.lightmap(blur(mask,5)+broad(mask,21)*1.21,RED,87*g);q.spot(x+22,y,56,43,RED,39*g)
  q.spot(x,117,52,11,RED,52*g);q.spot(x,y,31,38,(255,92,103),110*window(f,2734,2746,3))
  q.shock(2734,99,69,89,11,1.66,6,RED,52);q.kick(2734,7,1,8)
  q.spray(2734,99,68,112,(255,111,131),10,.26,16,0,pi*2,1.24,1.07,1.2,'spark',3)
  q.glint(99,68,RED,1.1*window(f,2734,2743,3),23,pi/2)
  q.spray(2736,119,114,53,ICE,10,.36,17,-.42,.89,1.1,.88,.9,'ice',15,4)
  q.strokes(2734,12,98,69,66,142,(255,152,183),9,1.26)
  if f>=2774:
   q.specks(129,2774,2791,73,RED,.88,(.42,-1.21),.83,(75,0,76,128),.56)
 if f>=2790:
  q.specks(2712,2790,2856,61,ICE,.57,(-.43,.58),.61,blurred=True)
  q.spot(85,98,37,23,CYAN,31*window(f,2790,2813,7))

def dawn(q,f):
 t=f-2869;g=smooth(t/40);q.specks(173,2861,3022,83,SUN,.89,(.36,-.39),.74,blurred=True)
 if g<=0:return
 r,h,b,l=q.img;m=np.clip((r-200)/40,0,1)*np.clip((h-160)/53,0,1)*np.clip((r-b-11)/46,0,1)*(Y<75)*(X<141)
 mass=m.sum();x=(np.sum(m*X)+53*66)/(mass+53);y=(np.sum(m*Y)+53*46)/(mass+53)
 q.spot(x,y,104,76,SUN,61*g);q.spot(x,y,36,32,(255,233,184),73*g);q.spot(x,112,34,16,SUN,37*g)
 q.bloom('gold',SUN,g*47,np.clip(1-X/200,0,1))
 # Broad shafts, modulated by occlusion from the original buildings.
 dx=X-x;dy=Y-y;ang=np.arctan2(dy,dx);rays=(.53+.23*np.sin(ang*14+t*.01)+.13*np.cos(ang*33)+.11*np.cos(ang*51-t*.025))**2
 rays*=np.exp(-((dx/152)**2+(dy/120)**2))*np.clip((dx*dx+dy*dy)/290,0,1)
 q.lightmap(rays,SUN,38*g);q.shade+=g*(2.8-6.8*np.clip((X-211)/99,0,1))

def process(i,raw):
 if protect(i):return raw
 q=FX(i,np.frombuffer(raw,dtype=np.uint8).reshape(1620,1920).copy());grade(q)
 if i<493:arena(q,i)
 elif i<708:sea(q,i)
 elif i<1500:chains(q,i)
 elif i<2136:abyss(q,i)
 elif i<2634:chase(q,i)
 elif i<2857:snow(q,i)
 else:dawn(q,i)
 return q.finish().tobytes()
