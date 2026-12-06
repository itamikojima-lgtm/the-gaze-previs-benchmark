# SPDX-License-Identifier: MIT
"""Reproduce the 120 Hz static proxy checks with the pinned V2.9.3 source."""
import argparse, pathlib, hashlib, json, numpy as np
from build_overlay import D,SHA,BLOCKS,RIBBONS

def main():
 ap=argparse.ArgumentParser();ap.add_argument('source',type=pathlib.Path);a=ap.parse_args();raw=a.source.read_bytes();assert hashlib.sha1(f'blob {len(raw)}\0'.encode()+raw).hexdigest()==SHA,'Source SHA mismatch';j=json.loads(raw)
 boxes=[]
 for id,c,s in BLOCKS:
  c,s=np.array(c),np.array(s);boxes.append((id,c-s/2,c+s/2))
 for i in range(144):
  theta=np.array([i,i+.5,i+1])*2*np.pi/144
  pts=np.array([[r*np.cos(t),-9+r*np.sin(t)] for r in [38.5,42] for t in theta]);lo=pts.min(axis=0)-.012;hi=pts.max(axis=0)+.012
  boxes.append(('R02',np.r_[lo,-23.2],np.r_[hi,-20.8]))
 for id,pts,w in RIBBONS:
  for x,y in zip(pts[:-1],pts[1:]):boxes.append((id,np.minimum(x,y)-w/2-.25,np.maximum(x,y)+w/2+.25))
 ids=[b[0] for b in boxes];lo=np.array([b[1] for b in boxes]);hi=np.array([b[2] for b in boxes]);n=np.array(j['camera']['nodes_t_xyz_vxyz']);o=np.array(j['camera']['orientation_samples_t_qxyzw_focal_mm']);p=n[:,1:4];delta=np.maximum(np.maximum(lo[None]-p[:,None],p[:,None]-hi[None]),0);d=np.linalg.norm(delta,axis=-1);per={}
 for id in dict.fromkeys(ids):
  k=np.flatnonzero(np.array(ids)==id);t,b=np.unravel_index(np.argmin(d[:,k]),(len(p),len(k)));per[id]={'distance_m':float(d[t,k[b]]),'time_s':float(n[t,0])}
 pairs=set();old=set()
 for i,id in enumerate(ids):
  for k in range(i+1,len(ids)):
   if ids[k]!=id and np.all(lo[i]<hi[k]) and np.all(hi[i]>lo[k]):pairs.add(tuple(sorted([id,ids[k]])))
  for b in j['structures']:
   if np.all(lo[i]<b['max_xyz']) and np.all(hi[i]>b['min_xyz']):old.add((id,b['id']))
 rays=hits=0;targets=np.array(list(j['character']['joint_landmarks_xyz'].values()))
 for i in range(len(p)):
  v=targets-p[i];u=-o[i,1:4];w=o[i,4];t=2*np.cross(u,v);q=v+w*t+np.cross(u,t);z=-q[:,2];valid=z>0;uv=np.full((len(z),2),np.inf);uv[valid,0]=.5+q[valid,0]*o[i,5]/(z[valid]*36);uv[valid,1]=.5-q[valid,1]*o[i,5]/(z[valid]*20.25)
  for target in targets[valid & np.all((uv>=0)&(uv<=1),axis=1)]:
   rays+=1;v=target-p[i];l=np.zeros(len(boxes));h=np.ones(len(boxes));ok=np.ones(len(boxes),bool)
   for k in range(3):
    if abs(v[k])<1e-9:ok&=(p[i,k]>=lo[:,k])&(p[i,k]<=hi[:,k]);continue
    x=(lo[:,k]-p[i,k])/v[k];y=(hi[:,k]-p[i,k])/v[k];l=np.maximum(l,np.minimum(x,y));h=np.minimum(h,np.maximum(x,y))
   hits+=int(np.any(ok&(l<=h)))
 result={'sample_count':len(n),'proxy_count':len(boxes),'min_center_distance_by_object':per,'in_frame_joint_rays':rays,'new_occlusions':hits,'new_old_structure_overlap_pairs':sorted(old),'new_distinct_object_overlap_pairs':sorted(pairs)};print(json.dumps(result,indent=2));assert len(n)==1801 and len(boxes)==172 and rays==29916 and hits==0 and not old and not pairs and abs(per['N01']['distance_m']-16.36963665244656)<1e-8
if __name__=='__main__':main()
