uniform float vapor;in vec2 uv;out vec4 frag;
float waved(vec2 p){
 vec2 q=p*vec2(1.15,3.15)+tim*vec2(-.8,.48);
 float s=n2(q)*.51+n2(q*2.37+tim*.73)*.245+n2(q*5.4-tim*1.2)*.158+n2(q*11.65)*.087;
 return s;
}
vec3 water(vec3 rd,float ds){
 vec2 p=eye.xy+rd.xy*ds;
 float f=waved(p);vec2 grad=vec2(waved(p+vec2(.072,0)),waved(p+vec2(0,.072)))-f;
 vec3 n=normalize(vec3(grad*2.,1.));vec3 rr=reflect(rd,n);
 rr.z=abs(rr.z);
 vec3 s=sky(rr,2.8);float lst=sat(dot(rr,sun));
 vec3 col=mix(vec3(.002,.017,.029),min(s,vec3(2.5)),.086+.85*pow(1.-sat(-rd.z),4.5));
 col+=suncol()*(pow(lst,660.)*.38+pow(lst,7600.)*4.);
 float blanket=n2(p*vec2(.022,.039)+vec2(tim*.081,-tim*.12));
 float chop=n2(p*vec2(.31,.92)-vec2(tim*.66,tim*.36)+blanket*4.);
 col*=.47+.62*f+.318*blanket;
 col+=vec3(.088,.131,.146)*S(.715,.91,.51*chop+.32*blanket+.17*f);
 float dis=length(p-stagePos.xy);
 col+=stage*vec3(3.1,.61,.13)*exp(-dis*.034)*f;
 col+=vec3(.36,.42,.47)*S(.53,.98,chop*.65+.35*blanket)*exp(-abs(dis-15.)*.04);
 return mix(col,vec3(.14,.207,.268)+vec3(.7,.329,.14)*pow(sat(dot(rd,sun)),6.),1.-exp(-ds*.0011));
}
float cloud(vec2 p){
 vec2 q=p*vec2(.000065,.00013)+vec2(.404,.551);
 float b=texture(cloudMap,q).x;
 float c=texture(cloudMap,q*4.7+vec2(.38,.37)).x;
 float d=texture(cloudMap,q*17.4+vec2(.71,.45)).x;
 float e=texture(cloudMap,q*70.1).x;
 return sat(.735*b+.36*c+.214*d+.1*e-.15);
}
vec3 earth(vec3 rd){
 float rad=6371.;
 vec3 org=vec3(0,0,rad+alt);
 float t=dot(-org,rd);float k=length(org+t*rd)-rad;
 float theta=asin(clamp(rd.z,-1.,1.))+acos(rad/(rad+alt));
 float sd=sat(dot(rd,sun));
 vec3 atmo=vec3(.078,.29,.62);
 vec3 rim=mix(vec3(.45,.77,1.3),vec3(2.,.576,.172),pow(sd,10.));
 vec3 air=vec3(.00052,.00105,.0029);
 vec3 c=air;
 if(theta>=0.){
  vec2 star=vec2(atan(rd.x,rd.y),asin(rd.z))*425.;
  float b=hash(floor(star));
  c+=vec3(.68,.8,1.)*S(.9981,.99997,b)*exp(-dot(fract(star)-.5,fract(star)-.5)*21.)*.6;
  c+=atmo*exp(-theta*29.)*.93+rim*exp(-theta*108.)*.82;
 }else{
  float ds=t-sqrt(max(0.,t*t-alt*(2.*rad+alt)));
  vec3 p=org+ds*rd;vec3 n=normalize(p);
  float ll=dot(n,sun);
  vec2 q=p.xy*mix(8.,1.,S(3.,33.,alt))+travel;
  vec2 v=vec2(cos(earthTurn),sin(earthTurn));q=mat2(v.x,v.y,-v.y,v.x)*q;
  float a=cloud(q);
  float shade=cloud(q+normalize(sun.xy)*clamp(alt*.021,.16,3.));
  float bump=cloud(q+normalize(sun.xy)*.62)-a;
  vec3 seaC=vec3(.0067,.052,.11)*(1.-shade*.64);
  float glint=pow(sat(dot(sun,reflect(rd,n))),81.);
  seaC+=glint*vec3(.95,.72,.44)*(1.-shade);
  vec3 cc=mix(vec3(.112,.187,.275),vec3(1.,.935,.876),sat(a*.99-bump*3.6));
  cc*=.74+.28*sat(2.8*(a-shade)+.21);
  c=mix(seaC,cc,S(.045,.87,a));
  c*=mix(vec3(.035,.074,.138),vec3(1.18,1.085,1.07),S(-.082,.31,ll));
  float haze=1.-exp(-ds*mix(.0009,.0026,1.-space));
  c=mix(c,vec3(.092,.24,.425)*(.45+.55*S(-.14,.15,ll)),haze*.72);
  c+=rim*.58*exp(theta*43.)+atmo*.36*exp(theta*10.);
 }
 if(tim>65.76){
  float dusk=S(-.23,.005,sun.z);
  float horizon=exp(-abs(theta)*65.);
  vec3 color=mix(vec3(.095,.28,.81),vec3(1.29,.265,.028),pow(sd,7.));
  c=mix(c, c*vec3(.29,.34,.46)+color*(.21*horizon+.81*exp(-abs(theta)*326.)),(1.-dusk)*.81);
  c+=vec3(.38,.27,.11)*pow(sd,17.)*horizon;
 }
 c+=vec3(1.,.68,.391)*pow(sd,220.)*.64+vec3(1.,.853,.745)*pow(sd,7500.)*5.;
 c+=vec3(35.,27.,19.)*S(.999971,.999993,sd);
 return c;
}
void main(){
 vec4 geom=texture(geoTex,uv);
 vec3 d=ray(uv);
 if(geom.a>.001 && (sea<.5||eye.z+d.z*geom.a>.27*(n2((eye.xy+d.xy*geom.a)*.61+tim)-.5))){
  float occ=0.;
  if(geom.a<180.){
   vec2 disk=vec2(1.,0.);float dd=geom.a;
   for(int j=0;j<12;j++){
    float r=(1.+float(j))*.94;
    disk=mat2(-.737,.676,-.676,-.737)*disk;
    float dif=dd-texture(geoTex,uv+disk*r/res).a;
    float range=r*dd*2.*tanF/res.y;
    occ+=S(.12,1.4,dif/range)*(1.-S(1.6,6.,dif/range));
   }
  }
  frag=vec4(geom.rgb*(1.-occ*.051),geom.a);return;
 }
 float ds=42000.;vec3 c=vec3(0.);
 if(space<.999){
  c=sky(d,0.);
  if(sea>.5&&d.z<-.00015){
   ds=clamp((eye.z)/(-d.z),0.,42000.);
   c=water(d,ds);
   vec2 p=eye.xy+ds*d.xy;
   float wake=length(p)-climb*13.;
   c+=vec3(.52,.58,.65)*S(.32,.87,n2(.7*p)+.31*n2(p*.13))*exp(-abs(wake)*.23)*vapor;
   float refl=abs(p.x-stagePos.x);
   c+=vec3(1.,.295,.068)*stage*exp(-refl*.31)*(.08+.63*n2(p*vec2(.72,3.)+tim));
   float silhouette=(1.-S(2.5,6.9,abs(p.x+2.*n2(p*.39)-1.)))*exp(-length(p)*.024);
   c*=1.-silhouette*.72;
  }
  if(sea<.5&&d.z<.004&&alt<1.){
   float k=pow(sat(dot(sun,d)),10.);
   c=mix(c,vec3(.21,.262,.31)+vec3(.46,.17,.054)*k,1.-S(-.026,.004,d.z));
  }
 }
 if(space>.001||alt>1.){
  vec3 ec=earth(d);
  float a=max(space,(1.-S(-.27,.02,d.z))*S(.5,2.7,alt));
  if(d.z>-.12&&space<.95){
   float g=exp(-sq((d.z+.05)*8.));
   ec=mix(ec,vec3(.187,.363,.59),g*(1.-space));
  }
  c=mix(c,ec,a);
 }
 frag=vec4(c*(1.-night*.93),ds);
}


