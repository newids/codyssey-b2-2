/* ---------- 장면 연출. build_film.py가 index.html 안에 넣는다. ----------
 * video-shotcraft(https://github.com/Vincentwei1021/video-shotcraft, Apache-2.0)의 레시피 문서를 참고해
 * 이 저장소의 기록에 맞게 새로 구현했다. 구역 제목의 괄호가 참고한 레시피 이름이다.
 * 레시피의 시간 단위는 30fps 프레임이므로 F를 곱해 초로 바꾼다. */
const NAME={leader:'팀장',member1:'팀원1',member2:'팀원2'},TINT=w=>C[w+'T'];
const PRS=DATA.prs,TOTAL=DATA.tests.reduce((a,b)=>a+b[1],0);
const upTo=n=>PRS.findIndex(p=>p.n===n)+1;
function chip(s,x,y,who,o={}){const size=o.size||26,w=width(s,size,{w:600})+size*1.3,h=size*1.75;box(x-(o.a==='center'?w/2:0),y-h/2,w,h,h/2,o.solid?C[who]:TINT(who));text(s,x+(o.a==='center'?0:w/2),y+1,size,o.solid?C.white:C[who],{w:600,a:'center'});return w}
/** 그림자가 있는 흰 카드 */
function card(x,y,w,h,r,o={}){ctx.save();ctx.shadowColor='rgba(17,21,28,'+(o.a||.14)+')';ctx.shadowBlur=o.blur||28;ctx.shadowOffsetY=o.dy||10;box(x,y,w,h,r,o.fill||C.white);ctx.restore();if(!o.bare)box(x,y,w,h,r,null,o.stroke||C.line,2)}

/* ---------- 오른쪽의 main 선: 지금까지 병합된 PR만큼 점이 채워진다 ---------- */
const RAIL={x:1800,y:850,gap:44};
function rail(from,to,p){const top=RAIL.y-13*RAIL.gap,done=lerp(from,to,p);line(RAIL.x,RAIL.y+24,RAIL.x,top-24,C.line,6);
 if(done>0)line(RAIL.x,RAIL.y+24,RAIL.x,RAIL.y-(done-1)*RAIL.gap,C.ink,6);
 PRS.forEach((pr,i)=>{const on=clamp(done-i),y=RAIL.y-i*RAIL.gap;box(RAIL.x-13,y-13,26,26,13,C.bg,C.line,4);if(on>0){const k=11*on+7*Math.sin(on*Math.PI);box(RAIL.x-13-k*.12,y-13-k*.12,26+k*.24,26+k*.24,14,C[pr.who])}});
 text('main',RAIL.x,RAIL.y+56,26,C.ink,{mono:1,w:600,a:'center'});text(Math.round(done)+' / '+PRS.length,RAIL.x,top-56,26,C.mute,{a:'center',w:600})}

/* ---------- 소개: 썼다 지우고 고쳐 쓰는 제목 (typewriter-moves) ---------- */
const PLAIN='각자 고칩니다',PITCH='PR로 합칩니다',DRAFT=keystrokes(PLAIN),FINAL=keystrokes(PITCH);
const TYPE=(()=>{const a=1.1,b=a+DRAFT.length*2*F,c=b+18*F,d=c+PLAIN.length*2.4*F,e=d+FINAL.length*1.5*F;return{a,b,c,d,e}})();
function headline(t){if(t<TYPE.b)return DRAFT[Math.floor(clamp((t-TYPE.a)/(TYPE.b-TYPE.a))*(DRAFT.length-1))];if(t<TYPE.c)return PLAIN;
 if(t<TYPE.d)return PLAIN.slice(0,PLAIN.length-Math.floor((t-TYPE.c)/(TYPE.d-TYPE.c)*PLAIN.length));return FINAL[Math.floor(clamp((t-TYPE.d)/(TYPE.e-TYPE.d))*(FINAL.length-1))]}
const BRIGHT={leader:'#4fc7ba',member1:'#f0a35a',member2:'#98a6ff'};
/** 세 갈래 선. 처음에는 끊긴 채 흩어지고, 제목을 고쳐 쓰면 main으로 모인다. */
const LANES=[['leader',300,820,1000],['member1',560,740,1290],['member2',820,660,1580]];
function drawIntro(t){ctx.fillStyle=C.ink;ctx.fillRect(0,0,W,H);
 fade(seg(t,.3,.8),()=>text('세 사람이',100,300,120,C.white,{w:700}));
 if(t>=TYPE.a-.2){const s=headline(t),blink=x=>Math.floor((t-x)/(4*F))%2===0,busy=t<TYPE.b||(t>=TYPE.c&&t<TYPE.e);text(s,100,450,120,C.white,{w:700});
  if(busy||(t<TYPE.c?blink(TYPE.b):t<TYPE.e+16*F&&blink(TYPE.e)))box(112+width(s,120,{w:700}),392,12,112,3,C.white)}
 const join=seg(t,TYPE.e,TYPE.e+1.5),base=900;strokePath([[0,base],[W,base]],seg(t,.2,1.6),C.white,8);
 LANES.forEach(([w,x,y,end],i)=>{strokePath(curve([x,base],[x+90,base],[x+60,y],[x+190,y]),seg(t,.9+i*.15,1.6+i*.15),BRIGHT[w],8);line(x+190,y,lerp(x+190,end-170,seg(t,1.5+i*.15,2.6+i*.15)),y,BRIGHT[w],8);
  if(join>0)strokePath(curve([end-170,y],[end-50,y],[end-90,base],[end,base]),clamp(join*1.6-i*.3),BRIGHT[w],8);
  [x+230,end-190].forEach((cx,k)=>{const q=seg(t,1.7+i*.15+k*.8,2+i*.15+k*.8,out);if(q>0)box(cx-15*q,y-15*q,30*q,30*q,15,BRIGHT[w])});
  const q=seg(t,TYPE.e+.9+i*.3,TYPE.e+1.2+i*.3,out);if(q>0){box(end-18*q,base-18*q,36*q,36*q,18,C.ink,BRIGHT[w],8)}
  fade(seg(t,1.9+i*.15,2.3+i*.15),()=>text(NAME[w],x+262,y-40,30,BRIGHT[w],{w:600}))});
 fade(seg(t,TYPE.e+1.4,TYPE.e+1.8),()=>text('main',1700,base-42,32,C.white,{mono:1,w:600}))}

/* ---------- 역할: 책상 위의 역할 카드를 한 장씩 든다 (element-body-moves) ---------- */
const DESK=110,PICK=[2,4.9,7.8];
const JOBS=[{who:'leader',made:['math_utils'],does:['저장소 보호 규칙','폴더 이름 변경'],fix:'amend'},
 {who:'member1',made:['string_utils'],does:['브랜치와 커밋 규칙','충돌 #2 해결'],fix:'reset --soft'},
 {who:'member2',made:['list_utils','date_utils'],does:['PR과 리뷰 규칙','충돌 #1 해결'],fix:'stash, revert'}];
function drawRoles(t){view({px:860,py:540,sx:860,sy:545,rx:lerp(30,20,seg(t,0,11,x=>x)),d:2000},()=>{
  fade(seg(t,.1,.6),()=>{shadow(outline(90,270,1540,560,34),30,.12);box(90,270,1540,560,34,'#dde4ea',C.line)});
  const all=JOBS.map((j,i)=>{const a=PICK[i],up=Math.min(seg(t,a,a+.45,out),1-fall(clamp((t-a-2.2)/.35)));return{...j,i,z:up*DESK,drop:seg(t,.4+i*.15,.9+i*.15)}}).sort((a,b)=>a.z-b.z);
  all.forEach(j=>fade(j.drop,()=>ground(150+j.i*480,325,460,450,22,j.z+(1-j.drop)*90,DESK)));
  all.forEach(j=>raise(j.z+(1-j.drop)*90,()=>fade(j.drop,()=>{const k=1+.05*j.z/DESK,w=460*k,h=450*k,x=380+j.i*480-w/2,y=550-h/2,hot=j.z>4,L=n=>y+n*k;
   box(x,y,w,h,22,C.white,hot?C[j.who]:C.line,hot?5:2);text(NAME[j.who],x+36*k,L(64),50*k,C[j.who],{w:700});
   j.made.forEach((m,n)=>text(m,x+36*k,L(140+n*46),34*k,C.ink,{mono:1,w:600}));
   j.does.forEach((m,n)=>text(m,x+36*k,L(258+n*48),31*k,C.ink));
   box(x+36*k,L(356),w-72*k,58*k,12,TINT(j.who));text(j.fix,x+w/2,L(386),29*k,C[j.who],{mono:1,w:600,a:'center'})})))})}

/* ---------- 충돌: 두 사람의 줄이 한 자리에서 부딪히고, 합의한 한 줄이 된다 ---------- */
const CLASH=[{at:DATA.conflicts[0],ours:'member2',theirs:'member1',file:'docs/CONTRIBUTING.md',size:31,big:37,
  rows:r=>{const cut=r.indexOf(' 이슈 번호는');return[[[r.slice(0,cut),'member1']],[[' '+r.slice(cut),'member2']]]}},
 {at:DATA.conflicts[1],ours:'member1',theirs:'leader',file:'tests/test_string_utils.py',size:32,big:36,
  rows:r=>{const a=r.indexOf('src.toolkit'),b=r.indexOf(' snake_case,');return[[[r.slice(0,a),''],['src.toolkit','leader'],[r.slice(a+11,b+1),''],['snake_case','member1'],[r.slice(b+11),'']]]}}];
function drawClash(n,t){const c=CLASH[n],X=100,Y=250,PW=1540,PH=600,hit=3.4,fix=8.2,p=seg(t,hit-.5,hit,x=>x*x*x),gone=seg(t,fix,fix+.5),shake=t>hit&&t<hit+.35?Math.sin((t-hit)*70)*9*(1-(t-hit)/.35):0;
 ctx.save();ctx.translate(shake,0);fade(seg(t,.2,.6),()=>{card(X,Y,PW,PH,20);text(c.file,X+36,Y+46,28,C.mute,{mono:1});line(X+2,Y+86,X+PW-2,Y+86,C.line,2)});
 const row=(lines,who,side,y0,y1,tag)=>{const y=lerp(y0,y1,p),h=96,enter=seg(t,.7+side*.25,1.3+side*.25,out);fade(enter*(1-gone),()=>{const x=X+30+(1-enter)*(side?160:-160);
   chip(tag,x+4,y-32,who,{size:24});box(x,y,PW-60,h,12,TINT(who),C[who],3);text(lines[0],x+24,y+h/2,c.size,C.ink,{mono:1,w:600});if(lines.length>1)text('외 '+(lines.length-1)+'줄',x+PW-84,y+h-20,22,C.mute,{a:'right'})})};
 row(c.at.ours,c.ours,0,Y+170,Y+206,NAME[c.ours]+' (내 브랜치)');row(c.at.theirs,c.theirs,1,Y+440,Y+414,NAME[c.theirs]+' (main)');
 [['<<<<<<< HEAD',Y+126],['=======',Y+338],['>>>>>>> origin/main',Y+548]].forEach(([s,y],i)=>fade(seg(t,hit+i*.1,hit+.15+i*.1)*(1-gone),()=>text(s,i===1?X+PW-36:X+PW-36,y+(i===1?8:0),32,C.red,{mono:1,w:600,a:'right'})));
 const rows=c.rows(c.at.result),lh=84,y0=Y+PH/2+20-(rows.length-1)*lh/2;let k=0;
 rows.forEach((parts,r)=>{let x=X+44;parts.forEach(([s,who])=>{const q=seg(t,fix+.55+k*.22,fix+.95+k*.22,out),w=width(s,c.big,{mono:1,w:600});k++;fade(q,()=>{if(who)box(x-6,y0+r*lh-32,(w+12)*q,64,10,TINT(who));text(s,x,y0+r*lh,c.big,who?C[who]:C.ink,{mono:1,w:600})});x+=w})});
 fade(seg(t,fix+1.7,fix+2.1),()=>{let x=X+44;x+=chip(NAME[c.theirs],x,Y+PH-66,c.theirs)+14;x+=chip(NAME[c.ours],x,Y+PH-66,c.ours)+22;text('두 사람의 의도를 모두 살렸습니다',x,Y+PH-65,30,C.ink,{w:600})});ctx.restore()}

/* ---------- 리뷰: 유리 입력창에 명령을 치고 PR 하나가 끝까지 간다 (glass-pill-dictation-typing) ---------- */
const PILL_POP=.5,PILL_TIME=3,R=DATA.review,CMD='git switch -c '+R.branch;
/** 쓰기 시작하면 입력창의 빛이 글자에 자리를 내주며 꺼진다 */
function drawPill(t,cx,cy){const p=seg(t,PILL_POP,PILL_POP+20*F,snappy),glow=1-seg(t,PILL_POP+10*F,PILL_TIME-.1),w=1380,h=128,k=lerp(1.25,1,p);
 fade(seg(t,PILL_POP,PILL_POP+2*F,x=>x),()=>{ctx.save();ctx.translate(cx,cy);ctx.scale(k,k);
  const sun=ctx.createRadialGradient(380,0,0,380,0,460);sun.addColorStop(0,'rgba(79,199,186,'+.6*glow+')');sun.addColorStop(1,'rgba(79,199,186,0)');ctx.save();ctx.scale(1,.42);ctx.fillStyle=sun;ctx.fillRect(-100,-460,960,920);ctx.restore();
  card(-w/2,-h/2,w,h,64,{fill:'#f9fbfb',blur:50,dy:20,bare:1});const g=ctx.createLinearGradient(-w/2,0,w/2,0);[[0,0],[.38,.12],[.78,.5],[1,.92]].forEach(([x,a])=>g.addColorStop(x,'rgba(31,158,146,'+a*glow+')'));
  box(-w/2,-h/2,w,h,64,g);box(-w/2,-h/2,w,h,64,null,mix(C.line,C.white,glow),2.5);
  const bx=w/2-64;ctx.beginPath();ctx.arc(bx,0,44,0,7);ctx.fillStyle='rgba(15,118,110,'+glow+')';ctx.fill();ctx.strokeStyle=mix(C.line,C.leader,glow);ctx.lineWidth=2.5;ctx.stroke();const tone=mix(C.mute,C.white,glow);line(bx+16,-16,bx+16,8,tone,5);arrow(bx+18,8,bx-20,8,tone,5,13);
  const n=Math.floor(CMD.length*clamp((t-PILL_POP-.3)/(PILL_TIME-PILL_POP-.4))+1e-6),s=CMD.slice(0,n);text(s,-w/2+56,2,44,C.ink,{mono:1,w:500});if(t<PILL_TIME)box(-w/2+62+width(s,44,{mono:1}),-28,4,56,2,C.leader);ctx.restore()})}
const STOPS=[['Issue #'+R.issue,'leader',3.5],['PR #'+R.pr,'leader',4.3],['리뷰','member1',5.2],['수정','leader',7.4],['승인','member1',9.2],['병합','leader',11]];
const SAYS=[['member1',R.comment,5.4],['leader',R.reply,7.6],['member1',R.approve,9.4]];
function drawReview(t){drawPill(t,870,lerp(470,300,seg(t,PILL_TIME+.1,PILL_TIME+.7)));
 const x=i=>180+i*276,Y=452;STOPS.forEach(([s,w,a],i)=>{if(i)line(x(i-1)+22,Y,lerp(x(i-1)+22,x(i)-22,seg(t,a-.25,a+.05)),Y,C[w],6)});
 STOPS.forEach(([s,w,a],i)=>{const q=seg(t,a,a+.35,out);if(q>0){box(x(i)-22*q,Y-22*q,44*q,44*q,22,C[w]);if(i===5)check(x(i),Y,10,seg(t,a+.2,a+.5));fade(q,()=>text(s,x(i),Y+54,29,C[w],{w:600,a:'center'}))}});
 SAYS.forEach(([w,s,a],i)=>{const q=seg(t,a,a+.45,out);fade(q,()=>{const y=600+i*96+(1-q)*36,me=w==='leader',sw=width(s,31),bx=me?1640-sw-56:250;chip(NAME[w],me?bx-116:120,y+2,w,{size:25});box(bx,y-38,sw+56,76,24,TINT(w));text(s,bx+28,y+1,31,C.ink)})});
 fade(seg(t,11.5,11.9),()=>{check(270,888,13,seg(t,11.6,12),C.leader);text('Issue #'+R.issue+'도 함께 닫혔습니다',300,889,31,C.leader,{w:600})})}

/* ---------- 이름 변경: 옛 폴더가 뒤집혀 새 폴더가 되고 모듈이 함께 이어진다 (integration-hub-map) ---------- */
const FLIP=2,FLIP_LEN=35*F,JOIN=FLIP+FLIP_LEN+.12,PIPE=JOIN+12*F,HUB={x:870,y:500,w:540,h:330};
const SPOTS=[['math_utils','leader',300,330],['string_utils','member1',300,680],['tests','',1440,680],['list_utils','member2',1440,330]];
const PIPES=SPOTS.map(([,,x,y])=>{const d=x<HUB.x?1:-1,a=[x+d*180,y],b=[HUB.x-d*HUB.w/2,HUB.y+(y<HUB.y?-70:70)];return curve(a,[a[0]+d*70,a[1]],[b[0]-d*70,b[1]],b)});
function hubFace(name,note,dark){const x=HUB.x-HUB.w/2,y=HUB.y-HUB.h/2;box(x,y,HUB.w,HUB.h,26,dark?C.leader:C.white,dark?null:C.line,3);
 text(name,HUB.x,HUB.y-24,68,dark?C.white:C.ink,{mono:1,w:600,a:'center'});text(note,HUB.x,HUB.y+62,32,dark?C.leaderT:C.mute,{a:'center'})}
function drawHub(t){const turn=seg(t,FLIP,FLIP+FLIP_LEN,p=>1-Math.pow(1-p,3))*180,ry=turn-7*pulse(t,FLIP-.45,FLIP-.12,FLIP+.05),col=i=>SPOTS[i][1]?C[SPOTS[i][1]]:C.ink,tint=i=>SPOTS[i][1]?TINT(SPOTS[i][1]):C.line;
 PIPES.forEach((p,i)=>{const grow=seg(t,PIPE,PIPE+10*F,out);strokePath(p,grow,tint(i),20);strokePath(p,grow,col(i),8)});
 fade(seg(t,PIPE+.35,PIPE+.6),()=>PIPES.forEach((p,i)=>strokePath(p,1,C.white,5,[16,74],-(t*140+i*31))));
 const breath=1+.012*Math.sin((t-PIPE)*2.4)*seg(t,PIPE+.5,PIPE+1.2);
 view({px:HUB.x,py:HUB.y,sx:HUB.x,sy:HUB.y,ry:ry>90?ry-180:ry,d:1700,s:lerp(.94,1,seg(t,.2,.7,out))*breath},()=>fade(seg(t,.2,.6),()=>{shadow(outline(HUB.x-260,HUB.y-140,520,320,26),34,.24);if(ry>90)hubFace('src/toolkit','새 폴더',1);else hubFace('src/utils','옛 폴더',0)}));
 const edge=FLIP+FLIP_LEN*(1-Math.cbrt(.5));fade(pulse(t,edge-F,edge+F,edge+4*F),()=>{const g=ctx.createRadialGradient(HUB.x,HUB.y,0,HUB.x,HUB.y,300);g.addColorStop(0,'rgba(120,225,212,.95)');g.addColorStop(1,'rgba(120,225,212,0)');ctx.translate(HUB.x,0);ctx.scale(.22,1);ctx.translate(-HUB.x,0);ctx.fillStyle=g;ctx.fillRect(HUB.x-320,HUB.y-320,640,640)});
 const pop=clamp((t-JOIN)/(10*F)),k=pop<=0?0:1+2.2*Math.pow(pop-1,3)+1.2*Math.pow(pop-1,2);
 if(k>0)SPOTS.forEach(([n,w,x,y],i)=>{ctx.save();ctx.translate(x,y);ctx.scale(k,k);card(-180,-50,360,100,20);box(-156,-14,28,28,14,col(i));text(n,-108,w?-14:0,31,C.ink,{mono:1,w:600});if(w)text(NAME[w],-108,24,24,C[w],{w:600});ctx.restore()})}

/* ---------- 트러블슈팅: 같은 실수라도 push 전과 후에 쓰는 명령이 다르다 ---------- */
const BEAT=[.4,5.6,11,16.4],FIXES=[['amend','leader'],['reset --soft','member1'],['stash','member2'],['revert','member2']];
const ZX=560;
function node(x,y,who,p=1,o={}){if(p<=0)return;const r=20*p;box(x-r,y-r,r*2,r*2,r,o.hollow?C.bg:o.color||C[who],o.color||C[who],o.hollow?6:0)}
function commitCard(x,y,hash,msg,who,o={}){const w=o.w||760;card(x,y,w,92,16,{stroke:o.bad?C.red:C.line,fill:o.bad?C.redT:C.white});text(hash,x+28,y+47,29,o.bad?C.red:C[who],{mono:1,w:600});text(msg,x+180,y+47,o.size||29,C.ink,{mono:1})}
function fileCard(x,y,name,who,o={}){card(x,y,420,72,14,{stroke:o.bad?C.red:C.line,fill:o.bad?C.redT:C.white});text(name,x+24,y+37,27,o.bad?C.red:C.ink,{mono:1,w:600})}
const FIX_DRAW=[
 u=>{const cut=seg(u,1.6,2.1),Y=430;line(ZX,Y,ZX,Y+230,C.line,6);node(ZX,Y+230,'',1,{color:C.ink});text('main',ZX+44,Y+230,28,C.mute,{mono:1});
  fade(1-cut,()=>{node(ZX,Y+cut*50,'leader',1,{color:mix(C.leader,C.red,seg(u,1.2,1.5))});commitCard(ZX+60,Y-46+cut*70,'b7ae12e','chore: set team githb ids','leader',{bad:u>1.2})});
  const q=seg(u,2.1,2.6,out);fade(q,()=>{node(ZX,Y,'leader',q);commitCard(ZX+60,Y-46-(1-q)*60,'0e5a92e','chore: set team github ids','leader')});
  fade(seg(u,2.9,3.3),()=>text('해시가 바뀐 새 커밋입니다',ZX+62,Y+92,30,C.leader,{w:600}))},
 u=>{const open=seg(u,1.3,1.9),back=seg(u,3.6,4.1),Y=360,files=['notes.txt','string_utils.py','test_string_utils.py'];
  fade(1-open,()=>commitCard(ZX,Y,'커밋','slugify, truncate + notes.txt','member1',{w:1000}));
  fade(open,()=>{box(ZX,Y+140,1060,300,20,null,C.line,3,[12,10]);text('스테이지',ZX+28,Y+178,26,C.mute)});
  files.forEach((f,i)=>{const a=seg(u,1.3+i*.12,1.9+i*.12,out),drop=i?0:seg(u,2.6,3.1),x=ZX+40+(i%2)*500,y=lerp(Y+20,Y+220+(i>>1)*100,a);fade(a*(1-drop)*(i?1-back:1),()=>fileCard(x,y+drop*90-back*160,f,'member1',{bad:!i&&u>2.3}))});
  fade(back,()=>commitCard(ZX,Y,'323d5c6','feat: add slugify and truncate','member1',{w:1000}))},
 u=>{const inn=seg(u,1,1.6),go=seg(u,1.9,2.3)*(1-seg(u,3.4,3.7)),back=seg(u,3.8,4.4),k=inn*(1-back),X=ZX,Y=330;
  box(X,Y,500,440,20,C.white,C.line,2);text('작업 폴더',X+30,Y+46,28,C.mute);box(X+580,Y,480,440,20,null,C.member2,3,[12,10]);text('stash',X+610,Y+46,28,C.member2,{mono:1,w:600});
  const lift=Math.sin(k*Math.PI)*60;fileCard(lerp(X+40,X+610,k),Y+110-lift,'list_utils.py','member2');
  fade(go,()=>{box(X+40,Y+250,420,130,16,C.member1T);text('PR #20 리뷰',X+250,Y+295,32,C.member1,{w:700,a:'center'});text('팀원1의 브랜치에서 실행',X+250,Y+342,26,C.ink,{a:'center'})})},
 u=>{const Y=560,a=[ZX+80,ZX+420,ZX+800],q=seg(u,1.8,2.3,out);line(ZX-20,Y,lerp(a[1],a[2],q),Y,C.ink,8);node(a[0],Y,'member2');node(a[1],Y,'member2',1,{color:C.red});node(a[2],Y,'member2',q);
  [['877755c','날짜 함수 추가',0],['35c474e','일/월/연 형식 추가',1]].forEach(([h,m,i])=>{text(h,a[i],Y+56,28,i?C.red:C.mute,{mono:1,w:600,a:'center'});text(m,a[i],Y+98,27,C.ink,{a:'center'})});
  fade(q,()=>{text('d06eb56',a[2],Y+56,28,C.member2,{mono:1,w:600,a:'center'});text('반대 내용의 새 커밋',a[2],Y+98,27,C.ink,{a:'center'});strokePath(curve([a[2],Y-34],[a[2]-60,Y-170],[a[1]+60,Y-170],[a[1]+8,Y-40]),seg(u,2.2,2.9),C.member2,6,[14,11]);});
  fade(seg(u,2.9,3.3),()=>text('취소',(a[1]+a[2])/2,Y-162,30,C.member2,{w:700,a:'center'}));fade(seg(u,3.2,3.6),()=>text('두 커밋이 모두 기록에 남습니다',ZX+60,Y-250,34,C.ink,{w:600}))}];
function drawFixes(t){const now=BEAT.filter(b=>t>=b).length-1;FIXES.forEach(([n,w],i)=>{const on=clamp((i<now?0:i===now?1:0)),y=300+i*128,p=seg(t,.1+i*.08,.5+i*.08,out);fade(p,()=>{box(100-(1-p)*60,y,370,100,18,on?C[w]:C.white,on?C[w]:C.line,2);text(n,128-(1-p)*60,y+38,32,on?C.white:C.ink,{mono:1,w:600});text(NAME[w]+(i<3?' · push 전':' · push 후'),128-(1-p)*60,y+75,23,on?C.white:C[w],{w:600})})});
 FIX_DRAW.forEach((fn,i)=>{const u=t-BEAT[i],end=(BEAT[i+1]??22)-BEAT[i];if(u<0||u>end)return;fade(Math.min(seg(u,.1,.5),1-seg(u,end-.3,end)),()=>fn(u))})}

/* ---------- 둘러보기: 병합된 PR 14개 위를 낮게 난다 (graze-face-tour) ---------- */
const TOUR_H=130,ROW={leader:320,member1:640,member2:800},MAIN=480,cardX=i=>200+i*190;
const PATH=[[0,{px:460,py:600,rx:54,rz:-17,s:1.75}],[3,{px:1000,py:630,rx:52,rz:-8,s:1.6}],[6,{px:1650,py:630,rx:51,rz:8,s:1.6}],[8.4,{px:2300,py:620,rx:45,rz:12,s:1.45}],[10.8,{px:1530,py:560,rx:12,rz:0,s:.62}],[13,{px:1530,py:560,rx:7,rz:0,s:.63}]];
/** 지점마다 멈추지 않도록 이웃한 지점의 기울기를 이어서 지난다 */
function flight(t){const i=Math.max(0,PATH.findIndex((k,j)=>j+1===PATH.length-1||t<PATH[j+1][0])),n=PATH.length-1,k=j=>PATH[Math.max(0,Math.min(n,j))];
 const h=k(i+1)[0]-k(i)[0],u=clamp((t-k(i)[0])/h),u2=u*u,u3=u2*u,slope=(j,f)=>j===0||j===n?0:(k(j+1)[1][f]-k(j-1)[1][f])/(k(j+1)[0]-k(j-1)[0]);
 return Object.fromEntries(Object.keys(PATH[0][1]).map(f=>[f,(2*u3-3*u2+1)*k(i)[1][f]+(u3-2*u2+u)*h*slope(i,f)+(3*u2-2*u3)*k(i+1)[1][f]+(u3-u2)*h*slope(i+1,f)]))}
const LAND=i=>1.2+i*.52;
function drawTour(t){ctx.fillStyle=C.ink;ctx.fillRect(0,0,W,H);
 view({...flight(t),sx:960,sy:lerp(580,500,seg(t,8.4,10.8)),d:1500},()=>{box(20,190,3020,740,40,C.bg);
  line(60,MAIN,3000,MAIN,C.ink,10);text('main',64,MAIN-34,30,C.ink,{mono:1,w:600});['leader','member1','member2'].forEach(w=>text(NAME[w],64,ROW[w]+4,30,C[w],{w:700}));
  PRS.forEach((p,i)=>{const x=cardX(i)+85,y=ROW[p.who],q=seg(t,LAND(i),LAND(i)+.5);line(x,y,x,lerp(y,MAIN,q),C[p.who],6);const r=17*seg(t,LAND(i)+.3,LAND(i)+.6,out);if(r>0)box(x-r,MAIN-r,r*2,r*2,r,C.bg,C[p.who],8)});
  const air=PRS.map((p,i)=>({...p,x:cardX(i),y:ROW[p.who]-52,z:(1-fall(clamp((t-LAND(i)+1.15)/1.15)))*TOUR_H}));
  air.forEach(n=>{if(n.z>.5)ground(n.x,n.y,170,104,14,n.z,TOUR_H)});
  air.forEach(n=>raise(n.z,()=>{box(n.x,n.y,170,104,14,C[n.who]);text('#'+n.n,n.x+18,n.y+36,36,C.white,{mono:1,w:600});text(n.title,n.x+18,n.y+77,Math.min(28,136/width(n.title,1,{w:600})),C.white,{w:600})}))});
 farBlur(500,8*(1-seg(t,8.8,10.4)));const g=ctx.createLinearGradient(0,850,0,965);g.addColorStop(0,'rgba(17,21,28,0)');g.addColorStop(1,'rgba(17,21,28,.95)');ctx.fillStyle=g;ctx.fillRect(0,850,W,230)}

/* ---------- 테스트: 묶음이 한 장씩 쌓이며 더미를 누른다 (list-stack-press) ---------- */
const OWNER={math_utils:'leader',string_utils:'member1',list_utils:'member2',date_utils:'member2'},MEAN={math_utils:'숫자 유틸',string_utils:'문자열 유틸',list_utils:'리스트 유틸',date_utils:'날짜 유틸',commit_lint:'커밋 메시지 검사기',check_progress:'진행 상황 점검기'};
const GROUPS=DATA.tests.reduce((r,[n,c])=>[...r,{n,c,before:r.reduce((a,b)=>a+b.c,0)}],[]),CUE=i=>1.5+i*.58,FLY=22*F,LAST_CUE=CUE(GROUPS.length-1);
/** 자리마다 숫자 띠를 굴려 from에서 to로 넘긴다 */
function digitRoll(from,to,p,x,y,size,color){const wd=width('0',size,{mono:1,w:600}),lh=size*1.1,n=String(TOTAL).length;ctx.save();ctx.beginPath();ctx.rect(x-4,y-lh/2,wd*n+8,lh);ctx.clip();
 for(let d=0;d<n;d++){const u=10**(n-1-d),a=Math.floor(from/u)%10,step=(Math.floor(to/u)%10-a+10)%10,pos=a+step*p,i=Math.floor(pos);for(const j of[i,i+1])fade(to<u&&u>1?.18:1,()=>text(String(j%10),x+d*wd,y+(j-pos)*lh,size,color,{mono:1,w:600}))}ctx.restore()}
function drawTests(t){const press=GROUPS.reduce((s,g,i)=>s+(i&&t>CUE(i)?10*pulse(t,CUE(i),CUE(i)+4*F,CUE(i)+10*F):0),0),landed=GROUPS.filter((g,i)=>t>=CUE(i)).length;
 GROUPS.forEach((g,i)=>{const c=CUE(i),q=clamp((t-c+FLY)/FLY);if(q<=0)return;const p=out(q),z=1-p,y=236+i*108+z*620+(i<landed-1?press:0),who=OWNER[g.n],tone=who?C[who]:C.ink;
  ctx.save();ctx.translate(620,y+48);ctx.rotate((i%2?1:-1)*2.4*z*Math.PI/180);ctx.scale(1+.06*z,1+.06*z);card(-520,-48,1040,96,16,{a:lerp(.12,.26,z),blur:lerp(8,60,z),dy:lerp(3,42,z)});
  text(g.n,-490,-13,29,C.ink,{mono:1,w:600});text(MEAN[g.n],-490,23,23,C.mute);text(String(g.c),490,1,38,tone,{mono:1,w:600,a:'right'});
  for(let j=0;j<g.c;j++){const on=seg(t,c+.1+j/g.c*.3,c+.2+j/g.c*.3,out),r=11+on*(1-on)*12;box(-110+j*46-r,-r,r*2,r*2,r,mix(C.line,tone,on))}
  const sweep=seg(t,LAST_CUE+.75,LAST_CUE+1.35,x=>x);if(sweep>0&&sweep<1){ctx.beginPath();ctx.roundRect(-520,-48,1040,96,16);ctx.clip();const x=lerp(-900,900,sweep)-i*28,s=ctx.createLinearGradient(x-150,0,x+150,40);s.addColorStop(0,'rgba(79,199,186,0)');s.addColorStop(.5,'rgba(79,199,186,.32)');s.addColorStop(1,'rgba(79,199,186,0)');ctx.fillStyle=s;ctx.fillRect(-520,-48,1040,96)}ctx.restore()});
 const a=seg(t,.45,.85,out),g=GROUPS[Math.max(0,landed-1)],roll=landed?seg(t,CUE(landed-1),CUE(landed-1)+9*F,out):0,done=landed===GROUPS.length&&roll===1;
 fade(a,()=>{ctx.translate(1430,470);ctx.scale(lerp(.9,1,a),lerp(.9,1,a));text('통과한 테스트',0,-124,32,C.mute,{a:'center'});digitRoll(landed?g.before:0,landed?g.before+g.c:0,roll,-width('0',150,{mono:1,w:600})*String(TOTAL).length/2,6,150,done?C.leader:C.ink);text(done?'모두 통과':'전체 '+TOTAL+'개',0,124,32,done?C.leader:C.mute,{a:'center',w:600})})}

/* ---------- 요약: 증거 화면이 한 칸씩 넘어가고 동사가 바뀐다 (word-relay-filmstrip) ---------- */
const VERBS=['나눕니다','검토합니다','합칩니다'],NOTES=['작업마다 브랜치를 따로 만들었습니다.','모든 병합은 다른 팀원의 승인을 받았습니다.','main은 PR로만 바뀌었습니다.'];
const CUT=[0,3,6],REEL={x:100,w:840,h:470,gap:90,cy:530};
const FRAMES=[{draw(){text('브랜치',44,62,28,C.mute);PRS.slice(5,9).forEach((p,i)=>{const y=126+i*84;box(44,y-32,752,64,14,TINT(p.who));text('#'+p.n,68,y+1,28,C[p.who],{mono:1,w:600});text('feature/'+p.branch,150,y+1,25,C.ink,{mono:1})})}},
 {dark:1,draw(){text('다른 사람의 PR을 리뷰한 수',44,62,28,C.pale);const m=Math.max(...DATA.members.map(x=>x.reviewed));DATA.members.forEach((r,i)=>{const y=156+i*112;text(NAME[r.who],44,y,34,BRIGHT[r.who],{w:600});box(170,y-28,500*r.reviewed/m,56,12,BRIGHT[r.who]);text(r.reviewed+'개',190+500*r.reviewed/m,y,34,C.white,{w:600})})}},
 {draw(){text('main에 들어간 방법',44,62,28,C.mute);[['PR 병합',PRS.length,C.leader],['직접 push',0,C.mute]].forEach(([s,n,c],i)=>{text(String(n),230+i*390,212,150,c,{mono:1,w:600,a:'center'});text(s,230+i*390,318,32,C.ink,{a:'center',w:600})});line(44,404,796,404,C.ink,6);PRS.forEach((p,i)=>box(56+i*54,391,26,26,13,C[p.who]))}}];
/** 글자가 가려진 칸 아래에서 하나씩 올라오고, 다음 말이 오기 전에 먼저 위로 빠진다 */
function relay(word,x,y,size,color,start,end,t){const h=size*1.3,leave=seg(t,end-8*F,end,p=>p*p);ctx.save();ctx.beginPath();ctx.rect(x-10,y-h/2,900,h);ctx.clip();
 [...word].forEach((ch,i)=>{const p=seg(t,start+i*1.6*F,start+(i*1.6+16)*F,out);if(p>0&&leave<1)text(ch,x+width(word.slice(0,i),size,{w:700}),y+(1-p)*h-leave*h,size,mix(color,C.mute,seg(t,end-14*F,end-6*F)),{w:700})});ctx.restore()}
function drawRelay(t){ctx.fillStyle=C.bg;ctx.fillRect(0,0,W,H);const n=CUT.filter(c=>t>=c).length-1,pos=CUT.reduce((s,c,i)=>s+(i?seg(t,c-8*F,c+10*F):0),0);
 fade(seg(t,.05,.5),()=>FRAMES.forEach((f,i)=>{const d=Math.min(1,Math.abs(i-pos)),y=REEL.cy+(i-pos)*(REEL.h+REEL.gap),k=1-.06*d;if(Math.abs(i-pos)>1.6)return;ctx.save();ctx.translate(REEL.x+REEL.w/2,y);ctx.scale(k,k);ctx.translate(-REEL.w/2,-REEL.h/2);
  card(0,0,REEL.w,REEL.h,26,{a:.22*(1-d),blur:50,dy:18,fill:f.dark?C.ink:C.white,bare:f.dark});f.draw();fade(.68*d,()=>box(-3,-3,REEL.w+6,REEL.h+6,28,C.bg));ctx.restore()}));
 const start=n?CUT[n]+7*F:.7,end=CUT[n+1]??1e3,near=CUT.slice(1).reduce((m,c)=>t>=c-8*F&&t<c+26*F?(t<c?1-seg(t,c-8*F,c-2*F):seg(t,c+10*F,c+26*F)):m,seg(t,.6,1.1));
 line(REEL.x+REEL.w+10,REEL.cy,lerp(REEL.x+REEL.w+10,1010,near),REEL.cy,C.leader,4);fade(seg(t,.3,.8),()=>text('세 사람은',1050,REEL.cy-78,84,C.mute,{w:500}));
 relay(VERBS[n],1050,REEL.cy+62,132,C.leader,start,end,t);
 fade(seg(t,start,start+.3)*(1-seg(t,end-10*F,end-2*F)),()=>{text((n+1)+' / '+VERBS.length,1054,REEL.cy-190,30,C.leader,{mono:1,w:600});text(NOTES[n],1054,REEL.cy+196,34,C.ink)})}

/* ---------- 완성: 끝말이 세로로 굴러 답에 멈춘다 (vertical-word-roll-blur-cycle) ---------- */
const REELWORDS=['규칙','리뷰','기록','main'],ROLL_AT=[1.4,2.45,3.5],ROLL_LEN=.62;
const settle=u=>{const b=u-1;return .7*(1-Math.pow(1-u,5))+.3*(1+2.7*b*b*b+1.7*b*b)};
/** 세로 방향으로만 흐린 글자. 여러 번 겹쳐 그리므로 모든 브라우저에서 같다. */
function blurY(s,x,y,size,color,alpha,b){if(b<.4)return fade(alpha,()=>text(s,x,y,size,color,{w:700}));for(let i=-9;i<=9;i++)fade(alpha*.115*Math.exp(-i*i/40),()=>text(s,x,y+i*b*.24,size,color,{w:700}))}
function wordRoll(t,x,y,size){const row=size*1.32,at=q=>ROLL_AT.reduce((s,a)=>s+settle(clamp((q-a)/ROLL_LEN)),0),pos=at(t),speed=Math.abs(at(t+F)-at(t))*14;ctx.save();ctx.beginPath();ctx.rect(x-10,y-row*1.5,900,row*3);ctx.clip();
 REELWORDS.forEach((w,i)=>{const d=Math.abs(i-pos);if(d>2)return;const rest=i===3?1:1-seg(t,ROLL_AT[2]+1.1,ROLL_AT[2]+1.7),a=(d<1?1-.65*d:Math.max(.08,.35-.27*(d-1)))*rest;blurY(w,x,y+(i-pos)*row,size,mix(C.pale,BRIGHT.leader,clamp(1-2.4*d)),a,(d<1?9*d:9+5*(d-1))+speed)});ctx.restore()}
function drawEnd(t){ctx.fillStyle=C.ink;ctx.fillRect(0,0,W,H);fade(seg(t,.4,.9),()=>{text('함께 지킨',100,340,132,C.white,{w:700});wordRoll(t,100+width('함께 지킨 ',132,{w:700}),340,132)});
 [['병합한 PR',PRS.length+'개'],['해결한 충돌',DATA.conflicts.length+'번'],['되돌리기 실습',FIXES.length+'종'],['통과한 테스트',TOTAL+'개']].forEach((r,i)=>fade(seg(t,4.4+i*.22,4.9+i*.22),()=>{const x=104+i*430;text(r[1],x,680,76,C.white,{w:700});text(r[0],x,752,32,C.pale)}));
 strokePath([[0,900],[W,900]],seg(t,.3,2.2),C.white,8);PRS.forEach((p,i)=>{const q=seg(t,.7+i*.09,1+i*.09,out),x=110+i*131;if(q>0)box(x-17*q,900-17*q,34*q,34*q,17,BRIGHT[p.who],C.ink,6)});
 fade(seg(t,5.8,6.3),()=>text('나레이션은 AI 음성입니다.',104,985,28,C.pale))}
