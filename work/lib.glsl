#version 430
#define PI 3.14159265359
#define tau 6.28318530718
#define sat(x) clamp(x,0.,1.)
#define S(a,b,x) smoothstep(a,b,x)
uniform mat4 viewProj,M,lightMat,invRocket,invUpper;
uniform vec3 eye,fwd,side,up,sun,jetPos,ship,stagePos;
uniform vec2 res,travel;
uniform float tim,asp,tanF,space,alt,earthTurn,sea,sunset,power,stage,wide,exposure,ign,climb,entry,cloudPass,drift,vent;
uniform sampler2D paint,skyTex,cloudMap,grainMap,geoTex,fxTex,txt;
uniform sampler3D volume;
uniform sampler2DShadow shadowTex;
float sq(float x){return x*x;}
vec3 ray(vec2 uv){return normalize(fwd+((uv.x*2.-1.)*side*asp+(uv.y*2.-1.)*up)*tanF);}
float hash(vec2 p){vec3 a=fract(vec3(p.xyx)*vec3(.1031,.11369,.13787));a+=dot(a,a.yzx+33.33);return fract((a.x+a.y)*a.z);}
float n2(vec2 uv){return texture(grainMap,uv/512.).r;}
float n3(vec3 p){return textureLod(volume,p/96.,0.).r;}
float fb(vec3 p){return dot(vec4(n3(p),n3(p*2.03+11.),n3(p*4.12-7.),n3(p*8.32+2.)),vec4(.535,.274,.132,.065));}
vec2 sk(vec3 d){return vec2(.600+atan(d.x,d.y)/tau-atan(sun.x,sun.y)/tau,acos(clamp(d.z,-1.,1.))/PI);}
vec3 sky(vec3 d,float lod){
 vec3 c=textureLod(skyTex,vec2(sk(d).x,clamp(sk(d).y,.005,.499)),lod).rgb;
 return min(c,vec3(120.))*mix(vec3(.215,.28,.36),vec3(.37,.334,.39),sunset);
}
vec3 suncol(){return mix(vec3(1.48,.694,.27),vec3(1.4,1.21,1.03),max(space,1.-sunset));}

uniform float heat,night,burst,stars;
