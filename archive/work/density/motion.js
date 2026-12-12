// One piece of timber remains in shot on both sides of the background cut.
function carry(dt){
 const p=sat(dt/1.59),q=smooth((dt+.455)/.99),z=smooth((p-.62)/.38);
 const x=lerp(849-230*q+198*smooth(p/.76),diskX,z);
 const y=lerp(651-295*q-42*sin(Math.PI*q)+12*sin(8*p),diskY,z);
 const size=lerp(1.52+.16*sin(4*p),2.88,z);
 group(x,y,(1-z)*(-.09-.08*sin(q*4)),size,()=>{
  const d=lerp(1.03,.24,z);
  g.save();g.scale(d,1);g.drawImage(bough,-805,-96,900,192);g.restore();
  const raised=smooth((dt+.69)/.27);
  if(raised>0)for(let i of [-116,-127,-454,-466])rope(i*d-56,-75-490*raised,i*d,-73,8);
 });
 group(x,y,-.16+.48*p,size,()=>{g.scale(.72+z*.28,1);paste(face,0,0,186,186)});
}
function first(p){
 bg(0,47-88*p,0);
 group(0,0,0,1,()=>{
  for(let i=0;i<5;i++){
    let y=646+(i%2)*54;
    timber(357+i*241-40*p,y,.76+.11*i,-.23+i*.061,.9);
  }
  const angle=.093*Math.sin(p*5.3-.3);
  group(733,-116,angle,1+.04*p,()=>{
    rope(-28,0,0,268,8);rope(27,0,0,268,8);
    paste(bile,0,406,280,386)
  });
  const fall=sat((p-.40)/.314),x=733-Math.sin(angle)*589,y=464+fall*fall*84;
  if(p<.72)group(x,y,.05,.2+smooth(p/.43)*1.46,()=>{
   path('M0 -24 Q-19 5 0 10 Q19 5 0 -24','#ffc154');dot(-3,1,3.1,'#fffae1')});
  let u=sat((p-.7)/.19);if(u>0)fade(1-u,()=>{
    for(let k=0;k<18;k++)dot(751+cos(k*18)*u*92,547-u*(30+(k%5)*22)+u*u*72,2.8-k%3*.75,'#ffbf55')});
  for(let i=0;i<4;i++)timber(279+i*379-138*p,765+.01*i,1.19,-.23+.15*(i%3),.87);
 });
 carry((p-1)*1.64);
}
function second(p){
 bg(1,29-60*p,-6*p);
 g.drawImage(overhang,-150+85-145*p,0,1580,850);
 for(let i=0;i<12;i++){fill('#f1ad5833',0,606+i*12,1280,2)}
 carry(p*1.59);
}
function third(p){
 const yaw=Math.sin(p*Math.PI)*.62;
 const zoom=Math.pow(sat((p-.68)/.32),3);
 const size=(1-.106*sin(p*4.4))*(1+zoom*12.6);
 bg(2,-36*p,0);
 g.drawImage(overhang,-202-100*p,-93,1810,900);
 if(p>.62)fade(smooth((p-.62)/.32),()=>bg(3));
 for(let i of [-1,1]){
 group(692+i*(478+zoom*1060),330,-.25+i*.21+sin(p*4)*.16,1+zoom*1.4,()=>{
 path('M-99 -710Q130 -183 55 40T240 712L42 771 Q-146 300 -88 126T-253 -710Z',lin(-166,0,122,0,'#310916','#9e180d','#d75120','#710e0c','#240e16'))})}
 group(diskX,diskY,-.1*sin(p*4.2),size,()=>{
  g.scale(Math.cos(yaw),1);
  for(let i=9;i>0;i--)group(i*2*sin(yaw),2,0,1,()=>ring(231,75,i%3?'#224537':'#4c785f'));
  group(0,0,.3+p*.6,1,()=>paste(jade,0,0,520,520));
  g.save();g.beginPath();g.arc(0,0,231,0,tau);g.arc(0,0,75,0,tau,true);g.clip('evenodd');
  const x=lerp(-440,480,smooth((p-.02)/.76));
  fill(lin(x-108,-35,x+96,32,'#fffbd100','#ffefae22','#f8ffe98c','#e8feff33','#aee6eb00'),-245,-245,490,490);
  g.restore()
 });
 if(p>.89)fade(smooth((p-.89)/.11),()=>bg(3));
}
function fourth(p){
 let t=smooth(p/.7);
 bg(3,78*t,-99*t);
 let h=lerp(427,328,t);
 for(let j=0;j<115;j++){
  let k=j/115,u=(745+78*t)+sin(p*5+j*3.4)*177,v=h+Math.pow(k,1.83)*410;
  fill('#f3eab63e',u+14*sin(p*11+18*k),v,7+62*k+10*sin(j*6.2),.6+k*2);
 }
 for(let j of [0,1,2]) {
  let f=(p*.82+j*.33)%1;
  g.save();g.translate(812,477);g.scale(1,.16);dot(0,0,455*f,'rgba(213,233,208,'+(.68*(1-f))+')',2);g.restore()
 }
 const unfold=smooth(p/.65),px=lerp(1500,713,smooth(p/.46));
 group(px,588-unfold*77,-.17+.085*p,1.05,()=>{
  g.scale(1,.83);
  const span=7+unfold*59;
  const pos=i=>[(i-6)*span,9*Math.sin(i*.89+p*5.3)+1.5*(i-6)**2+45*(1-unfold)];
  for(let i=14;i>=0;i--){
   let [x,y]=pos(i);
   group(x,y,.007*(i-6),1,()=>{
    g.scale(Math.max(.21,span/66),1);
    paste(slip[i],0,0,70,500);
    fade(.52*Math.abs(Math.sin(i*.78+p*3.4))*(i===6?.35:1),()=>fill('#160e14',-33,-244,66,488))
   })
  }
 });
 fill(lin(0,496,0,750,'#10181600','#010f19cc'),0,496,1280,254);
 fade(smooth(p/.17),()=>{for(let i=0;i<7;i++){
 let x=1160-i*112-p*300,y=259+21*i+sin(i*19+p*6)*46;
 group(x,y,i+p*4,.41+.12*i,()=>path('M-21 0Q0 -18 27 1Q0 7 -21 0','#bc451c'))}});
}
const cuts=[0,1.64,3.23,4.71,6.30],titles=['尝胆','徙木','归赵','离骚'],shots=[first,second,third,fourth];
function draw(seconds,words=true){
 let t=Math.min(6.29999,Math.max(0,seconds)),i=cuts.findLastIndex(b=>t>=b);
 const p=(t-cuts[i])/(cuts[i+1]-cuts[i]);g=main;
 g.setTransform(canvas.width/1280,0,0,canvas.height/720,0,0);
 fill('#161817',0,0,1280,720);shots[i](p);finish(t,titles[i],words?(i===2?1-smooth((p-.80)/.11):i===3?smooth(p/.07):1):0);return i;
}
window.draw=draw;
draw(0);
