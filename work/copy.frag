in vec2 uv;out vec4 frag;
uniform sampler2D src;
void main(){frag=texture(src,uv);}
