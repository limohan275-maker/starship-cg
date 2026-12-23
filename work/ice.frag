in vec4 rgba;out vec4 frag;
void main(){if(length(gl_PointCoord-.5)>.48)discard;frag=rgba;}
