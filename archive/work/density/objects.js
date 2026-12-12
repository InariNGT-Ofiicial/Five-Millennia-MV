const bough=panel(900,192,()=>{
 const pl=lin(0,-78,0,75,'#e6ab63','#86472b','#44201a','#29181b','#19161b');
 fill(pl,-448,-75,803,150);
 g.save();g.beginPath();g.rect(-448,-75,803,150);g.clip();
 for(let j=0;j<370;j++){let y=r()*146-73,x=-500+r()*865;
 path('M'+x+' '+y+'q70 '+(r()*10-5)+' '+(85+r()*425)+' '+(r()*7-4),r()<.5?'#ffdb7045':'#110f1dac',.3+r()*2)}
 g.restore();
 for(let i=0;i<4;i++)for(let j=0;j<8;j++){
 const x=-431+i*165+j*5;rope(x-7,-76,x+5,76,7)}
});
const face=panel(186,186,()=>{
 dot(0,0,81,'#241517');dot(0,0,76,lin(40,60,-40,-80,'#54301e','#d98d46','#ffcc77'));
 for(let i=0;i<34;i++){
 let p='';for(let j=0;j<74;j++){let a=j/73*tau,R=2+i*2.08+sin(a*5+i*.13)*1.28+r()*1.4;
 p+=(j?'L':'M')+(cos(a)*R-3)+' '+(sin(a)*R+6-i*.1)}
 path(p,i%4===0?'#ffdd827c':'#5b230e87',r()*2+.4)}
 for(let j=0;j<14;j++){let u=r()*tau;group(0,0,u,1,()=>path('M78 0L60 -1l-6 2L'+(38*r()+16)+' 0L56 -2L78 -4Z','#481f16bb'))}
 dot(0,0,79,'#ffcf7c',2)
});
function timber(x,y,s,a,depth){
 group(x,y,a,s,()=>{
   g.save();g.scale(depth,1);g.drawImage(bough,-805,-96,900,192);g.restore();
   paste(face,0,0,186,186);
 })
}
const bile=panel(280,386,()=>{
 const outline='M-5 -172 C-8 -49 -101 -63 -100 41 C-101 149 -28 137 -3 166 Q0 173 5 165 C31 137 103 140 97 32 C92 -57 16 -53 8 -171 Z';
 path(outline,glow(-26,12,145,'#a6aa53','#74792c','#274334','#131e1c','#b9632b'));
 g.save();g.clip(new Path2D(outline));
 for(let i=0;i<126;i++){
 const u=220*r()-110;
 path('M0 -139 C'+u+' -5 '+u*1.45+' 14 '+(u*.71)+' 160',i%3?'#041e1619':'#f2e18724',r()*1.5)}
 for(let i=0;i<970;i++){dot(r()*200-100,r()*300-134,r()*2,'#fdd98616')}
 g.restore();
 path(outline,lin(-100,0,100,0,'#af8050','#263f2d','#ffe992'),3);
 path('M-62 -18 Q-20 -68 -44 -21 Q-60 -5 -77 40 Q-85 15 -62 -18','#fff0ac9c');
 path('M82 -12 Q109 90 58 115 Q91 70 82 -12','#ffd480b6');
 for(let j=0;j<7;j++)rope(-18,-142+6*j,18,-145+6*j,8);
 rope(12,-122,92,-58,5);rope(13,-121,59,-48,5);
});
const overhang=layer(1580,850,()=>{
 g.translate(150,0);
 for(let side of [-1,1]){
  group(690,0,0,1,()=>{g.scale(side,1);
  fill(lin(320,0,680,0,'#7b3120','#351e1d','#150f17'),295,-30,620,750);
  for(let i=0;i<365;i++){let u=295+r()*535;fill(i%2?'#f4984424':'#0a090c33',u,r()*690,r()*5,70+r()*300)}
  for(let i=0;i<5;i++)fill('#24181977',346+i*90,0,8,590);
  for(let y of [114,215,478]){fill('#291b1b',291,y,490,29);fill('#ab6432',294,y,500,2)}
  for(let i=0;i<6;i++)for(let j=0;j<4;j++){let u=371+i*84,v=172+j*86;dot(u,v,10,'#311919');dot(u-1,v-1,8,glow(u-5,v-5,13,'#ffce79','#9d5c30','#251618'))}
  for(let j=0;j<4;j++){fill('#2e181a',286-j*24,-5,80,200-j*24);fill('#8c4522',285-j*24,-5,5,199-j*24)}
  fill('#efa045',294,95,3,480);fill('#452724',285,545,551,218);
  for(let k=0;k<5;k++){fill('#915336',286,545+k*26,544,3)}
  })
 }
 fill(lin(0,0,0,111,'#20131a','#552016','#35141a'),-160,-150,1650,255);
 for(let k=0;k<4;k++)fill(k%2?'#a14b25':'#f6b65a',-160,78+k*7,1650,2);
 for(let k=0;k<28;k++)fill('#af502840',k*58-150,0,6,78);
 fill('#291d1c',-150,527,1600,64);fill('#b48046',-150,527,1600,4)
});
const jade=panel(520,520,()=>{
 ring(231,75,lin(-138,-225,135,223,'#f4e7ac','#7fae8e','#2c6e61','#0e433e','#96c3a1'));
 g.save();g.beginPath();g.arc(0,0,230,0,tau);g.arc(0,0,76,0,tau,true);g.clip('evenodd');
 for(let j=0;j<180;j++){
 let x=r()*460-230,y=r()*460-230,d=10+r()*80;
 dot(x,y,d,glow(x,y,d,j%3?'#ffc66c30':'#08463f80','#61997e00'))}
 for(let j=0;j<1800;j++){dot(r()*460-230,r()*460-230,.4+r()*1.6,j%2?'#fff6bd38':'#0a422535')}
 g.restore();
 for(let q of [77,82,92,102,205,216,226,230]){
 dot(0,2,q,'#112e2794',3);dot(0,-1,q,'#f2ffcb9f',2)}
 for(let i=0;i<4;i++){
 const count=25+5*i;
 for(let j=0;j<count;j++)group(0,0,(j+.5*(i%2))*tau/count,1,()=>{
 const x=115+26*i;dot(x,0,11,glow(x-5,-5,15,'#f4f7bc90','#70a68aaf','#103d3cd9'));
 path('M'+(x-4)+' 2q0 -6 5 -4q6 3 2 8q-6 6 -14 -2','#154739cc',2);
 path('M'+(x-4)+' 1q0 -6 5 -4q6 3 2 8q-6 6 -14 -2','#edffd290',1)
 })}
 for(let j=0;j<80;j++)group(0,0,j*tau/80,1,()=>path('M207 -7L214 0L207 7','#e5ebafa0',1.6));
});
const slip=Array.from({length:15},(_,i)=>panel(70,500,()=>{
 const x=-32;
 fill(lin(x,0,x+65,0,'#75401b','#e0ae63','#e7bc72','#c68c41','#714426'),x,-244,64,488);
 for(let j=0;j<61;j++)fill(j%2?'#5930183d':'#fff2aa42',x+r()*64,-244+r()*205,r()*1.2,r()*386+53);
 fill('#ffde8a',x,-244,64,4);
 for(let j of [-193,188]){fill('#481315',-35,j,70,14);rope(-35,j,35,j+1,6);rope(-35,j+6,35,j+8,5)}
 if(i===6){
 for(let xx of [-29,29])fill('#5b341b',xx,-145,1.5,268);
 for(let yy of [-145,121])fill('#5b341b',-29,yy,59,1.5);
 g.fillStyle='#2b1b0e';g.font='56px STKaiti,KaiTi,serif';g.textAlign='center';g.fillText('離',0,-20);g.fillText('騷',0,55);
 }else if(i===4||i===3){
 const writing=i===4?'路曼曼其修遠兮':'吾將上下而求索';
 g.fillStyle='#352311';g.font='31px STKaiti,KaiTi,serif';g.textAlign='center';
 [...writing].forEach((c,n)=>g.fillText(c,0,-109+41*n))
 }else{
 for(let y of [-154,155]){fill('#5c321a',-29,y-4,59,1);fill('#5c321a',-29,y+4,59,1);path('M-22 '+y+'l6 -5 6 5 -6 5Z M9 '+y+'l6 -5 6 5 -6 5Z','#794420')}
 }
}));
