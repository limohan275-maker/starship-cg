layout(location=0) in vec3 pos;
layout(location=1) in vec3 normal;
layout(location=2) in float kind;
out vec3 W,N,P;
flat out int mat;
void main(){
 P=pos;W=(M*vec4(pos,1.)).xyz;
 N=normalize(mat3(M)*normal);mat=int(kind+.1);
 gl_Position=viewProj*vec4(W,1.);
}
