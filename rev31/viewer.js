import {studio,material,mappedBox} from './materials.js?v=window1'
import * as T from './three.js'
import {OrbitControls} from './controls.js'
const $=q=>document.querySelector(q), main=$('main'), renderer=new T.WebGLRenderer({antialias:true})
renderer.setPixelRatio(Math.min(devicePixelRatio,2))
main.prepend(renderer.domElement)
const scene=new T.Scene(),camera=new T.PerspectiveCamera(68,1,.25,4000),controls=new OrbitControls(camera,renderer.domElement)
scene.background=new T.Color(0xe6e2d9)
const [palette,parts]=await fetch('model.json?v=window1').then(r=>r.json())
const upper=new T.Group()
scene.add(upper)
studio(scene)
const mats=palette.map(material)
renderer.shadowMap.enabled=true
renderer.shadowMap.type=T.PCFSoftShadowMap
const cube=new T.BoxGeometry(),round=new T.CylinderGeometry(.5,.5,1,32)
for(const [x,y,z,w,h,d,i,a,roof,cylinder] of parts){
 const o=new T.Mesh(cylinder?round:mappedBox(cube,palette[i][0],x,z,w,d),mats[i])
 o.castShadow=!roof && !['Daylight','Plaster','Light','Cherry'].includes(palette[i][0])
 o.receiveShadow=true
 o.scale.set(w,h,d);o.position.set(x,y,z);o.rotation.y=-a
 ;((roof || (y>=199 && z>330 && x>90 && x<170 && y<=220))?upper:scene).add(o)
}
scene.add(new T.HemisphereLight(0xfff9ef,0xe7d3c4,1.04))
const sun=new T.DirectionalLight(0xfff4df,1.15);sun.position.set(550,427,312);sun.target.position.set(100,0,266)
sun.castShadow=true
sun.shadow.mapSize.set(2048,2048)
Object.assign(sun.shadow.camera,{left:-360,right:360,top:350,bottom:-350,near:10,far:1200})
sun.shadow.camera.updateProjectionMatrix()
sun.shadow.normalBias=.28;sun.shadow.bias=-.00012
scene.add(sun,sun.target)
for(const [x,y,z] of [[90,95,160],[182,100,45],[255,85,207],[115,147,440],[17,92,211]]){
 const l=new T.PointLight(0xfff3dd,1450,290,1.9);l.position.set(x,y,z);scene.add(l)
}
const views=[
 ['Cooktop',[140,64,51],[140,78,345],5],
 ['Garage',[-6,64,148],[145,49,149],6],
 ['Hallway',[20,64,150],[20,55,325],7],
 ['Kitchen',[140,64,339],[140,51,30],1],
 ['Work aisle',[90,64,306],[144,46,72],2],
 ['Dining nook',[284,64,257],[96,48,170],3],
 ['Living room',[141,64,341],[110,95,530],4],
 ['Mudroom',[20,64,282],[36,52,123]],
 ['Overview',[481,650,690],[92,25,268]],
 ['Plan',[92,1600,282],[92,0,281.99]]
]
let index=0,photo=false
const buttons=views.map(([label],n)=>{const el=document.createElement('button');el.textContent=label;el.onclick=()=>{index=n;show()};$('nav').append(el);return el})
function draw(){renderer.render(scene,camera)}
function resize(){
 let w=main.clientWidth,h=main.clientHeight
 renderer.setSize(w,h,false);camera.aspect=w/h
 camera.fov=index===9?2*Math.atan(Math.max(343,270/camera.aspect)/1600)*180/Math.PI:index===8?Math.max(58,Math.min(115,54/camera.aspect)):camera.aspect<1?86:65
 camera.updateProjectionMatrix();draw()
}
function show(){
 let [label,p,t,file]=views[index]
 if(!file)photo=false
 $('#still').hidden=!photo
 if(photo)$('#still').src='0'+file+'.jpg?v=window1'
 $('#photo').disabled=!file
 $('#title').textContent=label+(photo?' · Concept':'')
 $('#hint').textContent=photo?'Concept image · Use Explore 3D to check the layout.':'Drag to look around · Pinch or scroll to adjust · Right-drag to pan · Foyer, windows and stairs approximate'
 buttons.forEach((b,n)=>b.setAttribute('aria-pressed',index===n))
 $('#model').setAttribute('aria-pressed',!photo);$('#photo').setAttribute('aria-pressed',photo)
 upper.visible=index<8;controls.enabled=!photo
 camera.position.set(...p);controls.target.set(...t)
 if(index<8) controls.target.lerp(camera.position,.997)
 controls.minDistance=index<8?.4:5
 controls.maxDistance=index<8?12:3200
 controls.maxPolarAngle=Math.PI*.96;controls.update();resize()
}
$('#model').onclick=()=>{photo=false;show()}
$('#photo').onclick=()=>{photo=true;show()}
$('#measure').onclick=e=>{let d=$('#dims');d.hidden=!d.hidden;e.currentTarget.setAttribute('aria-pressed',!d.hidden)}
renderer.domElement.addEventListener("wheel", e=>{
 if(index>=8)return
 e.preventDefault();e.stopImmediatePropagation()
 camera.fov=T.MathUtils.clamp(camera.fov+e.deltaY*.04,28,105)
 camera.updateProjectionMatrix();draw()
},{capture:true,passive:false})
controls.addEventListener('change',draw)
new ResizeObserver(resize).observe(main);show()
