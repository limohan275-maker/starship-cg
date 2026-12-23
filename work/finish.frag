in vec2 uv;out vec4 frag;
uniform sampler2D src,b1,b2,b3,b4,bx;
uniform vec3 title;uniform vec2 sunuv;
uniform float poster;
uniform float sunflare,fade,flash,film;
vec3 tone(vec3 c){
 c=max(c,vec3(0.));
 c=(c*(2.51*c+.03))/(c*(2.43*c+.59)+.14);
 return pow(sat(c),vec3(.46));
}
void main(){
 vec2 p=uv-.5;
 vec2 t=uv+.002*p*dot(p,p);
 vec2 off=p*dot(p,p)*.0048;
 vec3 a=vec3(texture(src,t+off).r,texture(src,t).g,texture(src,t-off).b);
 vec3 bloom=texture(b1,t).rgb*.069+texture(b2,t).rgb*.084+texture(b3,t).rgb*.089+texture(b4,t).rgb*.145;
 vec3 streak=texture(bx,t).rgb;
 a+=bloom*vec3(1.12,.95,.87)+streak*vec3(.021,.032,.047);
 vec2 l=uv-sunuv;
 vec2 d=(sunuv-.5);
 float vis=0.;for(int j=-3;j<=3;j++)for(int i=-3;i<=3;i++)vis+=step(.1,texture(geoTex,sunuv+vec2(i,j)*vec2(.003,.007)).w);float shine=sunflare*(1.-vis*.017);float f=exp(-19.*length(l*vec2(1.,.42)));
 a+=shine*(vec3(1.,.62,.29)*f+vec3(.13,.24,.37)*exp(-abs(l.y)*159.-abs(l.x)*2.)+vec3(.21,.084,.03)*exp(-length((p+.61*d)*vec2(asp,1.))*27.));
 float halo=abs(length((p+d*1.8)*vec2(asp,1.))-.086);
 a+=shine*vec3(.056,.04,.021)*exp(-halo*108.);
 a*=1.02-sat(.52*dot(p,p)+.68*sq(dot(p,p)));
 a=tone(a*vec3(1.02,1.,.99)+flash*vec3(1.,.75,.56));
 float lum=dot(a,vec3(.25,.65,.1));
 a=mix(vec3(lum),a,.968);
 a=a*vec3(.986,.981,.968)+vec3(.012,.021,.033)*(1.-lum)+vec3(.022,.001,-.024)*lum;
 float grain=hash(gl_FragCoord.xy+103.*fract(tim*.7564))+hash(gl_FragCoord.yx+127.*fract(tim*3.11))-1.;
 a+=grain*(.021+.026*(1.-abs(lum-.5)*2.))*film;
 a*=fade;
 if(title.z>.001){
  vec2 textUV=(uv-.5)*(1.01-.013*(tim-91.57))+.5;
  vec4 o=texture(txt,vec2(textUV.x,1.-textUV.y));
  float tr=tim-91.57;
  vec2 P=vec2(p.x*asp,p.y);
  float rad=length(P-vec2(-.15,-3.72));
  float rim=exp(-abs(rad-3.64)*77.);
  float glow=exp(-abs(rad-3.64)*14.);
  float starX=-.09+.274*tr;
  float sunY=sqrt(3.64*3.64-sq(starX+.15))-3.72;
  vec2 dp=P-vec2(starX,sunY);
  vec3 light=vec3(.106,.285,.504)*(.62*rim+.19*glow);
  light+=vec3(.95,.41,.13)*exp(-11.*abs(dp.x))*(.48*rim+.3*glow);
  light+=vec3(1.,.654,.316)*(.77*exp(-length(dp)*139.)+.32*exp(-abs(dp.y)*555.-abs(dp.x)*12.));
  float metallum=.82+textUV.y*.21+.24*exp(-abs(P.x-starX)*6.);
  vec3 bg=vec3(.011,.019,.032)+light+.016*grain;
  a+=bg*title.z;
  a=mix(a,o.rgb*metallum*title.z,o.a);
 }
 if(poster>.5){
  vec2 P=(vec2(uv.x,1.-uv.y)-vec2(.209,.231))/.563+.5;
  if(P.x>.15&&P.x<.85&&P.y>.18&&P.y<.60){
   vec4 o=texture(txt,P);
   a=mix(a,o.rgb*1.13,min(1.,o.a*1.45));
  }
 }
 frag=vec4(a,1.);
}




