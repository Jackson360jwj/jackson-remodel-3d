import * as T from './three.js'

// Repeatable finish samples. The slab uses room coordinates across the sink cutout.
let seed=31
const random=()=>((seed=Math.imul(seed,1664525)+1013904223>>>0)/4294967296)
function surface(w,h,paint){
 const c=document.createElement('canvas')
 c.width=w;c.height=h;paint(c.getContext('2d'),w,h)
 const t=new T.CanvasTexture(c)
 t.wrapS=t.wrapT=T.RepeatWrapping;t.anisotropy=4;t.colorSpace=T.SRGBColorSpace
 return t
}
function stroke(g,x,y,width,color,points){
 g.beginPath();g.moveTo(x,y)
 for(const p of points)g.lineTo(...p)
 g.lineWidth=width;g.strokeStyle=color;g.stroke()
}
const wood=surface(1024,256,(g,w,h)=>{
 g.fillStyle='#e1c9bd';g.fillRect(0,0,w,h)
 for(let j=0;j<1700;j++){
  const y=random()*h,x=random()*1400-460
  const curve=u=>y+Math.sin(u*.009+y*.03)*4+Math.sin(u*.019+y*.09)*1.8
  stroke(g,x,curve(x),random()*1.8,random()<.55?'#672c1938':'#fff8ef4a',
   Array.from({length:30},(_,i)=>[x+i*16,curve(x+i*16)+random()]))
 }
 for(let y of [0,h-2])g.fillRect(0,y,w,2)
})
const granite=surface(1024,1024,(g,w,h)=>{
 g.fillStyle='#f4eee4';g.fillRect(0,0,w,h)
 for(let i=0;i<95;i++){
  let x=random()*1650-300,y=-20
  const points=Array.from({length:40},()=>[x+=random()*60-24,y+=30])
  g.shadowColor='#947f6d';g.shadowBlur=16
  stroke(g,points[0][0],0,random()*6,'#ae91782b',points)
  g.shadowBlur=0
 }
 for(let i=0;i<165000;i++){
  g.fillStyle=['#8a705b88','#fffefdbe','#44363480','#bda48994'][i%4]
  g.fillRect(random()*w,random()*h,random()*3,random()*2.5)
 }
})
const steel=surface(512,512,(g,w,h)=>{
 const grad=g.createLinearGradient(0,0,w,0)
 ;['#b9bdc1','#fafafa','#d1d3d4','#fff','#b4b6b8'].forEach((c,i)=>grad.addColorStop(i/4,c))
 g.fillStyle=grad;g.fillRect(0,0,w,h)
 for(let i=0;i<h;i++){g.fillStyle=random()<.5?'#ffffff20':'#32323212';g.fillRect(0,i,w,1)}
})
const linen=surface(256,256,(g,w,h)=>{
 g.fillStyle='#faf8f4';g.fillRect(0,0,w,h)
 for(let i=0;i<w;i+=3){g.fillStyle='#715f4535';g.fillRect(i,0,1,h);g.fillRect(0,i,w,1)}
})
const finishes={Cherry:wood,Walnut:wood,Granite:granite,'Brushed steel':steel,Linen:linen,Blue:linen,Taupe:linen}
export function material([name,c,m,r,e]){
 const color=new T.Color(...c),map=finishes[name]||null
 if(name==='Cherry')color.multiplyScalar(1.28)
 const mat=new T.MeshStandardMaterial({color,map,metalness:m,roughness:r,emissive:color,emissiveIntensity:e*.32})
 if(map){mat.bumpMap=map;mat.bumpScale=name==='Granite'?.025:.055}
 return mat
}
export function mappedBox(cube,name,x,z,w,d){
 if(!['Granite','Cherry'].includes(name))return cube
 const geom=cube.clone(),uv=geom.attributes.uv
 // Top/bottom faces of BoxGeometry.
 for(let i=8;i<16;i++){
  const u=uv.getX(i),v=uv.getY(i)
  if(name==='Granite')uv.setXY(i,(x+(u-.5)*w)/54,(z+(.5-v)*d)/54)
  else uv.setXY(i,x*.071+u*w/80,.02+v*.96)
 }
 return geom
}
export function studio(scene){
 const room=surface(512,256,(g,w,h)=>{
  g.fillStyle='#77716b';g.fillRect(0,0,w,h)
  g.fillStyle='#b3ada6';g.fillRect(0,0,w,93)
  g.fillStyle='#3a2118';g.fillRect(0,158,w,98)
  for(const x of [28,59,208,390]){g.fillStyle='#fffdf5';g.fillRect(x,68,26,84)}
 })
 room.mapping=T.EquirectangularReflectionMapping
 scene.environment=room
}
