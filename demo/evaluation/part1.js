/* ---------- 항목 1: 수행 결과 ---------- */
const MEMBER=DATA.members,COLX=[110,690,1270],COLW=540;
/* 1-1 (integration-hub-map): 저장소 하나에 세 사람이 동시에 이어진다 */
ANSWER['1-1']=(t,b)=>{const at=b[1]-.1,link=at+.33;
 DATA.roles.forEach((r,i)=>{const x=COLX[i]+COLW/2,pts=curve([x,600],[x,500],[960,520],[960,400]);strokePath(pts,seg(t,link,link+.35),C[r.who],7);if(t>link+.4)strokePath(pts,1,C.white,5,[14,120],-t*150-i*40);
  rise(t,at,()=>{panel(COLX[i],600,COLW,270);who(r.who,COLX[i]+30,656,{left:1,size:30});text(r.role,COLX[i]+COLW-34,656,36,C.ink,{w:700,a:'right'});fit('@'+r.login,COLX[i]+34,730,COLW-68,28,C.mute,{mono:1})});
  rise(t,b[2]+i*.15,()=>fit('PR '+MEMBER[i].merged.map(n=>'#'+n).join(' '),COLX[i]+34,810,COLW-68,32,C[r.who],{w:700}))});
 rise(t,b[0],()=>{box(560,230,800,190,24,C.ink);text('팀 저장소 1개',960,284,28,C.pale,{a:'center',w:600});text('newids/codyssey-b2-2',960,350,50,C.white,{a:'center',mono:1,w:600})})};
EXTRA['1-1']=b=>[[b[1]-.1,'pop',2],[b[1]+.25,'shimmer',0]];
/* 1-2 (graze-face-tour): main 위를 낮게 날며 병합 커밋을 본다 */
const MERGES=DATA.history.slice(1),RULES=[['PR 필수','직접 push 금지'],['승인 1명','작성자 본인은 승인할 수 없음'],['관리자 포함','팀장에게도 똑같이 적용'],['강제 푸시 금지','공유한 기록을 지킴']];
const whoOf=n=>(DATA.prs.find(p=>p.n===n)||{who:'leader'}).who;
ANSWER['1-2']=(t,b)=>{during(t,b[0]-.1,b[1]-.05,()=>RULES.forEach(([k,v],i)=>{const x=100+i%2*880,y=230+Math.floor(i/2)*330;rise(t,b[0]+i*.35,()=>{panel(x,y,840,290);tick(x+80,y+145,seg(t,b[0]+i*.35+.3,b[0]+i*.35+.7),C.leader,34);text(k,x+150,y+118,50,C.ink,{w:700});text(v,x+150,y+188,30,C.mute)})}));
 during(t,b[1],b[2]-.05,()=>{const span=b[2]-b[1],p=clamp((t-b[1])/(span-.4)),far=(MERGES.length-1)*330;ctx.save();ctx.beginPath();ctx.roundRect(100,210,1720,690,24);ctx.clip();ctx.fillStyle='#dfe6ec';ctx.fillRect(100,210,1720,690);
  view({px:lerp(250,far-60,p),py:60,sx:960,sy:580,rx:46,rz:-8,d:1800,s:1.75},()=>{line(-900,0,far+900,0,C.ink,12);MERGES.forEach((m,i)=>{const x=i*330,land=clamp((p*(far-400)+650-x)/420),z=150*(1-fall(land)),w=whoOf(m.n);if(land<=0)return;box(x-13,-13,26,26,13,C.white,C.ink,6);fade(clamp(land*3),()=>{ground(x-130,40,260,130,16,z,150);raise(z,()=>{box(x-130,40,260,130,16,C.white,C[w],3);text('PR #'+m.n,x-104,84,40,C[w],{w:700});text(m.sha,x-104,134,30,C.mute,{mono:1})})})})});ctx.restore()});
 rise(t,b[2],()=>MERGES.forEach((m,i)=>{const x=100+i%8*217,y=250+Math.floor(i/8)*310,bad=DATA.unapproved.includes(m.n),w=whoOf(m.n),hot=bad&&t>b[3],by=(DATA.prs.find(p=>p.n===m.n)||{by:[]}).by[0];
  box(x,y,200,270,18,hot?C.redT:C.white,hot?C.red:C.line,2);text('#'+m.n,x+100,y+56,44,C.ink,{w:700,a:'center'});text(m.sha,x+100,y+104,24,C.mute,{mono:1,a:'center'});
  if(!bad)rise(t,b[2]+.3+i*.05,()=>{tick(x+100,y+160,1);text(NAME[by]+' 승인',x+100,y+222,27,C[by],{w:600,a:'center'})});else if(hot)rise(t,b[3]+.1,()=>{text('승인 없음',x+100,y+168,30,C.red,{w:700,a:'center'});text(m.n===1?'환경 준비':'시연 자료',x+100,y+218,26,C.ink,{a:'center'})})}))};
EXTRA['1-2']=b=>[...RULES.map((r,i)=>[b[0]+i*.35,'pop',i]),[b[1],'whoosh',0],...MERGES.map((m,i)=>[b[1]+.3+i*.17,'thud',i%6,.6]),[b[3],'warn',0,.7]];
/* 1-3: 이슈와 PR을 선으로 잇는다 */
ANSWER['1-3']=(t,b)=>{const ry=i=>232+i*48,rows=DATA.prs,issues=[...new Set(rows.map(p=>p.issue).filter(Boolean))],iy=n=>{const ys=rows.map((p,i)=>p.issue===n?ry(i):0).filter(Boolean);return ys.reduce((a,y)=>a+y,0)/ys.length};
 rise(t,b[0]-.2,()=>{text('이슈 '+issues.length+'개',300,190,28,C.mute,{w:600,a:'center'});text('PR '+rows.length+'개',1230,190,28,C.mute,{w:600,a:'center'})});
 issues.forEach((n,i)=>rise(t,b[0]+i*.05,()=>{const shut=t>b[1]+.3+i*.08;pill('#'+n,300,iy(n),{width:130,h:40,size:25,fill:shut?C.leaderT:C.white,stroke:shut?C.leader:C.line});if(shut)rise(t,b[1]+.3+i*.08,()=>text('닫힘',210,iy(n)+1,25,C.leader,{w:600,a:'right'}))}));
 rows.forEach((p,i)=>{const y=ry(i),bad=!p.issue;rise(t,b[0]+i*.05,()=>{const hot=bad&&t>b[2];pill('#'+p.n,1230,y,{width:130,h:40,size:25,fill:hot?C.redT:TINT(p.who),color:hot?C.red:C[p.who]});text(NAME[p.who],1320,y+1,25,C[p.who],{w:600})});
  if(!bad){strokePath(curve([368,iy(p.issue)],[700,iy(p.issue)],[830,y],[1162,y]),seg(t,b[0]+.5+i*.09,b[0]+1.1+i*.09),C[p.who],4);if(t>b[1])rise(t,b[1]+i*.05,()=>text('Closes #'+p.issue,1430,y+1,25,C.mute,{mono:1}))}
  else rise(t,b[2],()=>text('Refs: #10 (이슈 없음)',1430,y+1,25,C.red,{w:600}))})};
EXTRA['1-3']=b=>[...DATA.prs.slice(0,13).map((p,i)=>[b[0]+.5+i*.09,'blip',i%8,.6]),[b[1]+.4,'ok',0],[b[2],'warn',0,.6]];
/* 1-4 (list-stack-press): PR 카드가 쌓이며 더미를 누른다 */
const STACK=(i,k)=>.2+k*.42+i*.14;
ANSWER['1-4']=(t,b)=>MEMBER.forEach((m,i)=>{const x=COLX[i],count=m.merged.filter((n,k)=>t>b[0]+STACK(i,k)+.4).length;rise(t,b[0]-.2,()=>{who(m.who,x+20,236,{left:1,size:32});text(count+'개',x+COLW-20,236,48,C[m.who],{w:700,a:'right'});line(x,892,x+COLW,892,C.line,4)});
 const press=m.merged.reduce((s,n,k)=>s+pulse(t,b[0]+STACK(i,k)+.4,b[0]+STACK(i,k)+.5,b[0]+STACK(i,k)+.75),0)*9;
 m.merged.forEach((n,k)=>{const at=b[0]+STACK(i,k),p=seg(t,at,at+.45,fall);if(p<=0)return;const y=776-k*114+press*(k+1)/m.merged.length,none=m.unlisted.includes(n),hot=none&&t>b[2],sha=DATA.prs.find(q=>q.n===n).sha;fade(clamp(p*3),()=>{ctx.save();ctx.beginPath();ctx.rect(0,285,W,H);ctx.clip();ctx.translate(0,-(1-p)*320);box(x,y,COLW,102,16,hot?C.redT:C.white,hot?C.red:C[m.who],2);text('PR #'+n,x+30,y+52,38,hot?C.red:C[m.who],{w:700});text(sha,x+210,y+53,26,C.mute,{mono:1});ctx.restore();
  if(!none)rise(t,b[1]+.2+k*.1,()=>{text('링크',x+COLW-78,y+53,26,C.leader,{w:600,a:'right'});tick(x+COLW-46,y+51,1,C.leader,18)});else rise(t,b[2],()=>text('표에 없음',x+COLW-30,y+53,28,C.red,{w:700,a:'right'}))})})});
EXTRA['1-4']=b=>[...MEMBER.flatMap((m,i)=>m.merged.map((n,k)=>[b[0]+STACK(i,k)+.4,'thud',k,.8])),[b[1]+.3,'ok',0],[b[2],'warn',0,.6]];
/* 1-5: 리뷰한 PR 수와, 리뷰를 받고 고친 결과 */
ANSWER['1-5']=(t,b)=>{MEMBER.forEach((m,i)=>rise(t,b[0]+i*.6,()=>{const y=232+i*92;who(m.who,100,y,{left:1,size:30});text('리뷰한 PR '+m.reviewed.length+'개',260,y+1,34,C.ink,{w:700});m.reviewed.forEach((n,k)=>rise(t,b[0]+i*.6+.2+k*.08,()=>pill('#'+n,640+k*150,y,{width:130,size:28,fill:TINT(m.who),color:C[m.who]})))}));
 DATA.fixes.forEach((f,i)=>rise(t,i?b[2]+(i-1)*1.6:b[1],()=>{const x=COLX[i];panel(x,500,COLW,390,C.white,C[f.who]);who(f.who,x+28,554,{left:1});text('PR #'+f.pr,x+COLW-28,554,30,C.ink,{w:700,a:'right'});fit(f.call,x+30,634,COLW-60,34,C.ink,{mono:1,w:600});text('전',x+30,706,26,C.mute,{w:600});fit(f.before,x+90,706,COLW-120,30,C.red,{mono:1});
  text('후',x+30,766,26,C.mute,{w:600});text('ValueError',x+90,766,30,C.leader,{mono:1,w:600});text('반영한 커밋',x+30,840,26,C.mute);text(f.sha,x+COLW-28,840,32,C.ink,{mono:1,w:600,a:'right'})}))};
EXTRA['1-5']=b=>[...MEMBER.map((m,i)=>[b[0]+i*.6,'pop',i*2]),[b[1]+.3,'ok',0],[b[2]+.3,'ok',0],[b[2]+1.9,'ok',0]];
/* 1-6: 비자명 충돌의 두 기준에 하나씩 들어맞는다 */
const CLASHES=[{n:1,rule:'같은 줄을 서로 다르게 수정',pr:17,sha:'db50fc2',rows:[['member2','feature/<주제>-<이슈번호>'],['member1','feature/<이름>-<주제>']],file:'docs/CONTRIBUTING.md'},{n:2,rule:'이름 변경 + 내용 수정',pr:22,sha:'08dd878',rows:[['leader','src/utils → src/toolkit'],['member1','snake_case 추가']],file:'tests/test_string_utils.py'}];
ANSWER['1-6']=(t,b)=>CLASHES.forEach((c,i)=>rise(t,b[0]+i*.4,()=>{const x=100+i*880,on=b[i+1];panel(x,220,840,670);text('충돌 #'+c.n,x+40,286,46,C.ink,{w:700});rise(t,b[0]+1.6+i*.3,()=>pill('비자명',x+800-140,286,{left:1,fill:C.leaderT,color:C.leader,size:28}));
 rise(t,on,()=>{text(c.file,x+40,366,28,C.mute,{mono:1});c.rows.forEach(([w,s],k)=>rise(t,on+.2+k*.5,()=>{const y=420+k*120;box(x+40,y,760,100,14,TINT(w));text(NAME[w],x+66,y+51,28,C[w],{w:700});fit(s,x+180,y+51,600,31,C.ink,{mono:1,w:600})}))});
 rise(t,on+1.4,()=>{tick(x+62,712,1);text(c.rule,x+100,713,34,C.ink,{w:700});text('PR #'+c.pr+'에서 병합 커밋 '+c.sha+'로 해결',x+40,800,29,C.mute)})}));
EXTRA['1-6']=b=>[[b[1]+.7,'thud',1],[b[1]+1.4,'ok',0],[b[2]+.7,'thud',2],[b[2]+1.4,'ok',0]];
/* 1-7: 누가 수행하고 누가 검토했나 */
ANSWER['1-7']=(t,b)=>{rise(t,b[0]-.2,()=>['시나리오','수행과 기록','검토'].forEach((s,i)=>text(s,[140,760,1180][i],228,28,C.mute,{w:600})));
 DATA.docs.scenarios.forEach(([name,did,saw],i)=>rise(t,b[0]+i*.45,()=>{const y=268+i*156,hot=!i&&t>b[2],key=s=>Object.keys(NAME).find(k=>NAME[k]===s);box(100,y,1720,136,18,hot?C.redT:C.white,hot?C.red:C.line,2);text('git '+(i?name:'commit --amend'),140,y+69,38,C.ink,{mono:1,w:600});
  rise(t,b[1]+i*.2,()=>who(key(did),760,y+68,{left:1,size:32}));rise(t,b[1]+1.2+i*.2,()=>who(key(saw),1180,y+68,{left:1,size:32}));if(!i)rise(t,b[2],()=>text("'작성 예정' 문구 남음",1780,y+69,32,C.red,{w:700,a:'right'}))}))};
EXTRA['1-7']=b=>[...[0,1,2,3].map(i=>[b[0]+i*.45,'pop',i]),[b[2],'warn',0,.6]];
/* 1-8: 문서 세 개의 목차 */
ANSWER['1-8']=(t,b)=>{const D=DATA.docs,lists=[D.guide.map((s,i)=>(i+1)+'. '+s.replace(/ \(.*/,'')),D.conflict,D.log],names=['CONTRIBUTING.md','conflict-resolution.md','troubleshooting-log.md'],notes=[D.guide.length+'개 절','2건이 같은 6칸','3건이 같은 제목'],at=[b[1],b[1]+1.8,b[2]];
 names.forEach((n,i)=>rise(t,b[0]+i*.4,()=>{const x=COLX[i];panel(x,220,COLW,670);text('docs/',x+34,268,26,C.mute,{mono:1});fit(n,x+34,312,COLW-68,36,C.ink,{mono:1,w:600});line(x+34,350,x+COLW-34,350,C.line,2);
  lists[i].forEach((s,k)=>rise(t,at[i]+k*.08,()=>fit(s,x+34,392+k*50,COLW-68,29,C.ink)));rise(t,at[i]+.7,()=>pill(notes[i],x+34,846,{left:1,fill:C.leaderT,color:C.leader,size:27}));
  if(i===2)rise(t,b[2]+2.4,()=>pill('amend: 제목 없음',x+COLW-34-246,846,{left:1,width:246,fill:C.redT,color:C.red,size:27}))}))};
EXTRA['1-8']=b=>[[b[0],'pop',0],[b[0]+.4,'pop',2],[b[0]+.8,'pop',4],[b[2]+2.4,'warn',0,.6]];
