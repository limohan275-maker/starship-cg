in vec2 uv;out vec4 frag;
uniform float focus,aperture;
uniform sampler2D worldTex;
vec4 color(vec2 uv){
 vec4 s=texture(worldTex,uv);
 vec4 fx=texture(fxTex,uv);return vec4(s.rgb*(1.-fx.a)+fx.rgb,s.a);
}
void main(){
 vec4 c=color(uv);float q=clamp((1.-focus/max(c.a,.3))*aperture,-.035,.035);
 vec3 sum=c.rgb;float w=1.;
 if(abs(q)*res.y>.8){
  vec2 disk=vec2(.65,.76);
  for(int i=0;i<16;i++){
   vec2 n=uv+disk*vec2(1./asp,.83)*q*sqrt((float(i)+.5)/16.);
   vec4 k=color(n);float f=1.-focus/max(k.a,.3);
   float g=sat(.21+1.26*abs(f*aperture/q));
   sum+=k.rgb*g;w+=g;
   disk=mat2(-.737,.676,-.676,-.737)*disk;
  }
 }
 frag=vec4(min(sum/w*exposure,vec3(60.)),1.);
}
