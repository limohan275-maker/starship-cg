layout(location=0) in vec3 pos;
void main(){gl_Position=lightMat*M*vec4(pos,1.);}
