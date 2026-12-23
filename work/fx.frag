in vec2 uv;out vec4 frag;
uniform sampler2D worldTex;
uniform float vapor,mach,brake;
vec2 hitBox(vec3 ro,vec3 rd,vec3 a,vec3 b){
 vec3 P=(a-ro)/rd;vec3 Q=(b-ro)/rd;
 vec3 L=min(P,Q),H=max(P,Q);
 return vec2(max(0.,max(L.x,max(L.y,L.z))),min(H.x,min(H.y,H.z)));
}
vec2 hitCyl(vec3 ro,vec3 rd,float r,float len){
 float aa=dot(rd.xy,rd.xy)+1e-8;float bb=dot(rd.xy,ro.xy);
 float s=bb*bb-aa*(dot(ro.xy,ro.xy)-r*r);
 if(s<0.)return vec2(1.,-1.);
 vec2 h=(-bb+vec2(-1.,1.)*sqrt(s))/aa;
 vec2 w=(vec2(-len,.135)-ro.z)/rd.z;
 return vec2(max(0.,max(h.x,min(w.x,w.y))),min(h.y,max(w.x,w.y)));
}
vec3 exhaust(vec3 ro,vec3 rd,float maxD,float rnd,float force,float spread,bool upper){
 bool one=entry>1.5&&!upper;bool three=entry>.5&&!one&&!upper;
 float len=(upper?(sea>.5?59.:132.):one?48.:three?86.:190.)*sqrt(force);
 float width=upper?(sea>.5?1.49:3.86):one?1.41:three?2.84:4.45;
 float tail=width+len*(.065+spread*.29);
 vec2 b=hitCyl(ro,rd,tail,len);
 b.y=min(b.y,maxD);if(b.x>=b.y)return vec3(0.);
 float stepS=(b.y-b.x)/36.;
 vec3 col=vec3(0.);
 float tt=mod(tim,600.);
 vec3 a=ro+rd*(b.x+stepS*rnd);
 for(int i=0;i<36;i++,a+=rd*stepS){
  float z=max(-a.z,.0);float r=length(a.xy);
  float k=z/len;float f=width+z*(.04+spread*.224);
  if(r>f*1.66)continue;
  vec3 q=vec3(a.xy/(.33+f*.59),z/(.47+width)*.37-tt*13.);
  float g=fb(q+vec3(0,0,tim*1.9)+n3(q*1.17)*1.45);float turb=g-.49;
  float fl=f*(1.+(.105+.66*k)*turb+.051*sin(5.*log(z+1.)-tim*4.));
  float x=r/fl;
  if(z<23.){
   float ang=atan(a.x,-a.y);
   float aa=round(ang*1.5/PI)*tau/3.;
   float bb=(round(ang*5./PI-.5)+.5)*PI/5.;
   float cc=round(ang*10./PI)*PI/10.;
   float dd=(round(ang*1.5/PI-.5)+.5)*tau/3.;
   float D=length(a.xy-vec2(sin(aa),-cos(aa))*(upper?2.83:.86))/(upper?1.16:.63);
   if(upper&&sea>.5)D=8.;
   if(upper)D=min(D,length(a.xy-vec2(sin(dd),-cos(dd))*.954)/.63);
   else{
    if(!one)D=min(D,length(a.xy-vec2(sin(bb),-cos(bb))*2.25)/.63);
    if(!one&&!three)D=min(D,length(a.xy-vec2(sin(cc),-cos(cc))*3.84)/.63);
   }
   x=mix(D/(1.+z*(.073+spread*.28)+.081*turb),x,S(2.,upper?22.:14.,z));
  }
  float waves=pow(.5+.5*cos(15.*log(1.+z/width)),4.);
  float field=1.-S(.12,1.15,x+turb*.31);
  float dens=field*exp(-k*(upper?6.:4.6))*(1.-S(.44,.97,k-turb*.3));
  dens*=.54+g*.96+.22*waves;
  vec3 hot=upper?vec3(.71,.829,1.):mix(vec3(.98,.19,.036),vec3(.84,.83,1.),S(.14,.86,dens));
  vec3 halo=upper?vec3(.185,.164,.32):mix(vec3(.94,.108,.022),vec3(.287,.124,.175),spread);
  if(sea>.5)halo=vec3(1.,.236,.07);
  vec3 tint=mix(halo,hot,S(.14,.57,dens));
  float intensity=(upper?(sea>.5?12.:5.5):one?17.:10.)*force;
  col+=tint*dens*(intensity*stepS/(width+z*.086))*(1.-.63*spread);
  col+=halo*S(.61,1.23,x)*(1.-S(1.,1.47,x))*exp(-3.7*k)*stepS*.26*g;
 }
 return min(col,vec3(100.));
}
vec4 clouds(vec3 ro,vec3 rd,float end,float rnd){
 vec4 acc=vec4(0.);float ground=sea>.5?0.:-18.9;
 float age=climb;float size=sea>.5?clamp(6.+age*11.,2.,65.):clamp(5.+age*10.,2.,154.);
 float high=sea>.5?2.4+.265*size:6.+size*.43;
 vec2 b=hitBox(ro,rd,vec3(-size*1.52,-size*1.52,ground-2.),vec3(size*1.52,size*1.52,ground+high*1.55));
 b.y=min(b.y,end);if(b.x>=b.y)return acc;
 float ds=(b.y-b.x)/43.;
 vec3 p=ro+rd*(b.x+ds*rnd);
 for(int j=0;j<43;j++,p+=ds*rd){
  vec3 u=p-vec3(2.,1.,0.)*max(age-2.,0.);
  float r=length(u.xy);float z=p.z-ground;
  float elev=z/high;
  float scale=.148+3./(11.+size);
  vec3 q=vec3(u.xy*(1.-.038*min(age,9.)),z-.98*age)*scale;
  float h=fb(q+fb(q*.6)*2.45);
  float form=.754-r/size*.46-abs(elev-.18)*.49;
  if(sea>.5)form-=.56*(1.-S(.12,.43,r/size))+.18*S(0.,3.,age);
  float density=S(.452,.72,h+form-.354)*vapor;
  float alpha=1.-exp(-density*ds*.63);
  float k=1.-sat(h*1.27);
  vec3 cold=mix(vec3(.058,.065,.092),vec3(.419,.493,.578),sat(.26+elev*.86+k*.57));
  cold+=suncol()*.52*S(.28,.8,elev+k*.57);
  float hot=(sea>.5?8.:23.)*max(stage,power)/(1.+.004*r*r+.0039*z*z);
  vec3 col=cold*(.62+.65*k)+vec3(1.,.285,.043)*hot;
  acc+=vec4(col,1.)*(1.-acc.a)*alpha;
  if(acc.a>.985)break;
 }
 return acc;
}
vec4 vaporJets(vec3 ro,vec3 rd,float end,float rnd){
 vec4 acc=vec4(0.);
 vec2 b=hitBox(ro,rd,vec3(-10.,-11.,-3.),vec3(34.,13.,116.));
 b.y=min(b.y,end);if(b.x>=b.y)return acc;
 float ds=(b.y-b.x)/26.;
 vec3 p=ro+rd*(b.x+ds*rnd);
 for(int j=0;j<26;j++,p+=ds*rd){
  vec3 c1=p-vec3(3.94,-2.36,64.);vec3 c2=p-vec3(4.33,-1.37,99.);
  vec3 q=abs(c1.z)<abs(c2.z)?c1:c2;
  float x=q.x;
  float ww=length(vec2(q.y-.12*x,(q.z+.33*x+.005*x*x)*.65));
  float b=1.-S(.25,1.22,ww/(.138+max(x*.283,0.)));
  float e=(1.-S(0.,27.,x))*b*S(-.1,.28,x);
  float tank=(1.-S(4.44,5.88,length(p.xy)))*S(2.,10.,p.z)*(1.-S(82.,87.,p.z));
  if(tank+e<.01)continue;
  float n=fb(p*1.11+vec3(-tim*.95,0.,tim*1.36));
  float al=min(.7,ds*S(.32,.78,n)*(.36*tank+e*2.));
  acc+=vec4(.52,.658,.77,1.)*(1.-acc.a)*al;
 }
 return acc*vent;
}
vec4 aero(vec3 ro,vec3 rd,float end,float rnd){
 vec2 b=hitBox(ro,rd,vec3(-12.,-12.,-6.),vec3(21.,21.,128.));
 b.y=min(b.y,end);
 if(b.x>=b.y)return vec4(0.);
 float ds=(b.y-b.x)/24.;vec3 p=ro+rd*(b.x+rnd*ds);
 float alpha=0.;
 for(int i=0;i<24;i++,p+=ds*rd){
  float z=109.-p.z;float r=length(p.xy);
  float cone=exp(-abs(r-4.45-.55*z)*1.36)*S(.0,3.,z)*(1.-S(4.,21.,z));
  float tip=exp(-abs(r-4.3-.18*(z+7.))*.82)*S(-6.,1.,z)*(1.-S(5.,40.,z));
  float cloud=fb(vec3(p.xy*.81,p.z*.43+tim*11.));
  alpha+=(cone+.28*tip)*cloud*ds*.47;
 }
 return vec4(.86,.89,.954,1.)*sat(alpha)*mach;
}
// View-integrated shock layer in vehicle coordinates. -Y faces the flow.
vec3 plasma(vec3 ro,vec3 rd,float limit,float rnd){
 vec2 b=hitBox(ro,rd,vec3(-29.,-12.,-106.),vec3(29.,39.,62.));
 b.y=min(b.y,limit);if(b.x>=b.y)return vec3(0.);
 float ds=(b.y-b.x)/54.;
 vec3 p=ro+rd*(b.x+rnd*ds),light=vec3(0.);
 for(int i=0;i<54;i++,p+=rd*ds){
  float x=abs(p.x),z=p.z;
  float end=max(0.,-z);
  float tip=S(28.,55.,z);
  float bow=4.92*(1.-.94*tip*tip);
  float q=length(vec2(x,p.y*.82));
  float skew=p.y+.265*z;
  float lengthwise=sat((52.-z)/120.);
  float thickness=1.+lengthwise*2.3;
  float wing=1.-S(5.,18.,z);
  wing=max(wing,S(29.,39.,z)*(1.-S(40.,45.,z)));
  float shield=bow+wing*3.87;
  float lead=length(vec2(p.y+1.7,max(0.,z-47.)*1.08))-4.96;
  float wake=p.y+6.16+.059*end-.052*sq(min(x,14.))-.036*max(0.,z-15.);
  float flare=x-bow-1.1-.174*max(0.,p.y+3.)-.21*end;
  float edge=x-shield-1.24-.1*max(p.y+4.,0.)-.127*end;
  if(z>57.||wake< -4.*thickness||edge>7.+thickness*1.8)continue;
  vec3 v=vec3(p.x*.49,skew*.43,p.z*.131+tim*11.);
  float h=fb(v+vec3(n3(.62*v+tim)*2.6));float turb=(h-.49)*thickness;
  float rib=fb(v*vec3(3.7,2.7,.83)+tim*vec3(.11,-.66,13.));
  float shell=mix(wake,lead,S(44.,49.,z))+.96*turb;
  float mask=(1.-S(48.,54.,z))*(1.-S(10.,30.,p.y))*(1.-S(17.,28.,x));
  mask*=(1.-S(0.,7.,p.y-.36*(45.-z)))*(1.-S(57.,102.,end));
  mask*=S(-11.9,-9.,p.y);
  float stream=exp(-abs(flare+turb*1.58)*1.32/thickness)*S(-6.,-1.,p.y);
  float sheet=exp(-abs(shell)*2.38/thickness)*(1.-S(-2.,.94,edge));
  float lip=exp(-abs(edge+.94*turb)*2.17)*S(-5.,.0,p.y)*exp(-abs(p.y)*.13);
  float head=exp(-abs(lead+turb)*2.)*(1.-S(0.,4.5,x))*S(44.,48.,z);
  float strength=(.84*sheet+.29*stream+.57*lip+head*1.73);
  strength*=mask*exp(-max(0.,p.y)*.106)*exp(-end*.039)*(1.-S(60.,103.,end));
  strength*=.33+1.09*h+S(.52,.82,rib)*1.89;
  vec3 tint=mix(vec3(.96,.092,.009),vec3(1.09,.44,.086),S(.08,.87,strength));
  tint=mix(tint,vec3(1.,.83,.52),S(.97,1.91,strength));
  light+=tint*strength*ds*.36;
  light+=vec3(.154,.075,.177)*(.08*stream+.047*sheet)*exp(-end*.029)*ds*mask;
 }
 return min(vec3(36.),light)*heat;
}


void main(){
 vec3 rd=ray(uv);float end=texture(worldTex,uv).a;
 float rnd=hash(gl_FragCoord.xy+fract(tim)*106.);
 vec3 ro=(invRocket*vec4(eye,1.)).xyz;vec3 d=mat3(invRocket)*rd;
 vec3 jet=vec3(0.);
 float onset=tim<28.85?S(28.64,28.86,tim):1.;
 if(power*onset>.001)jet+=exhaust(ro,d,end,rnd,power*onset,wide,false);
 if(stage>.001)jet+=exhaust((invUpper*vec4(eye,1.)).xyz-vec3(0,0,0),mat3(invUpper)*rd,end,rnd,stage,sea>.5?.06:.98,true);
 if(heat>.001)jet+=plasma((invUpper*vec4(eye,1.)).xyz,mat3(invUpper)*rd,end,rnd);
 vec4 vol=vec4(jet,0.);
 if(vapor>.001){vec4 c=clouds(eye,rd,end,rnd);vol=c+vol*(1.-c.a);}
 if(vent>.001){vec4 c=vaporJets(ro,d,end,rnd);vol=c+vol*(1.-c.a);}
 if(mach>.001){vec4 c=aero(ro,d,end,rnd);vol=c+vol*(1.-c.a);}
 if(cloudPass>.001){
  vec3 pos=rd*6.+vec3(drift*.6,0.,drift);
  float c=sat(cloudPass*(.48+1.21*fb(pos)));
  vol=mix(vol,vec4(vec3(.56,.714,.839)*(.48+fb(pos*.55+7.)),1.),c);
 }
 frag=vol;
}
