import numpy as np
from PIL import Image
a=np.array(Image.open('/mnt/user-data/uploads/a7256f9c-image.png').convert('RGBA'))
al=a[:,:,3].astype(np.float32)
al=np.where(al<30,0,al)            # drop faint haze
a[:,:,3]=al.astype(np.uint8)
im=Image.fromarray(a)
ys,xs=np.where(a[:,:,3]>40)
box=(xs.min()-8,ys.min()-8,xs.max()+8,ys.max()+8); print(box)
full=im.crop(box); full.save('assets/accelsmith-logo-full.png'); print(full.size)
# mark = columns left of the arrow tip; find gap column between arrow and 'ACCEL'
col=(a[:,:,3]>40).sum(axis=0)
gaps=[x for x in range(box[0]+500,box[2]) if col[x]==0]
print(gaps[:5],gaps[-5:])
