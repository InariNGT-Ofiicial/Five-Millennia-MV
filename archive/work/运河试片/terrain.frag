#version 330
in vec2 uv;
in float surface;
out vec4 pix;
uniform sampler2D plate;
uniform sampler2D grain;
uniform vec2 size;
uniform int scene;
uniform float phase;
uniform float time;
uniform float kick;
float sat(float x){return clamp(x,0.,1.);}
float band(float x,float r){return exp(-x*x/(r*r));}
float N(vec2 p){return texture(grain,p/512.).r;}
float f(vec2 p){return N(p)*.51+N(p*2.17-13.7)*.27+N(p*4.28)*.15+N(p*9.17)*.07;}
float ell(vec2 p,vec2 at,vec2 width){vec2 q=(p-at)/width;return exp(-dot(q,q));}
float window(float a,float b,float x){return smoothstep(a,b,x);}
vec3 amber=vec3(1.,.62,.24);
vec3 mist=vec3(.71,.8,.87);
float luma(vec3 rgb){return dot(rgb,vec3(.2126,.7152,.0722));}
void main(){
    vec2 q=gl_FragCoord.xy/size;
    float u=phase,t=time,d=surface;
    vec3 rgb=texture(plate,uv).rgb;
    float y=luma(rgb);
    float daylight=0.;
    float gleam=0.;
    float fog=0.;
    if(scene==0){
        float burn=ell(uv,vec2(.518,.58),vec2(.132,.17));
        float flame=f(uv*vec2(56.,26.)+vec2(3.*t,16.*t));
        float smoke=f(uv*vec2(6.,5.)+vec2(1.4*t,1.8*t));
        float heat=sin(t*23.)*.06+sin(t*12.37)*.14+.89;
        float light=burn*(.095+.9*pow(flame,2.4))*heat*smoothstep(.05,.29,rgb.r-rgb.b);
        rgb+=vec3(1.,.44,.09)*light;
        rgb+=vec3(.88,.30,.035)*ell(uv,vec2(.5,.814),vec2(.1,.056))*.23*f(uv*vec2(65.,380.)-vec2(t*7.,t*16.));
        rgb*=1.-.21*smoothstep(.33,.62,smoke)*band(uv.y-.12,.25);
        fog=(.34*smoothstep(.47,.77,smoke)*band(uv.y-.58,.134)+.04*smoke)*(1.-smoothstep(.16,.24,d));
        rgb+=amber*burn*(.055+.14*kick);
    }else if(scene==1){
        vec2 p=uv*vec2(9.,12.)-vec2(t*.86,t*.04);
        fog=band(uv.y-.392,.12)*smoothstep(.28,.68,f(p))*.28;
        float ripple=f(uv*vec2(110.,610.)+vec2(t*6.,t*18.));
        gleam=band(uv.x-.685,.157)*smoothstep(.47,.8,uv.y)*smoothstep(.52,.75,y)*(.45*ripple-.11);
        rgb+=vec3(.99,.859,.7)*ell(uv,vec2(.704,.083),vec2(.19,.205))*(.19+.071*sin(3.*t));
    }else if(scene==2){
        rgb+=amber*ell(uv,vec2(.045,.37),vec2(.47,.68))*(.075+.038*sin(t*4.2)+.035*kick);
        rgb*=.79+.36*smoothstep(.13,.64,y);
    }else if(scene==3){
        vec2 c=vec2(.455,.455);
        float elapsed=clamp((u-.40)/.6,0.,1.);
        vec2 cloudOffset=c+vec2(.15,-.03)*elapsed;
        float steam=ell(uv,cloudOffset,vec2(.007+.053*elapsed,.008+.057*elapsed));
        fog=steam*smoothstep(.04,.33,elapsed)*(1.-smoothstep(.69,1.,elapsed))*.25*f(uv*vec2(48.,36.)-elapsed*vec2(7.,-2.));
        float ray=ell(uv,vec2(.92,.29),vec2(.39,.36));
        gleam=ray*(1.-smoothstep(.025,.12,d))*smoothstep(.65,1.,y)*(.28*N(uv*vec2(155.,700.)+vec2(t,t*20.))-.055);
        rgb+=vec3(1.,.64,.32)*ell(uv,vec2(.11,.06),vec2(.24,.5))*.14;
        rgb+=vec3(.63,.77,.92)*ell(uv,vec2(.411,.234),vec2(.016,.008))*.24*band(u-.78,.18);
    }else if(scene==4 || scene==5){
        float x=scene==4?.936:.918;
        float h=scene==4?.235:.045;
        vec2 sun=vec2(x,h);
        daylight=ell(uv,sun,vec2(.28,.33))*.18;
        if(scene==4){
            float k=1.-smoothstep(.04,.68,u);
            // Three cloud banks at different altitudes pass the descending lens.
            for(int j=0;j<3;j++){
                float a=float(j);
                vec2 pos=(q-vec2(.50,.58))*vec2(2.,1.)*(4.8+a*1.8)/(1.+u*(1.6+a));
                float vapour=f(pos+vec2(a*219.3+u*.44,13.-u*.34));
                float mass=smoothstep(.41,.72,vapour+(.4-q.y)*.11);
                float density=sat((.93-u)*.58+.43*k)*mass;
                rgb=mix(rgb,mix(vec3(.22,.27,.32),vec3(.91,.76,.59),sat(vapour*.5+q.x-.46)),density);
            }
            rgb+=amber*smoothstep(.45,.79,y)*band(uv.x+uv.y*1.13-.98,.19)*.11;
        }else{
            float waterMask=smoothstep(.39,.72,y)*smoothstep(.05,.31,uv.y)*(1.-smoothstep(.61,.83,d));
            float sparkle=N(uv*vec2(138.,590.)+vec2(-9.*t,19.*t));
            gleam=waterMask*(sparkle-.25)*.28;
            fog=(.10+.14*f(uv*8.-t*.55))*band(uv.y-.12,.19);
        }
    }else if(scene==6){
        vec2 p=uv-vec2(.727,.47);
        float blown=clamp(.48+.35*sin(u*4.3)+.17*sin(17.*u),.07,1.);
        daylight=blown*(.47*ell(p,vec2(0.),vec2(.16,.29))+.18*band(p.y,.011)+.06*band(p.y,.091));
        gleam=smoothstep(.63,.86,y)*smoothstep(.71,.91,uv.y)*(.33*N(uv*vec2(110.,250.)-t*14.)-.12);
    }else if(scene==7){
        float side=uv.y+uv.x*1.15;
        float ray=smoothstep(.26,.77,f(vec2(side*18.+u*.65,5.7+u*.36)));
        daylight=(.095+ray*.18)*ell(uv,vec2(.816,.14),vec2(.29,.48))*(1.-.72*smoothstep(.16,.42,d));
        rgb+=amber*ell(uv,vec2(.514,.218),vec2(.17,.017))*smoothstep(.55,.68,u)*.023;
    }else if(scene==8){
        rgb+=amber*.16*ell(uv,vec2(.27,.35),vec2(.25,.38))*band(u-.44,.4);
        rgb+=vec3(1.,.84,.58)*smoothstep(.72,1.,y)*(.21*N(uv*32+t)-.04);
    }else if(scene==9){
        gleam=smoothstep(.59,.89,y)*smoothstep(.4,.78,uv.y)*(.34*N(uv*vec2(110.,510.)+t*12.)-.10);
        fog=(1.-smoothstep(.35,.65,d))*.2*smoothstep(.34,.74,f(uv*7.+vec2(t*3.,0.)));
        daylight=ell(uv,vec2(.6,.59),vec2(.4,.33))*.16;
        rgb+=vec3(.65,.36,.12)*smoothstep(.66,1.,uv.y)*smoothstep(.4,.72,f(uv*vec2(13.,8.)+vec2(t*3.,t*1.7)))*.29;
    }else{
        vec2 sun=uv-vec2(.98,.151);
        daylight=.175*ell(sun,vec2(.0),vec2(.245,.43))+.026*band(sun.y,.016);
        gleam=(1.-smoothstep(.10,.22,d))*smoothstep(.4,.65,uv.y)*smoothstep(.51,.81,y)*(.2*N(uv*vec2(87.,366.)+vec2(t,t*12.))-.058);
        rgb+=vec3(.97,.84,.62)*smoothstep(.55,.84,y)*.11;
        rgb+=amber*ell(uv,vec2(.766,.25),vec2(.014,.009))*band(u-.59,.138)*.35;
    }
    rgb=mix(rgb,mist,fog);
    rgb+=gleam*vec3(1.,.95,.86)+daylight*vec3(1.,.69,.36);
    // Keep the camera's projected sensor covered even on the leading edge of the gate.
    pix=vec4(max(rgb,0.),1.);
}
