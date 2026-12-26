/* ---------- 항목 4: 만약 이런 일이 생기면 ---------- */
/* 4-1: 평소 흐름을 가장 짧게 돈다 */
const HOTFIX=[['이슈와 공유','무엇이 깨졌고 누가 고치나'],['최신 main에서 분기','feature/<이름>-hotfix-<주제>'],['최소 수정','재현하는 테스트를 더한다'],['PR 열기','Closes #n, 제목은 fix:'],['리뷰와 승인','리뷰어 1명이 바로 본다'],['병합, 테스트, 배포','다른 브랜치도 main을 받는다']];
ANSWER['4-1']=(t,b)=>{const at=HOTFIX.map((h,i)=>b[Math.floor(i/2)]+(i%2)*1.5),pos=i=>[100+i%3*580,220+Math.floor(i/3)*320];
 HOTFIX.forEach(([k,s],i)=>rise(t,at[i],()=>{const [x,y]=pos(i),now=t<(at[i+1]||b[3]);panel(x,y,560,260,now?C.leaderT:C.white,now?C.leader:C.line);text(i+1+'',x+40,y+72,56,C.leader,{w:700});text(k,x+40,y+146,44,C.ink,{w:700});fit(s,x+40,y+206,490,29,C.mute,{mono:/feature/.test(s)})}));
 rise(t,b[3],()=>{box(100,820,1720,76,18,C.member1T);text('규칙으로 정한 순서입니다. 실제로 핫픽스를 낸 기록은 없습니다.',960,859,32,C.member1,{w:700,a:'center'})})};
EXTRA['4-1']=b=>[0,1,2,3,4,5].map(i=>[b[Math.floor(i/2)]+(i%2)*1.5,'thud',i]);
/* 4-2 (glass-pill-dictation-typing): 어디에 올렸는지로 갈리고, 훅이 막는다 */
ANSWER['4-2']=(t,b)=>{[['main에 있거나 리뷰 중','커밋은 그대로 둔다',['PR 제목과 본문으로 의미를 보완','실제로 db50fc2의 오타도 그대로 둠'],'leader'],['혼자 쓰고 리뷰 전','팀에 알린 뒤 고친다',['git rebase -i','git push --force-with-lease'],'member2']].forEach(([k,h,rows,w],i)=>rise(t,b[i],()=>{const x=100+i*880;panel(x,210,840,300);pill(k,x+34,266,{left:1,fill:TINT(w),color:C[w],size:29});text(h,x+36,346,44,C.ink,{w:700});rows.forEach((s,j)=>text(s,x+36,414+j*50,30,C.mute,{mono:i===1}))}));
 command('git commit -m "update"',100,592,800,t,b[2],.9);
 rise(t,b[2]+1.4,()=>{terminal(100,660,1720,232,'tools/commit_lint.py의 실제 판정');DATA.lint.forEach((l,i)=>rise(t,b[2]+1.6+i*.3,()=>{const y=732+i*42;text(l.error?'FAIL':'OK',136,y,28,l.error?'#ff9aa2':'#6fd3c6',{mono:1,w:600});text(l.message,240,y,28,C.white,{mono:1});text(l.error,1784,y,27,'#b9c4cf',{a:'right'})}))})};
EXTRA['4-2']=b=>[[b[0],'pop',0],[b[1],'pop',2],...Array.from({length:10},(_,i)=>[b[2]+.35+i*.09,'key',i]),[b[2]+1.6,'warn',0,.8],[b[2]+2.5,'ok',0]];
/* 4-3: 원인마다 예방법을 하나씩 짝짓는다 */
const CAUSES=[['같은 부분을 동시에 수정','파일과 섹션 담당을 나눈다'],['오래된 브랜치','작게 나누고 하루 한 번 main을 받는다'],['이름 변경 같은 넓은 변경','먼저 알리고 단독 PR로 병합한다'],['정하지 않은 병합 순서','순서를 정하고 뒤 PR이 main을 받는다']];
ANSWER['4-3']=(t,b)=>{command('git log -- docs/CONTRIBUTING.md',100,258,860,t,b[0],1.2);rise(t,b[0]+1.6,()=>{pill('충돌 #1  같은 줄',1000,258,{left:1,width:390,h:80,size:30,fill:C.member2T,color:C.member2});pill('충돌 #2  이름 변경',1430,258,{left:1,width:390,h:80,size:30,fill:C.member1T,color:C.member1})});
 rise(t,b[1]-.1,()=>{text('원인',140,346,28,C.mute,{w:600});text('예방',980,346,28,C.mute,{w:600})});
 CAUSES.forEach(([c,p],i)=>{const y=376+i*130,on=i<2?b[2]+i*1.2:b[3]+(i-2)*1.5;rise(t,b[1]+.2+i*.3,()=>{panel(100,y,740,112);fit(c,140,y+57,660,36,C.ink,{w:700})});strokePath([[840,y+56],[940,y+56]],seg(t,on,on+.35),C.leader,7);rise(t,on+.25,()=>{box(940,y,880,112,18,C.leaderT,C.leader,2);fit(p,980,y+57,800,36,C.ink,{w:700})})})};
EXTRA['4-3']=b=>[...Array.from({length:12},(_,i)=>[b[0]+.35+i*.1,'key',i]),...[0,1,2,3].map(i=>[b[1]+.2+i*.3,'pop',i]),[b[2]+.2,'blip',0],[b[2]+1.4,'blip',2],[b[3]+.2,'blip',4],[b[3]+1.7,'blip',6]];
/* 4-4: 커밋 3개를 2개로 줄였지만 해시가 모두 바뀐다 */
ANSWER['4-4']=(t,b)=>{const R=DATA.rebase,hot=t>b[1];rise(t,b[0]-.2,()=>{panel(100,210,1000,430);text('정리 전',140,316,30,C.mute,{w:600});text('정리 후',140,506,30,C.mute,{w:600});line(330,316,330+640*seg(t,b[0],b[0]+.6),316,C.pale,7);R.before.forEach((s,i)=>commit(370+i*280,316,s,i===2&&hot?C.member1:i===1?C.pale:C.ink,seg(t,b[0]+i*.25,b[0]+.4+i*.25),['feat','fix','test'][i]))});
 rise(t,b[0]+1.6,()=>{line(330,506,330+640*seg(t,b[0]+1.6,b[0]+2.2),506,C.pale,7);R.after.forEach((s,i)=>commit(i?930:510,506,s,i?(hot?C.member1:C.leader):C.leader,seg(t,b[0]+1.8+i*.3,b[0]+2.2+i*.3),['feat + fix','test'][i]))});
 rise(t,b[0]+2.6,()=>text('정리 전 커밋은 push하지 않아 로컬 백업에만 있습니다',140,602,25,C.mute));
 rise(t,b[1]+.4,()=>text('내용은 같은데 해시가 다름',930,602,27,C.member1,{w:700,a:'center'}));
 rise(t,b[2],()=>{panel(1140,210,680,430,C.white,C.red);text('이미 받은 팀원이 있다면',1180,262,30,C.mute,{w:600});[['팀원',R.before[2]],['원격',R.after[1]]].forEach(([k,s],i)=>{const y=346+i*92;text(k,1180,y,34,C.ink,{w:700});text(s,1300,y,40,C.member1,{mono:1,w:600})});text('≠',1620,392,90,C.red,{w:700,a:'center'});rise(t,b[2]+1.4,()=>{text('중복 커밋, 충돌, 작업 유실',1180,528,32,C.ink,{w:600});text('강제 푸시가 필요해짐',1180,582,32,C.red,{w:600})})});
 [['push 전, 나만 쓰는','브랜치에서만'],['백업 브랜치를','먼저 만들기'],['리뷰가 시작되면','하지 않기'],['꼭 필요하면 알리고','--force-with-lease']].forEach(([p,q],i)=>rise(t,b[3]+i*.4,()=>{const x=100+i*436;box(x,690,412,200,18,C.leaderT,C.leader,2);tick(x+46,740,1);text(p,x+36,800,33,C.ink,{w:700});fit(q,x+36,848,344,33,C.ink,{w:700})}))};
EXTRA['4-4']=b=>[...[0,1,2].map(i=>[b[0]+i*.25,'pop',i]),[b[0]+1.8,'move',0],[b[1]+.3,'drop',0,.8],[b[2]+.4,'warn',0,.7],...[0,1,2,3].map(i=>[b[3]+i*.4,'blip',i*2])];
