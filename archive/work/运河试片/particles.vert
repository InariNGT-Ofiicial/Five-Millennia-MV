#version 330
layout(location=0) in vec2 vertex;
uniform float phase;
uniform float seconds;
uniform int scene;
uniform vec2 dimension;
uniform float gust;
out vec2 loc;
out vec4 col;
float h(float n){return fract(sin(n*21.1289+427.624)*17534.392);}
void main(){
 float id=float(gl_InstanceID)+float(1201*scene),x=h(id),y=h(id+230.18),d=h(id*3.6+.72);
 float s=.5+4.*pow(d,5.);
 float t=seconds;
 vec2 a=vec2(x,y);
 float r=0.,w=1.;
 vec3 color=vec3(1.);
 float alpha=0.;
 float b=h(id*.8312+2.86);
 if(scene==0){
   a=vec2(fract(x+t*(.07+.46*d)+.017*sin(t*5.+b*43.)),fract(y-t*(.07+.31*b)+.009*cos(22.*x+t*6.)));
   color=mix(vec3(1.,.165,.025),vec3(1.,.776,.335),b);
   r=-.47+.27*sin(b*78.+t*3.);w=1.35+gust*1.9;
   alpha=(.25+.63*b)*(.73+.27*sin(x*78.+t*15.));
   if(x<.20){color=vec3(.034,.026,.025);alpha=.73;s*=1.22;}
 }else if(scene==1||scene==3){
   a=fract(a+vec2(t*(.07+.13*d)+.011*sin(t*4.+b*5.),t*(.08+.23*d)));
   color=vec3(.83,.92,1.);s*=1.25;alpha=(.10+.5*b)*(scene==1?1.:.51);
   if(scene==3)alpha*=smoothstep(.12,.39,abs(a.x-.46));
   w=1.16;r=.74;
 }else if(scene==2){
   float age=t-(.02+y*.78);
   a=vec2(.492+(x-.5)*(.112+.084*age),.498+b*.077+.01*age+1.24*age*age);
   color=mix(vec3(.52,.259,.072),vec3(1.,.82,.5),b);s=1.1+d*3.3;
   alpha=smoothstep(.0,.03,age)*(.85-.85*smoothstep(.46,.66,age));r=age*6.+b*19.;w=.56;
 }else if(scene==6){
   float age=t-y*.58+.24;
   a=vec2(.45+.22*b+age*(x-.58),.90-age*(.66+.95*d)+3.16*age*age);
   alpha=.74*smoothstep(.0,.04,age);s*=1.66;w=1.55;r=atan(6.32*age-.98,x-.5);color=vec3(1.,.93,.76);
 }else if(scene==7){
   a=fract(a+vec2(-t*.041*d,t*.02*d+.023*sin(b+t*1.8)));
   alpha=.56*(1.-smoothstep(.22,.69,abs(a.x+a.y*.61-.91)))*smoothstep(.124,.24,abs(a.x-.52));
   color=vec3(1.,.84,.54);
 }else if(scene==9||scene==10||scene==8){
   a=fract(a+vec2(-t*(.094+.21*d),-.044*t+.018*sin(b*36.+t*2.2)));
   color=vec3(1.,.774,.421);alpha=.51*b;
   if(scene==9)alpha*=smoothstep(.54,.94,a.y);
   if(scene==10)alpha*=smoothstep(.14,.28,abs(a.x-.684));
   w=1.34;r=-.28;
 }
 float sz=s*dimension.x/1280.;
 vec2 offset=mat2(cos(r),sin(r),-sin(r),cos(r))*vertex*vec2(w,1.)*sz;
 gl_Position=vec4(2.*(a+offset/dimension)-1.,0.,1.);
 loc=vertex;
 col=vec4(color,alpha);
}
