#version 330
uniform sampler2D paint;
uniform sampler2D noiseMap;
uniform vec2 size;
uniform float time;
uniform float flare;
uniform float speed;
uniform float gain;
uniform float beat;
uniform vec2 flow;
in vec2 uv;
out vec4 color;
float rnd(vec2 p){return texture(noiseMap,p/512.).r;}
vec3 rgb(vec2 p){return texture(paint,p).bgr;}
float L(vec3 c){return dot(c,vec3(.26,.62,.12));}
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
 c+=(grain-.5)*.032+(cut-.5)*.032;
 color=vec4(c*gain,1.);
}
