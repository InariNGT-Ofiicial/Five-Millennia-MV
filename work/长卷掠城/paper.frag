#version 330
uniform sampler2D paint;
uniform sampler2D noiseMap;
uniform vec2 size;
uniform float time;
uniform float flare;
uniform float speed;
uniform float gain;
uniform float beat;
uniform float scaleShot;
uniform vec2 flow;
in vec2 uv;
out vec4 color;
float rnd(vec2 p){return texture(noiseMap,p/512.).r;}
vec3 rgb(vec2 p){return texture(paint,p).bgr;}
float L(vec3 c){return dot(c,vec3(.26,.62,.12));}
float multifractal(vec2 p){
 float v=0.;
 for(int i=0;i<5;i++){
   v+=rnd(p)*pow(.54,float(i));
   p=mat2(1.84,-1.12,1.12,1.84)*p+vec2(7.19,18.71);
 }
 return v*.48;
}
void main(){
 vec2 pix=gl_FragCoord.xy;
 float fibre=rnd(pix*vec2(.32,.054));
 float paper=rnd(pix*.072)*.56+rnd(pix*.024)*.28+.16*rnd(pix*.006);
 float cut=rnd(pix);
 float grain=rnd(pix+floor(time*12.)*vec2(49.,213.));
 float d=(fibre-.5)*.71+(cut-.5)*.54+(paper-.5)*.49;
 vec2 v=uv-.5;
 vec2 p=uv+vec2(.19*d,(cut-.5)*.43)/size;
 vec2 delta=flow+(p-vec2(.54,.424))*speed;
 vec3 c=rgb(p)*.24;
 for(int j=1;j<=4;j++){
   vec2 off=delta*float(j)*.25;
   c+=(rgb(p+off)+rgb(p-off))*(.145-.02*float(j));
 }
 // Grazing light picks up edges where the black block and the gold block meet.
 vec3 bright=vec3(0.);
 for(int j=0;j<9;j++){
   float a=2.399963*float(j);
   vec2 tap=vec2(sin(a),cos(a))*(3.+float(j)*2.7)/size;
   bright+=max(rgb(p+tap)-.58,vec3(0.));
 }
 c+=bright*vec3(.046,.038,.021);
 float frame=time*30.;
#ifdef PREROLL
 if(scaleShot>0. && frame>182.5 && frame<207.5){
   float u=max(0.,(frame-186.)/22.);
#else
 if(scaleShot>0. && frame>185.5 && frame<207.5){
   float u=(frame-186.)/22.;
#endif
   vec2 s=vec2(v.x*1.78,v.y);
   float a=.65*pow(1.-u,1.2);
   s=mat2(cos(a),sin(a),-sin(a),cos(a))*s;
#ifdef PREROLL
   float k=(1.-smoothstep(.18,1.,u))*smoothstep(182.,186.,frame);
#else
   float k=1.-smoothstep(.18,1.,u);
#endif
   float f=multifractal(61.+s*vec2(6.,8.)*(1.-.83*u)+vec2(.24,u));
   float g=multifractal(s*13.*(1.-.81*u)+vec2(29.,-u*3.));
   float dens=smoothstep(.24,.83,f+.16*g)*smoothstep(.04,.71,abs(s.x))*k;
   c=mix(c,mix(vec3(.055,.125,.16),vec3(.986,.83,.49),smoothstep(.34,.69,g)),dens*.86);
   c+=vec3(.18,.122,.045)*exp(-abs(s.x)*13.)*k;
 }
 if(scaleShot>0. && (frame<86. || frame>=363.)){
   vec2 point=frame<86.? vec2(.5,.25):vec2(.72,.43);
   float emerge=frame<86.?smoothstep(18.,44.,frame)*(1.-smoothstep(62.,86.,frame)):1.;
   vec2 ray=uv-point;
   float rad=atan(ray.y,ray.x);
   vec3 sunblur=vec3(0.);
   for(int j=1;j<=12;j++)sunblur+=max(rgb(uv-ray*.057*float(j))-vec3(.6,.42,.19),vec3(0.));
   c+=sunblur*vec3(.032,.023,.012)*emerge*(.75+.19*sin(rad*21.+time)+.12*cos(rad*44.-time));
 }
 float l=L(c);
 float g=L(rgb(p-vec2(1.,1.)/size))-L(rgb(p+vec2(1.,1.)/size));
 float warmth=smoothstep(.03,.29,c.r-c.b);
 float shine=.73+.17*sin(19.*uv.x+5.*uv.y-3.*time)+.10*sin(49.*uv.x-time*9.);
 float wear=.56*cut+.44*fibre+.29*(paper-.5);
 float mark=smoothstep(.808,.974,wear);
 c*=1.+d*.147+(paper-.5)*.20;
 c+=vec3(.092,.081,.043)*mark*(.74+.34*warmth);
 c+=vec3(.95,.67,.27)*max(0.,g)*(.092+.096*warmth)*shine;
 c+=vec3(.97,.66,.34)*flare*(.35+.7*l);
 c=mix(vec3(L(c)),c,1.086);
 c*=1.04+beat*.037;
 c=mix(c,smoothstep(vec3(0.),vec3(1.),c),.177);
 c+=vec3(.004,.013,.025)*(1.-smoothstep(.05,.25,L(c)));
 c*=1.-.70*dot(v,v*vec2(.94,1.04));
 c*=1.-.44*smoothstep(.72,1.065,uv.y);
 c+=(grain-.5)*.025+(cut-.5)*.032;
 color=vec4(c*gain,1.);
}
