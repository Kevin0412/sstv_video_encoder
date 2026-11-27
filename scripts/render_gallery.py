import ast
from pathlib import Path
import numpy as np
from PIL import Image,ImageDraw
out=Path("render-output");out.mkdir(exist_ok=True)
preview=Path("docs/generated");preview.mkdir(parents=True,exist_ok=True)
tree=ast.parse(Path("encode.py").read_text())
fn=next(x for x in tree.body if isinstance(x,ast.FunctionDef) and x.name=="encode")
env={}
exec(compile(ast.Module(body=[fn],type_ignores=[]),"encode.py","exec"),env)
img=np.zeros((256,320,3),np.uint8)
frames=[]
for n in range(96):
    im=Image.new("L",(64,40))
    d=ImageDraw.Draw(im)
    x=n%48
    d.ellipse((x,8,x+13,21),fill=255)
    d.rectangle((45-x//2,26,55-x//2,31),fill=255)
    env["encode"](img,np.asarray(im),n)
    frames.append(im.resize((320,200),Image.Resampling.NEAREST))
encoded=Image.fromarray(img[:,:,::-1])
encoded.save(out/"encoded.png")
frames[0].save(out/"input.gif",save_all=True,append_images=frames[1:],duration=100,loop=0)
(preview/"input.gif").write_bytes((out/"input.gif").read_bytes())
encoded.resize((640,512),Image.Resampling.NEAREST).save(preview/"preview.webp",quality=90)
