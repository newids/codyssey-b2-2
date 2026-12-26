/* ---------- 평가 답변 영상의 공통 틀. build_evaluation.py가 demo/video/film_engine.js 뒤에 이어 붙인다. ----------
 * 시각 t와 b(문장이 시작하는 시각들)는 모두 장면 안의 초 단위다. 답변 영역은 x 100~1820, y 200~900이다. */
const DATA=FILM.data,NAME={leader:'팀장',member1:'팀원1',member2:'팀원2'},TINT=who=>C[who+'T'];
const QUESTIONS=FILM.scenes.filter(s=>s.question),ANSWER={},EXTRA={};
/** at부터 살짝 떠오르며 나타난다 */
function rise(t,at,fn,d=.45,dy=24){const p=seg(t,at,at+d,out);if(p<=0)return;ctx.save();ctx.translate(0,(1-p)*dy);fade(p,fn);ctx.restore()}
/** a에서 나타나고 z에서 사라진다. 이어지는 화면이 겹치지 않게 할 때 쓴다 */
function during(t,a,z,fn){fade(1-seg(t,z-.3,z),()=>rise(t,a,fn))}
/** 최대 너비를 넘으면 글자를 줄인다 */
function fit(s,x,y,max,size,color,o={}){const w=width(s,size,o);text(s,x,y,w>max?size*max/w:size,color,o)}
/** 낱말 단위로 줄을 나눈다 */
function wrap(s,max,size,o={}){return s.split(' ').reduce((rows,word)=>{const last=rows[rows.length-1],next=last?last+' '+word:word;return width(next,size,o)<=max||!last?[...rows.slice(0,-1),next]:[...rows,word]},[''])}
function para(s,x,y,max,size,gap,color,o={}){const rows=wrap(s,max,size,o);rows.forEach((r,i)=>text(r,x,y+i*gap,size,color,o));return rows.length}
/** 가운데가 (x,y)인 알약. o.left면 x가 왼쪽 끝이다 */
function pill(s,x,y,o={}){const size=o.size||26,font={w:600,mono:o.mono},w=o.width||width(s,size,font)+size*1.5,h=o.h||size*1.75,left=o.left?x:x-w/2;box(left,y-h/2,w,h,h/2,o.fill||C.white,o.stroke,2);text(s,left+w/2,y+1,size,o.color||C.ink,{...font,a:'center'});return w}
const who=(w,x,y,o={})=>pill(NAME[w],x,y,{fill:TINT(w),color:C[w],size:26,...o});
const panel=(x,y,w,h,fill=C.white,stroke=C.line)=>box(x,y,w,h,18,fill,stroke,2);
function tick(x,y,p=1,color=C.leader,r=20){if(p<=0)return;box(x-r,y-r,r*2,r*2,r,color);check(x,y,r*.5,p)}
function cross(x,y,r=20){box(x-r,y-r,r*2,r*2,r,C.red);line(x-r*.35,y-r*.35,x+r*.35,y+r*.35,C.white,4);line(x-r*.35,y+r*.35,x+r*.35,y-r*.35,C.white,4)}
/** 어두운 명령 창 */
function terminal(x,y,w,h,title){box(x,y,w,h,18,C.ink);text(title,x+30,y+34,22,C.pale)}
/** 레시피 glass-pill-dictation-typing: 글자를 치는 동안 오른쪽의 빛이 꺼진다 */
function command(s,x,y,w,t,at,dur=1.2){const p=seg(t,at,at+.6,out);if(p<=0)return;const typed=clamp((t-at-.35)/dur),glow=1-ease(typed);
 fade(clamp((t-at)/.07),()=>{ctx.save();ctx.translate(x+w/2,y);ctx.scale(lerp(1.12,1,p),lerp(1.12,1,p));ctx.translate(-w/2,0);box(0,-46,w,92,46,C.white,C.line);
  const g=ctx.createLinearGradient(0,0,w,0);g.addColorStop(0,'rgba(240,163,90,0)');g.addColorStop(.6,'rgba(240,163,90,'+.35*glow+')');g.addColorStop(1,'rgba(240,163,90,'+.9*glow+')');box(3,-43,w-6,86,43,g);
  const part=s.slice(0,Math.round(s.length*typed));text(part,44,2,34,C.ink,{mono:1,w:600});if(typed<1)box(48+width(part,34,{mono:1,w:600}),-20,4,40,2,C.ink);ctx.restore()})}
/** 커밋 점과 해시 */
function commit(x,y,sha,color,p=1,label=''){if(p<=0)return;fade(p,()=>{box(x-20,y-20,40,40,20,color);text(sha,x,y+48,24,C.ink,{mono:1,a:'center',w:600});if(label)text(label,x,y-48,24,C.mute,{a:'center'})})}

/* ---------- 질문 카드. 다 걷힌 뒤에 답변이 나타난다. ---------- */
function progress(index,y=948){const w=54,gap=10,group=26;let x=100;QUESTIONS.forEach((q,i)=>{if(i&&q.id[0]!==QUESTIONS[i-1].id[0])x+=group;box(x,y,w,8,4,i<index?'#6b7785':i===index?C.white:'#2b333e');x+=w+gap})}
function questionCard(s,t){const i=QUESTIONS.indexOf(s),lift=seg(t,s.card,s.card+FILM.wipe);if(lift>=1)return;const show=(at,fn)=>rise(t,at,fn,.5,40);
 ctx.save();ctx.translate(0,-H*lift);ctx.fillStyle=C.ink;ctx.fillRect(0,0,W,H);
 show(.1,()=>text('항목 '+s.id[0]+'  '+s.group,100,190,36,C.pale,{w:600}));show(.18,()=>text(s.id,92,340,190,C.white,{w:700}));
 show(.3,()=>para(s.question,100,560,1640,56,84,C.white,{w:600}));progress(i);text(i+1+' / '+QUESTIONS.length,1820,952,30,C.pale,{mono:1,a:'right'});ctx.restore()}
function header(s){pill(s.id,100,92,{left:1,fill:C.ink,color:C.white,size:32,mono:1});const x=236,rows=wrap(s.question,1580,30,{w:600});rows.forEach((r,i)=>text(r,x,rows.length>1?72+i*42:93,30,C.ink,{w:600}))}
function caption(s,t){const line=s.lines.reduce((c,l)=>l[0]<=t?l:c,null);if(!line)return;const p=seg(t,line[0],line[0]+.35,out);fade(p*(1-seg(t,s.dur-.35,s.dur)),()=>text(line[1],100,980+(1-p)*14,40,C.ink,{w:600}))}
function drawQuestion(s,t){ctx.fillStyle=C.bg;ctx.fillRect(0,0,W,H);
 if(t>=s.card+.02){header(s);if(t>=s.card+FILM.wipe){fade(1-seg(t,s.dur-.35,s.dur),()=>ANSWER[s.id](t,s.lines.map(l=>l[0]),s));caption(s,t)}}
 questionCard(s,t)}
