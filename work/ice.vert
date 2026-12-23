out vec4 rgba;
uniform float fleck;
float rand(float a){return fract(sin(a*139.317+32.4)*24734.453);}
void main(){
 float i=float(gl_VertexID)+1.;
 float a=rand(i)*tau;float s=rand(i+44.51);
 float y=rand(i+358.67);
 float z=rand(i+222.4);
 vec3 p;float sz;
 vec3 col=vec3(1.2,1.43,1.43);
 if(heat>.01){
  float f=fract(tim*(.62+y*.44)+s);
  float x=sign(sin(a))*(4.55+f*(3.+y*9.)+.76*sin(a));
  p=vec3(x,-2.+f*18.+y*3.,47.-f*132.-z*26.);
  sz=.006+.036*pow(z,4.);
  col=vec3(6.,1.67,.29)*(1.-f);
 }else if(sea>.5){
  float f=fract(tim*(.5+.17*y)+z);
  float r=1.6+f*climb*9.;
  p=vec3(sin(a)*r,cos(a)*r,4.*f*(1.-f)*(.5+climb*3.)*s-stagePos.z);
  sz=.014+.092*pow(y,3.);
  col=vec3(.93,.847,.69)*(1.+stage);
 }else if(tim<27.7){
  float phase=fract(tim*(.08+.06*y)+z);
  float r=4.56+.45*phase+s*2.2;
  p=vec3(sin(a)*r+phase*.68,cos(a)*r,113.-phase*116.);
  sz=.001+s*s*s*s*.015;
 }else if(tim<34.62){
  float f=fract(tim*(.44+.11*y)+z);
  float r=4.53+f*f*(.6+s*7.2);
  p=vec3(sin(a)*r,cos(a)*r,96.-f*f*124.);
  sz=.005+.056*pow(y,5.);
  col+=vec3(4.,1.,.37)*exp(-abs(p.z)*.33);
 }else if(tim<47.29||tim>65.7){
  float f=fract(tim*(1.15+.35*y)+z);
  float r=5.4+23.*s;
  p=vec3(sin(a)*r,cos(a)*r,tim<47.?90.-f*145.:f*110.-30.);
  sz=.002+.018*pow(y,5.);
  if(tim>81.){
   p=vec3(sin(a),cos(a),0.)*(.56+f*21.);
   p.z=.01+sin(f*PI)*2.6*y-jetPos.z;sz=.014+.034*s;
   col+=vec3(1.,.29,.085)*power;
  }
 }else{
  float f=max(0.,tim-47.29);float r=4.51+f*(.17+s*s*2.34);
  p=vec3(sin(a)*r,cos(a)*r,71.49+(y-.37)*f*2.78);
  sz=.003+.021*pow(z,4.);
 }
 vec3 w=(M*vec4(p,1.)).xyz;
 gl_Position=viewProj*vec4(w,1.);
 gl_PointSize=clamp(sz*res.y/(tanF*max(gl_Position.w,.01)),1.,16.);
 rgba=vec4(col*(.33+1.37*sq(sin(6.*a+tim*(1.+s*3.))))*fleck,distance(w,eye));
}
