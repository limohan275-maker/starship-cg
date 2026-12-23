in vec3 W,N,P;flat in int mat;
layout(location=0) out vec4 frag;
uniform float soot;
uniform int obj;
float shadow(vec3 p){
 vec3 q=(lightMat*vec4(p,1.)).xyz*.5+.5;
 if(max(abs(q.x-.5),abs(q.y-.5))>.499||abs(q.z-.5)>.499)return 1.;
 float s=0.;q.z-=.000065;
 for(int i=-1;i<=1;i++)for(int j=-1;j<=1;j++)s+=texture(shadowTex,q+vec3(i,j,0)*.00032);
 return s/9.;
}
float line(float v,float w){return 1.-S(w,w+max(fwidth(v),.00005),abs(v));}
void main(){
 vec3 v=eye-W;float dis=length(v);v/=dis;
 vec3 norm=normalize(N);if(dot(v,norm)<0.)norm=-norm;
 float h=P.z;float a=atan(P.x,-P.y);vec2 uv=vec2(a*4.5,h);
 vec3 c=vec3(.16,.176,.18);float met=.58,rough=.45,ao=1.;
 vec3 emiss=vec3(0.);
 float dirt=n2(uv*vec2(10.,1.8))*.55+n2(uv*vec2(105.,10.))*.27+n2(uv*vec2(330.,76.))*.18;
 float speck=n2((P.xy+P.z*vec2(.6,.8))*105.)-.5;
 vec3 p=(invUpper*vec4(W,1.)).xyz;
 float glow=0.;bool wing=obj==4||obj==5;
 if(mat==1||mat==15){
  float ring=(h-.12)/1.82;
  float seam=fract(ring+.5)-.5;
  float id=floor(ring);float tint=hash(vec2(id,1.));
  float mark=abs(fract(a*5.72958+tint)-.5);
  float stain=n2(vec2(a*91.,id*8.))*.5+n2(vec2(a*266.,h*.5))*.5;
  float d=abs(seam);
  float weld=(.54*line(d,.012)+.28*line(d,.002))*(1.-S(.014,.123,fwidth(ring)));
  float ver=line(mark,.002)*(1.-S(.03,.1,fwidth(uv.x)));
  c=vec3(.56,.55,.53)*(.79+.23*tint+.23*(stain-.5)-.72*weld-.24*ver);
  met=.946;rough=.188+.11*dirt+.079*tint+.22*weld;
  vec3 ax=normalize(((obj==1||obj==8)?mat3(invRocket)[2]:mat3(invUpper)[2])+vec3(.00001));
  ax=(obj==1||obj==8)?transpose(mat3(invRocket))[2]:transpose(mat3(invUpper))[2];
  norm=normalize(norm+(.012*sin(h*3.45)+.029*sin(seam*27.)*exp(-d*12.)+.015*(n2(uv*2.3)-.5))*ax+cross(norm,ax)*(.015*sin(uv.x*7.8)+.012*(stain-.5)));
  float frost=S(.42,.78,.49*dirt+.2*stain+.33*n2(uv*.57))*(S(3.,11.,h)-S(31.,34.,h));
  frost*=vent*.58;
  c=mix(c,vec3(.68,.765,.875),frost);met-=frost*.78;rough+=.21*frost;
  if(obj==1||obj==8){c*=1.-soot*(.38+.5*(1.-S(0.,25.,h)));rough+=soot*.11;}
 }
 if(mat==2||(mat==15&&P.y<.24+.073*floor(sin(h*.84)*1.4)) ){
  vec2 q=wing?vec2(P.x,h):vec2(uv.x,(h+max(0.,h-32.)*.064));
  q/=.253;
  vec2 sc=vec2(1.,1.73205);
  vec2 A=mod(q,sc)-.5*sc,B=mod(q+.5*sc,sc)-.5*sc;
  vec2 tile=dot(A,A)<dot(B,B)?A:B;
  float t=hash(floor((q-tile)*2.+.1));
  vec2 d=abs(tile);float edge=.5-max(d.x,dot(d,vec2(.5,.866025)));
  float seam=(1.-S(.009,.028+.7*fwidth(q.y),edge))*(1.-S(.061,.78,fwidth(q.y)));
  c=vec3(.039,.047,.056)*(.7+.49*t)*(1.-.83*seam);
  rough=.52+t*.26;met=.12;
  norm=normalize(norm+vec3(t-.5,dirt-.5,t-.5)*.043+vec3(tile.x,.0,tile.y)*.07*seam);
  glow=heat*(.21+t*.26+seam*.42)*(wing?.77:1.)*(1.+2.*S(40.,50.,h));
  emiss+=vec3(1.,.115,.013)*pow(glow,2.);
 }
 if(mat==3){c=vec3(.175,.194,.211);met=.71;rough=.39;}
 if(mat==4){c=vec3(.51,.535,.55);met=.87;rough=.29;}
 if(mat==5||mat==17){c=vec3(.027,.033,.041);met=.28;}
 if(mat==6){c=vec3(.48,.21,.073);met=.72;}
 if(mat==7||mat==10)emiss=vec3(4.,8.,13.);
 if(mat==9)emiss=vec3(16.,7.,2.);
 if(mat==8)emiss=vec3(12.,.19,.022)*(.15+S(.25,.62,sin(tim*5.+P.z*.19)));
 if(mat==13){c=vec3(.47,.51,.53);met=.19;}
 if(mat==11){
  float r=length(P.xy);
  c=vec3(.13,.12,.10)*(.37+.56*n2(P.xy*.49)+.25*n2(P.xy*5.));
  c*=.51+.59*S(0.,32.,r);
  c+=vec3(.35,.24,.12)*line(r-24.,.16);
  float gravel=n2(P.xy*.024)*.44+n2(P.xy*.086)*.27+n2(P.xy*.24)*.18+n2(P.xy*.95)*.11;
  float road=min(abs(P.y+48.),min(abs(abs(P.x)-49.),abs(P.y-P.x*.46-87.)));
  c*=.42+.72*gravel;
  c=mix(c,vec3(.24,.215,.18)*(.61+.52*gravel),1.-S(3.4,4.,road));
  c+=vec3(.34)*line(road-3.1,.12);
  float wet=S(.54,.595,gravel+.12*n2(P.xy*.002))*S(144.,411.,r);
  c=mix(c,vec3(.072,.125,.146),wet);
  met=.16;rough=.69-.48*wet;
 }
 float fire=obj==2?stage:power;
 if(sea>.5&&obj==2&&length(P.xy)>1.62)fire=0.;
 if((obj==2||wing)&&tim>80.){c*=.58+.35*S(.38,.78,dirt);rough+=.093;}
 if(obj==9||obj==10){
  if(entry>.5&&length(P.xy)>1.58)fire*=1.-S(.5,1.5,entry);
  if(entry>.5&&length(P.xy)>3.15)fire=0.;
  if(tim<29.)fire*=S(.11*length(P.xy),.111*length(P.xy)+.51,power);
 }
 if(mat==12||mat==18||mat==16){
  float bands=.5+.5*cos(h*227.);
  c=vec3(.238,.212,.188)*(.77+.3*bands);
  rough=.31;met=.89;
  if(mat!=12){
   c=vec3(.066,.064,.065)*(.52+.37*bands);
   ao=.22+.76*exp(-h*2.8);
   emiss+=mix(vec3(1.,.123,.033),vec3(.7,.83,1.),S(.12,.89,h))*fire*(1.23+9.*h*h);
  }
  else emiss+=vec3(.71,.08,.012)*fire*.52;
 }
 c*=max(.28,.96+speck*.17+(dirt-.5)*.23);
 rough+=speck*.057;
 vec3 n=normalize(norm+vec3(.006,-.006,.008)*speck);
 vec3 refl=reflect(-v,n);float nv=sat(dot(n,v));float nl=sat(dot(n,sun));
 float occ=shadow(W+norm*.017);float dir=occ*nl;
 vec3 H=normalize(v+sun);float nh=sat(dot(n,H)),vh=sat(dot(v,H));
 float a2=pow(rough,4.);float D=a2/(PI*sq(nh*nh*(a2-1.)+1.));
 vec3 f0=mix(vec3(.044),c,met);
 vec3 F=f0+(1.-f0)*pow(1.-vh,5.);
 float k=sq(rough+1.)/8.;
 vec3 spec=F*D/(4.*mix(nv,1.,k)*mix(nl,1.,k)+.0001);
 vec3 amb=mix(vec3(.058,.048,.041),vec3(.232,.355,.516),sat(.5+.5*n.z));
 amb=mix(amb,mix(vec3(.12,.225,.38),vec3(.014,.022,.039),S(-.8,.46,n.z)),space);
 vec3 env=mix(vec3(.058,.049,.045),min(sky(refl,1.9+rough*6.),vec3(4.8)),S(-.13,.05,refl.z));
 float earthLine=refl.z+.19;
 env=mix(env,mix(vec3(.19,.38,.64),vec3(.004,.006,.013),S(-.07,.05,earthLine))+vec3(.24,.41,.67)*exp(-abs(earthLine)*21.),space);
 env+=suncol()*.69*pow(sat(dot(refl,sun)),24.);
 vec3 fr=f0+(1.-f0)*pow(1.-nv,4.);
 vec3 rad=ao*(c*amb*(1.-met*.69)+env*fr*(1.-rough*.65));
 rad+=suncol()*(1.23+.48*space)*dir*(c*(1.-.83*met)+min(spec,vec3(13.)));
 rad*=1.-night*.86;
 if(obj==9||obj==10){
  vec3 spot=normalize(vec3(sin(tim*.94),cos(tim*.94),-.49));
  rad+=vec3(.43,.67,1.)*(c+.058)*pow(sat(dot(spot,n)),3.)*1.3*ao;
  rad+=vec3(1.,.387,.127)*pow(sat(dot(refl,normalize(vec3(.48,-.8,-.19)))),12.)*(.2+c)*1.7*ao;
 }
 vec3 source=jetPos-vec3(0,0,4.);
 float d=distance(W,source);
 vec3 flame=vec3(1.,.29,.055)*power*(tim<28.85?.093:1.)*(entry>1.5?260.:1620.)/(12.+d*d);
 rad+=flame*(c+.09)*(.11+.89*sat(dot(n,normalize(source-W))));
 rad+=vec3(1.,.375,.12)*stage*(c+.19)*95./(9.+sq(length(W-stagePos)));
 rad+=vec3(1.,.185,.025)*heat*(.29+.71*pow(1.-nv,3.))*(.25+.56*sat(-p.y*.33+.54));
 if(vent>.01){
  vec3 f=vec3(.61,.77,1.)*175./(8.+dot(W.xy+vec2(5.,7.),W.xy+vec2(5.,7.))+sq(W.z-11.));
  f+=vec3(1.,.65,.31)*118./(9.+dot(W.xy-vec2(2.,7.),W.xy-vec2(2.,7.))+sq(W.z-66.));
  rad+=f*(c+.08)*vent;
 }
 if(mat==11){
  float d=length(P.xy);
  rad=mix(rad,vec3(.154,.212,.257)+suncol()*.31*pow(sat(dot(-v,sun)),8.),S(94.,865.,d)*.94);
 }
 rad+=emiss; if(obj==6&&dis>289.)rad=mix(rad,vec3(.165,.21,.26),.61*S(289.,640.,dis));
 float fog=1.-exp(-dis*mix(.00094,.000013,space));
 rad=mix(rad,(vec3(.164,.217,.283)+suncol()*.39*pow(sat(dot(-v,sun)),8.))*(1.-night*.87),fog);
 frag=vec4(rad,dis);
}

