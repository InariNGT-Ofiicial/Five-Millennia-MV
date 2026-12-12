#version 330
in vec2 coord;
out vec2 uv;
out float surface;
uniform sampler2D rangeMap;
uniform vec4 optics; // width, gate, magnification, roll
uniform vec2 axis;
uniform vec3 cam;
uniform int scene;
void main(){
    uv=coord;
    float zMap=textureLod(rangeMap,uv,1.2).r;
    surface=zMap;
    // Flatten excess predicted depth on faces, use the ground plane at the horizon.
    if(scene==3 || scene==7 || scene==10) zMap=mix(zMap,smoothstep(.09,.52,zMap)*.6,.50);
    if(scene==4) zMap=mix(zMap,smoothstep(.19,1.,coord.y),.48);
    if(scene==1) zMap=mix(zMap,clamp((coord.y-.36)*1.46,0.,1.),.38);
    float distance=1.0/(.31+.69*zMap);
    vec3 world=distance*vec3((coord-.5)*vec2(optics.x,1.),1.);
    vec3 v=world-cam;
    // Perspective camera, with a film gate shifted to keep the story point fixed.
    vec2 sensor=vec2(optics.x,1.);
    vec2 xy=v.xy-sensor*(axis-.5)*v.z+.63*(cam.xy-cam.z*(axis-.5)*sensor);
    float s=sin(optics.w), c=cos(optics.w);
    xy=mat2(c,s,-s,c)*xy;
    vec2 ndc=2.*xy*optics.z*max(1.,optics.y/optics.x)/vec2(optics.y,1.);
    gl_Position=vec4(ndc,.85*v.z-1.25,v.z);
}
