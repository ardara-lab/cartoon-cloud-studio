import * as THREE from '/benchmarks/threejs/node_modules/three/build/three.module.js';

const W=540,H=960;
const scene=new THREE.Scene();
scene.background=new THREE.Color(0x111426);
scene.fog=new THREE.Fog(0x111426,12,24);
const camera=new THREE.PerspectiveCamera(39,W/H,0.1,80);
camera.position.set(0,-10.8,3.1);
camera.up.set(0,0,1);
camera.lookAt(0,1.05,1.65);
const renderer=new THREE.WebGLRenderer({antialias:true,alpha:false,preserveDrawingBuffer:true});
renderer.setSize(W,H,false);
renderer.setPixelRatio(1);
renderer.shadowMap.enabled=true;
renderer.shadowMap.type=THREE.PCFSoftShadowMap;
renderer.outputColorSpace=THREE.SRGBColorSpace;
renderer.toneMapping=THREE.ACESFilmicToneMapping;
renderer.toneMappingExposure=1.15;
document.body.appendChild(renderer.domElement);

const mat=(color,roughness=.85)=>new THREE.MeshStandardMaterial({color,roughness});
const plaster=mat(0x9e5030),teal=mat(0x0b3b40),ochre=mat(0xf28c29),stone=mat(0x22294a),cream=mat(0xfad394),ink=mat(0x080910),skin=mat(0xeeb080),cloth=mat(0x243b85),leaf=mat(0x205838);
function box(name,pos,size,m,bevel=.05){
 const g=new THREE.BoxGeometry(...size);const o=new THREE.Mesh(g,m);o.name=name;o.position.set(...pos);o.castShadow=true;o.receiveShadow=true;scene.add(o);
 const edges=new THREE.LineSegments(new THREE.EdgesGeometry(g,35),new THREE.LineBasicMaterial({color:0x211c25,transparent:true,opacity:.48}));
 edges.position.copy(o.position);edges.rotation.copy(o.rotation);scene.add(edges);return o;
}
function sphere(name,pos,scale,m){const o=new THREE.Mesh(new THREE.SphereGeometry(1,24,16),m);o.name=name;o.position.set(...pos);o.scale.set(...scale);o.castShadow=true;o.receiveShadow=true;scene.add(o);return o;}
box('Foreground cobbled ground',[0,.2,-.28],[8.5,8.5,.45],stone);
box('Rear wall',[0,3,2.1],[8,.35,5],plaster);
box('Left deep doorway',[-2.45,2.78,1.55],[1.45,.12,2.6],teal);
box('Door inset',[-2.45,2.68,1.5],[1.12,.08,2.25],stone);
box('Right window recess',[2.05,2.76,2.25],[1.85,.12,1.75],teal);
box('Window warm interior',[2.05,2.66,2.25],[1.55,.06,1.43],ochre);
for(const z of [1.42,3.08])box('Window horizontal frame',[2.05,2.55,z],[1.85,.12,.11],cream);
box('Window vertical frame',[2.05,2.54,2.25],[.11,.12,1.7],cream);
box('Market counter',[1.45,.5,.28],[1.8,.8,.55],teal);
box('Counter top',[1.45,.48,.59],[1.95,.9,.12],ochre);
for(const [x,z,s] of [[-3.1,1,.7],[-2.8,1.7,.52],[3.1,1,.75],[3.25,1.8,.55]])sphere('Stylized foliage cluster',[x,1.8,z],[s,.42,s],leaf);
sphere('2D character head',[-.65,-.35,2.02],[.48,.13,.48],skin);
box('2D character torso',[-.65,-.34,1.13],[.72,.16,1.05],cloth);
for(const [x,a] of [[-.95,-.25],[-.35,.25]]){const limb=box('Character arm cutout',[x,-.45,1.15],[.16,.15,.9],skin);limb.rotation.y=a;}
for(const [x,a] of [[-.83,-.08],[-.47,.08]]){const leg=box('Character leg cutout',[x,-.4,.42],[.19,.17,.85],ink);leg.rotation.y=a;}
for(const x of [-.81,-.49])sphere('Eye',[x,-.495,2.1],[.045,.025,.065],ink);
box('Mouth',[-.65,-.5,1.91],[.16,.025,.035],ink);

scene.add(new THREE.HemisphereLight(0xb8c7ff,0x3a2432,1.25));
const key=new THREE.DirectionalLight(0xffa45f,3.1);key.position.set(-3.5,-4.5,7);key.castShadow=true;key.shadow.mapSize.set(1024,1024);key.shadow.camera.left=-7;key.shadow.camera.right=7;key.shadow.camera.top=7;key.shadow.camera.bottom=-7;scene.add(key);
const fill=new THREE.DirectionalLight(0x657aff,1.45);fill.position.set(4,-1,4.5);scene.add(fill);
scene.add(new THREE.AmbientLight(0xffffff,.24));
renderer.render(scene,camera);
window.__BENCHMARK_READY__={width:W,height:H,objects:scene.children.length,renderer:renderer.info.render};
