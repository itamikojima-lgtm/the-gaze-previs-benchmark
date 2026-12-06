# SPDX-License-Identifier: MIT
import argparse, json, math, csv, pathlib, os
import numpy as np
from scipy.spatial.transform import Rotation
from PIL import Image, ImageDraw, ImageFont
from numba import njit
P=pathlib.Path(__file__).resolve().parent
ap=argparse.ArgumentParser(description='Render static keyframe proxies without changing the archive.')
ap.add_argument('--output-dir', type=pathlib.Path, default=P.parents[1]/'build'/'keyframes')
args=ap.parse_args()
OUT=args.output_dir.resolve()
if OUT == P or P in OUT.parents:
 raise SystemExit('Output must be outside the archived keyframe directory')
OUT.mkdir(parents=True, exist_ok=True)
S=json.loads((P/'source_samples.json').read_text(encoding='utf-8')); O=json.loads((P/'spatial_overlay.json').read_text(encoding='utf-8'))
assert S['sha']==O['source']['git_blob_sha1']
W,H=1280,720
BASE=[]; ADD=[]
def rgb(h):return np.array([int(h[i:i+2],16) for i in (1,3,5)],float)
def tri(dest,v,color,id):
 v=np.array(v,float); norm=np.cross(v[1]-v[0],v[2]-v[0]); n=np.linalg.norm(norm)
 if n<1e-9:return
 norm/=n; lighting=.78+.22*abs(np.dot(norm,np.array([-.45,-.33,.83])))
 dest.append((v,rgb(color)*lighting,id))
def quad(dest,v,color,id):tri(dest,[v[0],v[1],v[2]],color,id);tri(dest,[v[0],v[2],v[3]],color,id)
def box(dest,lo,hi,color,id):
 a,b,c=lo;d,e,f=hi;v=np.array([[a,b,c],[d,b,c],[d,e,c],[a,e,c],[a,b,f],[d,b,f],[d,e,f],[a,e,f]])
 for face in [[0,3,2,1],[4,5,6,7],[0,1,5,4],[1,2,6,5],[2,3,7,6],[3,0,4,7]]:quad(dest,v[face],color,id)
def ring(dest,center,ro,ri,th,axis,id):
 def p(r,a,z):
  x,y=r*np.cos(a),r*np.sin(a);return np.array(center)+([x,y,z] if axis=='Z' else [x,z,y])
 for i in range(144):
  a,b=np.array([i,i+1])*2*np.pi/144
  for z in [-th/2,th/2]:quad(dest,[p(ri,a,z),p(ro,a,z),p(ro,b,z),p(ri,b,z)],'#C4BFB4',id)
  for r in [ri,ro]:quad(dest,[p(r,a,-th/2),p(r,b,-th/2),p(r,b,th/2),p(r,a,th/2)],'#99A4A4',id)
def ellipse(dest,c,scale,color,id,rot=None):
 c=np.array(c);scale=np.array(scale);rot=np.eye(3) if rot is None else rot
 def p(t,a):return c+rot@(scale*np.array([np.sin(t)*np.cos(a),np.sin(t)*np.sin(a),np.cos(t)]))
 for i in range(8):
  for k in range(12):
   a,b=k*2*np.pi/12,(k+1)*2*np.pi/12;t,u=i*np.pi/8,(i+1)*np.pi/8
   quad(dest,[p(t,a),p(t,b),p(u,b),p(u,a)],color,id)
def limb(a,b,r,color):
 a,b=np.array(a),np.array(b);d=b-a;length=np.linalg.norm(d);z=d/length;helper=np.array([1.,0,0]) if abs(z[0])<.9 else np.array([0.,1,0]);x=np.cross(helper,z);x/=np.linalg.norm(x);y=np.cross(z,x)
 ellipse(BASE,(a+b)/2,[r,r,length/2+r*.45],color,2,np.column_stack([x,y,z]))
for id,lo,hi in S['structures']:box(BASE,lo,hi,'#C4C3BB' if id!='D01' else '#9CA4A7',1)
# subtle structural seams, coplanar-offset thin strips; do not alter massing
for y in range(-48,0,4):box(BASE,[-5,y-.014,.001],[5,y+.014,.002],'#999F9E',1)
for x in [-2.5,0,2.5]:box(BASE,[x-.012,-52,.001],[x+.012,0,.002],'#999F9E',1)
for z in range(0,40,4):box(BASE,[-8,-49.998,z-.018],[8,-49.996,z+.018],'#7F8D91',1)
for x in [-4,0,4]:box(BASE,[x-.016,-49.998,0],[x+.016,-49.996,40],'#7F8D91',1)
r=S['ring'];ring(BASE,r['center'],r['outer_radius'],r['inner_radius'],r['depth_y'],r['axis'],1)
# Original F03 is an envelope, not a defined cloth; render a simple contained strip.
quad(BASE,[[-2.8,32.2,16],[-1.7,32.2,16.2],[2.8,35.8,16],[1.7,35.8,15.8]],'#9A848F',1)
j=S['joints'];ellipse(BASE,[0,15.17,10.45],[.205,.125,.37],'#454B55',2);ellipse(BASE,j['pelvis'],[.22,.15,.15],'#454B55',2);ellipse(BASE,j['head_center'],[.13,.125,.155],'#DBBDB2',2);ellipse(BASE,[0,15.18,11.12],[.151,.123,.166],'#D0C8C0',2);limb(j['neck'],j['head_center'],.055,'#DBBDB2')
for side in ['left','right']:
 for a,b,r,col in [('shoulder','elbow',.067,'#515360'),('elbow','hand',.045,'#D2B5A8'),('hip','knee',.092,'#52535D'),('knee','ankle',.07,'#454851'),('ankle','toe',.056,'#454851')]:limb(j[side+'_'+a],j[side+'_'+b],r,col)
for b in O['background_extensions']['blocks']:box(ADD,b['min_xyz'],b['max_xyz'],'#C6C2B8',3)
for r in O['background_extensions']['rings']:ring(ADD,r['center_xyz'],r['outer_radius_m'],r['inner_radius_m'],r['thickness_m'],r['axis'],3)
for r in O['background_extensions']['ribbons']:
 pts=np.array(r['centerline_xyz']);edges=[]
 for i,p in enumerate(pts):
  d=pts[min(i+1,len(pts)-1)]-pts[max(0,i-1)];n=np.array([-d[1],d[0],0]);n=n/np.linalg.norm(n)*r['width_m']/2;edges.append([p-n,p+n])
 for i in range(len(edges)-1):quad(ADD,[edges[i][0],edges[i][1],edges[i+1][1],edges[i+1][0]],['#AC909E','#887383'][i%2],4)
@njit
def draw_tri(im,zbuf,ids,uv,depth,c,ident):
 h,w=zbuf.shape
 x0=max(0,int(np.floor(np.min(uv[:,0]))));x1=min(w-1,int(np.ceil(np.max(uv[:,0]))));y0=max(0,int(np.floor(np.min(uv[:,1]))));y1=min(h-1,int(np.ceil(np.max(uv[:,1]))))
 a,b=uv[0];d,e=uv[1];g,k=uv[2];den=(e-k)*(a-g)+(g-d)*(b-k)
 if abs(den)<1e-10:return
 for y in range(y0,y1+1):
  for x in range(x0,x1+1):
   l=((e-k)*(x+.5-g)+(g-d)*(y+.5-k))/den;m=((k-b)*(x+.5-g)+(a-g)*(y+.5-k))/den;n=1-l-m
   if min(l,m,n)<-1e-7:continue
   z=1/(l/depth[0]+m/depth[1]+n/depth[2])
   if z<zbuf[y,x]:
    zbuf[y,x]=z;ids[y,x]=ident
    fog=1-np.exp(-z*.008)
    for i in range(3):im[y,x,i]=c[i]*(1-fog)+np.array([82.,106.,118.])[i]*fog

def clip(poly):
 out=[]
 for a,b in zip(poly,np.roll(poly,-1,axis=0)):
  ia=a[2]<=-.05;ib=b[2]<=-.05
  if ia:out.append(a)
  if ia!=ib:out.append(a+(b-a)*(-.05-a[2])/(b[2]-a[2]))
 return out

def render(frame,expanded):
 _,_,pos,q,f=frame; R=Rotation.from_quat(q).as_matrix();im=np.empty((H,W,3),np.uint8);im[:]=[82,106,118];zbuf=np.full((H,W),np.inf);ids=np.zeros((H,W),np.uint8)
 for v,c,id in BASE+(ADD if expanded else []):
  v=(v-np.array(pos))@R;poly=clip(v)
  if len(poly)<3:continue
  for i in range(1,len(poly)-1):
   v=np.array([poly[0],poly[i],poly[i+1]]);depth=-v[:,2];uv=np.column_stack([W*(.5+f*v[:,0]/(36*depth)),H*(.5-f*v[:,1]/(20.25*depth))]);draw_tri(im,zbuf,ids,uv,depth,c,id)
 return im,ids

def font(size,bold=False):
 path=os.environ.get('GAZE_FONT_BOLD' if bold else 'GAZE_FONT_REGULAR')
 if path: return ImageFont.truetype(path,size)
 try: return ImageFont.truetype('DejaVuSans-Bold.ttf' if bold else 'DejaVuSans.ttf',size)
 except OSError: return ImageFont.load_default(size=size)
rows=[];pairs=[]
for k,frame in enumerate(S['frames'],1):
 f,name,pos,q,lens=frame; ims=[];masks=[]
 for ver,expanded in [('V293',False),('V294',True)]:
  im,mask=render(frame,expanded);p=OUT/ver;p.mkdir(exist_ok=True);fn=f'KF{k:02d}_F{f:03d}_{f/24:06.3f}s.png';Image.fromarray(im).save(p/fn);ims.append(Image.fromarray(im));masks.append(mask)
 changed=np.count_nonzero(np.any(np.asarray(ims[0])!=np.asarray(ims[1]),axis=2));added=np.count_nonzero(masks[1]>=3);basechar=np.count_nonzero(masks[0]==2);newchar=np.count_nonzero(masks[1]==2);lost=np.count_nonzero((masks[0]==2)&(masks[1]!=2));oldcovered=np.count_nonzero((masks[0]==1)&(masks[1]>=3));rows.append(dict(kf=f'KF{k:02d}',frame=f,time_s=f/24,phase=name,x=pos[0],y=pos[1],z=pos[2],qx=q[0],qy=q[1],qz=q[2],qw=q[3],focal_mm=lens,new_visible_pct=added/(W*H)*100,changed_pct=changed/(W*H)*100,character_pixels_v293=basechar,character_pixels_v294=newchar,character_pixels_lost=lost,existing_geometry_pixels_covered=oldcovered));pairs.append(ims);print(k,name,rows[-1]['new_visible_pct'],lost,flush=True)
with (OUT/'camera_and_metrics.csv').open('w', encoding='utf-8', newline='') as file:w=csv.DictWriter(file,fieldnames=rows[0]);w.writeheader();w.writerows(rows)
# 2 readable 5-pair sheets plus all-pair compact overview
for ix,indices in enumerate([range(5),range(5,10),range(10)]):
 tw=768 if ix<2 else 576;th=tw*9//16;pad=34;gap=18;rowh=th+67;sw=2*tw+2*pad+gap;sh=155+len(indices)*rowh+55;sheet=Image.new('RGB',(sw,sh),'#182932');d=ImageDraw.Draw(sheet);d.text((pad,24),'THE GAZE  /  ENHANCED SPATIAL DEPTH',font=font(30 if ix<2 else 24,True),fill='#F0E9DB');d.text((pad,67),'IDENTICAL CAMERA  |  STATIC 3D PROXY  |  24 FPS',font=font(18),fill='#A7BDC4');d.text((pad,113),'V2.9.3   BASE',font=font(20,True),fill='#C6D1D2');d.text((pad+tw+gap,113),'V2.9.4   EXTENDED',font=font(20,True),fill='#D7BEA1');
 for m,i in enumerate(indices):
  y=155+m*rowh;r=rows[i];d.text((pad,y),f"{r['kf']}   {r['time_s']:06.3f}s   /   {r['phase']}",font=font(19,True),fill='#F0E9DB');d.text((pad+tw+gap,y),f"{r['focal_mm']:.1f} mm   |   added: {r['new_visible_pct']:.2f}%",font=font(18),fill='#A7BDC4');
  for col,im in enumerate(pairs[i]):sheet.paste(im.resize((tw,th),Image.Resampling.LANCZOS),(pad+col*(tw+gap),y+32));
  d.line((pad,y+rowh-12,sw-pad,y+rowh-12),fill='#38505C')
 d.text((pad,sh-39),'Flat-shaded geometry; no final character mesh, cloth simulation, DOF or motion blur.',font=font(15),fill='#A7BDC4');sheet.save(OUT/(['comparison_01-05.png','comparison_06-10.png','comparison_all.png'][ix]))
