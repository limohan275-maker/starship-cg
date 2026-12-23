in vec2 uv;out vec4 frag;
uniform sampler2D src;
uniform vec2 dx;
uniform int cut;
void main(){
 vec3 a=vec3(0.);
 for(int j=-4;j<=4;j++){
  vec3 v=texture(src,uv+dx*float(j)).rgb;
  if(cut==1)v=max(vec3(0.),v-.54);
  a+=v*exp(-.144*float(j*j));
 }
 frag=vec4(a*.217,1.);
}
