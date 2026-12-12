#version 330
in vec2 uv;
out vec4 outColor;
uniform sampler2D colorPass;
uniform sampler2D grain;
uniform float time;
uniform float phase;
uniform int scene;
uniform float finalFade;
uniform vec2 blur;
uniform float speed;
uniform float flash;
uniform float warmth;
uniform float impulse;
uniform vec2 lens;
vec3 rgb(vec2 p){return texture(colorPass,p).rgb;}
void main(){
    vec2 v=uv-vec2(.5);
    vec2 dis=blur+(uv-lens)*speed;
    vec3 c=rgb(uv)*.24;
    for(int j=1;j<=4;j++){
        float q=float(j)/4.;
        c+=(rgb(uv-dis*q)+rgb(uv+dis*q))*(.145-.02*float(j));
    }
    // Rolling halation from the hottest parts of the projected image.
    vec3 pool=vec3(0.);
    for(int i=0;i<6;i++){
        float angle=float(i)*2.39996;
        vec2 at=uv+vec2(.008,.016)*vec2(cos(angle),sin(angle))*sqrt(float(i+1));
        pool+=max(rgb(at)-.68,0.);
    }
    c+=pool*vec3(.088,.058,.037);
    vec3 hue=mix(vec3(.70,.83,1.),vec3(1.,.687,.34),warmth);
    float shade=dot(c,vec3(.22,.67,.11));
    c=mix(vec3(shade),c,.99+.04*warmth);
    c=mix(c,vec3(.975,.849,.683),flash*.47);
    c+=hue*flash*.21;
    c*=1.078+impulse*.042;
    c=mix(c,c*c*(3.-2.*clamp(c,0.,1.)),.137);
    c+=vec3(.015,.023,.028)*(1.-smoothstep(0.,.49,shade));
    c*=1.-.49*dot(v,v*vec2(1.14,1.36));
    c*=1.-.21*smoothstep(.78,1.,uv.y);
    c=clamp(c,0.,1.);
    float gr=texture(grain,gl_FragCoord.xy/512.+vec2(fract(time*31.9),fract(time*19.6))).r;
    c+=(gr-.5)*.029;
    outColor=vec4(c*finalFade,1.);
}
