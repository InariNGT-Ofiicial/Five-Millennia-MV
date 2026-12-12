"""From the train's cab through two suspension towers, into the ink on the page."""
from ink import *


def _shore(c,u,h,z):
    box(c,grad(0,-100,0,h+20,'bf7540','f5c87e','ffefbb'),-350,-340,2300,h+370)
    oval(c,'fff4b9',864,h-77,150)
    for i in range(16):
        y=h-218+i*13
        stroke(c,'ffc467',(706,y),(1021,y+2),1.4,1,.7)
    clouds(c,u,52*u,95,.94,'fff0bb',.61,76)
    clouds(c,u,104*u,240,.56,'fcefbe',.85,7)
    # The two banks sit on separate depth planes. Leave an opening along the railway.
    for layer in range(2):
        k=930/(1370-layer*390-z)
        for side in (-1,1):
            with at(c,800,h,k*side,0,k):
                for i in range(47):
                    x=65+layer*136+i*38
                    a=abs(sin(i*33.768+side+layer*67))
                    y=-(31+96*a**3+78*(i%8==3))*(1-.15*layer)
                    box(c,('e6b169','c88345')[layer],x,y,39,61-y)
                    box(c,'f9d185',x,y,12,61-y)
                    if i%8==3:
                        box(c,'aa6536',x+12,y-15,19,17)
                        stroke(c,'9c5735',(x+21,y),(x+21,y-45),2)
                    for j in range(4):
                        stroke(c,'ffdf92',(x,y+10+j*9),(x+24,y+10+j*9),2,1,.65)
    box(c,grad(0,h+20,0,920,'ffe4a2','dc9954','48635c'),-350,h+19,2300,930)
    for i in range(122):
        p=((i*31.731+u*.18)%1)**2
        x=800+(i*371.19%2100-1050)*(1+p*.24)
        y=h+22+660*p
        stroke(c,'fff2bf' if i%3 else 'a95e32',(x,y),(x+44+260*p,y-2),
               1.3+4*p,.2,.73)
    birds(c,u,840+230*u,h-127,.68,5,'774e32')


def _span(c,u,z,h,f,eye,dx):
    # Project fixed world coordinates. The near plane is inside the lowest visible sleeper.
    def P(x,y,d):
        return 800+(x-dx)*f/d, h+(eye-y)*f/d
    def strip(a,b,color,y=0):
        poly(c,color,[P(a,y,2),P(a,y,770),P(b,y,770),P(b,y,2)])
    strip(-10,10,'4a3029')
    strip(-8.1,8.1,'244648')
    for sign in (-1,1):
        strip(8*sign,9.6*sign,'972919')
        strip(7.7*sign,8*sign,'ffb550')
        strip(5*sign,5.36*sign,'db883d')
    for j in range(80):
        d=3.6*(math.floor(z/3.6)+j)-z
        if d<2:continue
        poly(c,'162934',[P(-7,0,d),P(7,0,d),P(7,0,d+1),P(-7,0,d+1)])
        line(c,'a78050',max(.7,57/d),[P(-7,0,d),P(7,0,d)])
        for s in (-1,1):
            line(c,'762820',max(1,167/d),[P(9*s,0,d),P(9*s,1.35,d)])
    for s in (-1,1):
        for a in (1.28,4.13):
            strip(s*a,s*(a+.5),'121c20',.18)
            strip(s*a,s*(a+.27),'efc681',.32)
            strip(s*a,s*(a+.072),'fff5c1',.34)
        strip(s*8.75,s*9.4,'94301c',1.33)
        strip(s*8.75,s*8.93,'ffcf73',1.4)
    # Steel portals. The inward faces and undersides sweep out of frame before clipping.
    for center in (207,71):
        d=center-z
        if d<=1:continue
        for y in (30,22,14):
            poly(c,'561f1b',[P(-10,y,d),P(10,y,d),P(10,y,d+3),P(-10,y,d+3)])
            poly(c,'b22e18',[P(-10,y,d),P(10,y,d),P(10,y+1.9,d),P(-10,y+1.9,d)])
            line(c,'ffb247',175/d,[P(-10,y+1.83,d),P(10,y+1.83,d)])
            for j in range(-9,9):
                line(c,'6f2819',85/d,[P(j,y+.1,d),P(j+1,y+1.65,d)])
        for s in (-1,1):
            def post(a,b,deep=0):
                return P(a*s,b,d+deep)
            poly(c,'65231c',[post(8.9,0),post(8.9,34),post(8.9,34,3),post(8.9,0,3)])
            poly(c,'a52e1e',[post(8.9,0),post(8.9,34),post(12,34),post(12,0)])
            poly(c,'ee4822',[post(9,0),post(9,33.9),post(10.8,33.9),post(10.8,0)])
            line(c,'ffb64b',148/d,[post(9.1,0),post(9.1,34)])
            for y in (3,12,21,30,33.7):
                line(c,'782318',235/d,[post(9,y),post(12,y)])
                line(c,'ffda81',102/d,[post(9,y+.17),post(12,y+.17)])
    for s in (-1,1):
        def top(a):
            if 71<a<207:return 6.5+26*((a-139)/68)**2
            return 4+28.5*max(0,1-min(abs(a-71),abs(a-207))/108)**2
        for j in range(95):
            a=3.4*j+3;d=a-z
            if d<2:continue
            line(c,'a7361d',max(.83,93/d),[P(9.7*s,1.3,d),P(9.7*s,top(a),d)])
        for x,y,col in ((9.7,0,'792529'),(9.67,.16,'ffb143'),(9.4,-.27,'c42819')):
            pts=[P(x*s,top(z+d)+y,d) for d in range(4,361,2)]
            for j in range(len(pts)-1):
                line(c,col,(262 if y==0 else 111)/(4+j*2)+.96,pts[j:j+2])


def rush(c,t):
    from pages import paper,stipple
    u=lin(t,270.98,272.69)
    z=280*(.74*u+.26*u*u)
    h=412+51*cos(6*u)-24*sin(9*u)
    f=840+84*sin(6.3*u)
    eye=5.9+1.25*cos(8*u)
    dx=1.55*cos(8*u)
    angle=.087*cos(10*u)-.031
    a=S(u,.755,.965)
    paper(c,t);stipple(c,t)
    if a<1:
        c.push_group()
        with at(c,800,450,1,angle):
            c.translate(-800,-450)
            _shore(c,u,h,z)
            _span(c,u,z,h,f,eye,dx)
        c.pop_group_to_source();c.paint_with_alpha(1-a)
    # Roll the two cable fans flat. Each strand keeps its own colour and phase on the page.
    b=S(u,.69,.978)
    v=t-272.69
    if u>.66:
        for k in range(28):
            pts=[]
            for j in range(37):
                x=-420+89*j-147*t%246
                y=420+19*(k-14)+116*sin(2.6*v+k*.32+x/298)+62*sin(x*.005+v*2.5+k*.21)
                q=(j-18)/18
                sx=800+2280*q
                sy=h-80+(k-13.5)*14-(460+110*k%640)*q*q+49*(k-14)*q
                pts.append((L(sx,x,b),L(sy,y,b)))
            line(c,('93251d','ca3421','cc8633','a82a1a')[k%4],2.5+11*(k%6==1),
                 pts,.86*S(u,.66,.89))
    for j in range(83):
        q=(v*.57+j*.314)%1
        xx=1816*q-83
        yy=420+81*sin(xx*.005+v*2.5)+117*sin(j*17+xx*.006)*1.16
        r=(u*1.69+j*.874)%1
        theta=j*1.788
        px,py=800+1170*r*r*cos(theta),h+814*r*r*sin(theta)
        x,y=L(px,xx,b),L(py,yy,b)
        stroke(c,Y,(x,y),(x-L(187*r*r*cos(theta),17,b),y-L(139*r*r*sin(theta),-8*cos(5*q),b)),
               2.2+j%3,0,.83*L(r,1,b))
