'use strict';
const canvas=document.querySelector('canvas'),main=canvas.getContext('2d',{alpha:false});
const diskX=745,diskY=322,tau=Math.PI*2, {sin,cos}=Math;
let g=main,seed=1;function r(){seed=seed*16807%2147483647;return seed/2147483647}
const sat=x=>Math.max(0,Math.min(1,x)),smooth=x=>(x=sat(x),x*x*(3-2*x)),lerp=(a,b,f)=>a+(b-a)*f;
function group(x,y,a,s,paint){g.save();g.translate(x,y);g.rotate(a);g.scale(s,s);paint();g.restore()}
function fade(n,paint){if(n>0){g.save();g.globalAlpha*=sat(n);paint();g.restore()}}
function fill(c,x,y,w,h){g.fillStyle=c;g.fillRect(x,y,w,h)}
function grad(obj,c){c.forEach((k,i)=>obj.addColorStop(i/(c.length-1),k));return obj}
function lin(x,y,u,v,...c){return grad(g.createLinearGradient(x,y,u,v),c)}
function glow(x,y,d,...c){return grad(g.createRadialGradient(x,y,0,x,y,d),c)}
function path(d,c,w=0){const h=new Path2D(d);if(w){g.lineWidth=w;g.strokeStyle=c;g.stroke(h)}else{g.fillStyle=c;g.fill(h)}}
function dot(x,y,d,c,w=0){g.beginPath();g.arc(x,y,d,0,tau);if(w){g.strokeStyle=c;g.lineWidth=w;g.stroke()}else{g.fillStyle=c;g.fill()}}
function layer(w,h,fn,k=1.5){const b=document.createElement('canvas');b.width=Math.round(w*k);b.height=Math.round(h*k);let old=g;g=b.getContext('2d');g.scale(k,k);fn();g=old;return b}
function panel(w,h,fn){return layer(w,h,()=>{g.translate(w/2,h/2);fn()})}
function paste(b,x,y,w,h){g.drawImage(b,x-w/2,y-h/2,w,h)}
function ring(a,b,c){g.beginPath();g.arc(0,0,a,0,tau);g.arc(0,0,b,0,tau,true);g.fillStyle=c;g.fill('evenodd')}
function rope(x1,y1,x2,y2,w=8){
 const len=Math.hypot(x2-x1,y2-y1);group(x1,y1,Math.atan2(y2-y1,x2-x1),1,()=>{
 fill(lin(0,-w/2,0,w/2,'#ee8751','#bb3219','#671512'),0,-w/2,len,w);
 for(let i=0;i<len-4;i+=4)path('M'+i+' '+(-w/2)+'l3 '+w,'#ffcc8042',1);
 })}
function mountains(y,height,col,phase){
 let p='M-200 850';for(let x=-200;x<=1520;x+=4){
 let f=x*.007+phase;p+='L'+x+' '+(y-height*(.55+.34*cos(f)+.2*sin(2.8*f)+.07*sin(f*6.2)+.028*sin(f*13)+r()*.048))}
 path(p+'V850Z',col)
}
function tower(x,y,w,h,col){
 group(x,y,0,w/380,()=>{
 const H=h*380/w;
 fill(col,-159,-H,318,H);fill(col,-183,-H+4,366,10);
 path('M-213 '+(-H-38)+' Q-187 '+(-H-10)+' -128 '+(-H-39)+' L-106 '+(-H-64)+' H106 l22 25 q59 29 85 1 q-17 43 -98 43 H-115 Q-196 '+(-H-2)+' -213 '+(-H-38),col);
 fill(col,-114,-H-65,228,7);
 for(let i=-4;i<=4;i++){fill('#0e1b2070',i*35-10,-H+19,20,Math.max(0,H-29));fill('#ffd08055',i*35-10,-H+20,2,Math.max(0,H-32))}
 })
}
function sky(which){
 const night=which===3;
 const col=[['#1b3034','#d17c4b','#f6c37f'],['#77392b','#f39451','#ffdea0'],['#42181b','#af3722','#d9945a'],['#061722','#16505c','#658c88']][which];
 fill(lin(0,-80,0,520,...col),-100,-100,1480,920);
 const x=which===0?906:which===1?620:diskX,y=night?diskY:which===2?diskY:226;
 const radius=[113,150,68,56][which];
 dot(x,y,370,glow(x,y,370,night?'#99e0cf6a':'#ffc15677','#fac37300'));
 dot(x,y,radius,night?'#f6edcc':'#ffe3a4');
 for(let i=0;i<70;i++){let u=r()*1420-50,v=40+r()*380;fill(night?'#c2fff00a':'#fff5b215',u,v,r()*290,.5+r()*2)}
 for(let k=0;k<4;k++){
  const base=night?418:401;
  mountains(base+k*37,night?55+k*4:117+k*5,(night?['#476a70','#305562','#24404c','#102932']:['#a66448','#784738','#543430','#262427'])[k],k+which*3);
 }
 if(which===0)for(let i=0;i<7;i++)tower(230+i*180,465,150+r()*90,70+r()*25,'#242528')
 if(which===1){for(let i=-5;i<=5;i++)tower(640+i*135,472,130,75+r()*20,'#733825');tower(650,457,240,132,'#6d3427');tower(650,305,163,38,'#6d3427')}
 if(which===2)for(let i=-1;i<=1;i+=2)for(let j=0;j<5;j++)tower(745+i*(180+j*82),475,190,54+j*40,'#6c201d');
 fill(lin(0,427,0,820,...(night?['#588482','#123641','#06161d']:['#b57545','#733921','#130e14'])),-100,427,1500,430);
 for(let j=0;j<1150;j++){
 let v=430+r()**2*360,u=x+(r()-.5)*(44+(v-429)*1.46);
 fill(night?'#fcf0bf33':'#ffd68127',u,v,r()*(v-380)*.26,1+r()*1.6)}
}
const back=Array.from({length:4},(_,i)=>layer(1480,920,()=>{g.translate(100,100);sky(i)}));
function bg(i,x=0,y=0){g.drawImage(back[i],x-100,y-100,1480,920)}
const grain=layer(576,410,()=>{
 const img=g.createImageData(576,410);for(let i=0;i<img.data.length;i+=4){let v=r()*255;img.data[i]=img.data[i+1]=img.data[i+2]=v;img.data[i+3]=27}g.putImageData(img,0,0);
},1);
function finish(t,title,words){
 g.save();g.globalCompositeOperation='overlay';
 for(let i=-1;i<5;i++)for(let j=-1;j<4;j++)g.drawImage(grain,i*384+Math.floor(t*30)%3*2,j*273,384,273);
 g.restore();
 fill(glow(685,330,801,'#08101300','#08101300','#05081086'),0,0,1280,720);
 for(let i=0;i<88;i++){let x=(i*681.561+t*(35+i%11))%1330-20,y=640-(i*241.283+t*23)%660;
 dot(x,y+sin(i+t*1.6)*16,.45+(i%6)*.32,'#ffdf9766')}
 fade(words,()=>{
 fill(lin(0,0,387,0,'#0e0d14ac','#100e1400'),0,0,387,720);
 group(148,286,0,1,()=>{
 g.font='100px "STXingkai","STXinwei","KaiTi",serif';g.textAlign='center';g.textBaseline='middle';
 g.shadowColor='#110b08';g.shadowBlur=13;g.fillStyle='#fff2cf';g.fillText(title[0],0,0);g.fillText(title[1],0,107);
 g.shadowBlur=0;fill('#db3621',-10,-106,20,20);fill('#f6c190',-5,-101,10,10);
 fill('#efce8666',-1,167,1,79)
 })})
}
