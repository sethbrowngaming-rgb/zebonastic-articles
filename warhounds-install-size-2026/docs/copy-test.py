"""Small test for the article: what happens to file size when one 3D mesh is stored once, copied exactly, or copied the way
static batching is described (every copy moved into world space). Synthetic mesh, not Warhounds data and not Unity output.
Usage: python copy-test.py"""
import zlib,lzma,numpy as np
rng=np.random.default_rng(7); n=100; COPIES=100
# a 100 x 100 grid with smooth hills: 10,000 vertices, 48 bytes each (position, normal, tangent, UV as 32-bit floats)
x,y=np.meshgrid(np.linspace(0,4,n),np.linspace(0,4,n)); z=sum(a*np.sin(f*x+p)*np.cos(f*y+q) for a,f,p,q in zip(rng.uniform(.05,.4,8),rng.uniform(.5,6,8),rng.uniform(0,6,8),rng.uniform(0,6,8)))
gy,gx=np.gradient(z,4/(n-1)); nor=np.dstack([-gx,-gy,np.ones_like(z)]).reshape(-1,3); nor/=np.linalg.norm(nor,axis=1,keepdims=True)
tan=np.dstack([np.ones_like(z),np.zeros_like(z),gx]).reshape(-1,3); tan/=np.linalg.norm(tan,axis=1,keepdims=True)
pos=np.dstack([x,y,z]).reshape(-1,3); uv=np.dstack([x/4,y/4]).reshape(-1,2); w=np.ones((n*n,1))
def pack(R=np.eye(3),t=np.zeros(3)): return np.hstack([pos@R.T+t,nor@R.T,tan@R.T,w,uv]).astype("<f4").tobytes()
def turn():
    a=rng.uniform(0,2*np.pi); c,s=np.cos(a),np.sin(a); return np.array([[c,-s,0],[s,c,0],[0,0,1]]),np.append(rng.uniform(-200,200,2),rng.uniform(0,5))
one=pack(); cases={"stored once":one,"100 exact copies":one*COPIES,"100 copies in world space":b"".join(pack(*turn()) for _ in range(COPIES))}
def chunks(b,k=128*1024): return sum(len(zlib.compress(b[i:i+k],9)) for i in range(0,len(b),k))
print("vertices",n*n,"bytes per vertex",len(one)//(n*n))
for name,b in cases.items(): print(f"{name:28s} raw {len(b)/1e6:7.2f} MB | zlib in 128 KB chunks {chunks(b)/1e6:6.2f} MB | LZMA whole file {len(lzma.compress(b,preset=6))/1e6:6.2f} MB")
