/* ---------- 항목 2: 우리 팀의 방법 ---------- */
/* 2-1 (element-body-moves): 기준 카드를 한 장씩 들고 그림자는 책상에 남는다 */
const UNITS=[['1','목적이 하나','PR 제목을','한 줄로 쓴다'],['2','혼자 병합 가능','main이','깨지지 않는다'],['3','한 번에 리뷰','담당 파일이나','섹션 한 곳']];
ANSWER['2-1']=(t,b)=>{rise(t,b[0],()=>['작업 1개','이슈 1개','브랜치 1개','PR 1개'].forEach((s,i)=>{pill(s,310+i*433,236,{width:300,h:66,size:32,fill:C.ink,color:C.white});if(i)text('=',310+i*433-216,236,44,C.mute,{w:700,a:'center'})}));
 view({px:960,py:580,sx:960,sy:560,rx:24,d:2200},()=>UNITS.forEach(([n,a,p,q],i)=>{const x=COLX[i]+20,w=COLW-40,y=370,h=350,on=b[i+1],up=seg(t,on-.15,on+.35,out)*(1-seg(t,(b[i+2]||1e9)-.45,(b[i+2]||1e9)-.15,fall)),z=100*up,show=seg(t,b[0]+.5+i*.15,b[0]+.95+i*.15,out);
  fade(show,()=>{ground(x,y,w,h,22,z,100);raise(z,()=>{box(x,y,w,h,22,C.white,up>.3?C.leader:C.line,3);text(n,x+40,y+66,54,up>.3?C.leader:C.mute,{w:700});text(a,x+40,y+146,48,C.ink,{w:700});text(p,x+40,y+224,36,C.mute);text(q,x+40,y+276,36,C.mute)})})}));
 rise(t,b[4],()=>{box(100,790,1720,100,18,C.leaderT);text('PR #23',140,841,36,C.leader,{w:700});text('refactor: rename utils package to toolkit',310,841,34,C.ink,{mono:1,w:600});text('폴더 이름만 변경',1780,841,30,C.leader,{w:600,a:'right'})})};
EXTRA['2-1']=b=>[1,2,3].flatMap(i=>[[b[i]-.1,'move',i],[(b[i+1]||0)-.15,'thud',i,.7]]);
/* 표 한 줄에 PR 14개의 점검 결과를 놓는다 */
function checkRow(t,at,label,bad,y,x0=560){rise(t,at,()=>{text(label,100,y,32,C.ink,{w:700});DATA.prs.forEach((p,i)=>rise(t,at+.15+i*.04,()=>{const x=x0+i*89,no=bad.includes(p.n);text('#'+p.n,x,y-42,23,C.mute,{a:'center',w:600});no?cross(x,y+4,23):tick(x,y+4,1,C.leader,23)}))})}
ANSWER['2-2']=(t,b)=>{const F1=[['연결 이슈','Closes #'],['변경 사항(What)','무엇을 바꿨나'],['변경 이유(Why)','왜 바꿨나'],['테스트/검증(How)','어떻게 확인했나']],F2=[['할 일','무엇을 하나'],['완료 조건','언제 끝난 것인가'],['브랜치','feature/<이름>-<주제>']];
 const form=(x,w,title,rows,at,step)=>rise(t,at,()=>{panel(x,210,w,430);text(title,x+34,254,26,C.mute,{mono:1});rows.forEach(([k,v],i)=>rise(t,at+.4+i*step,()=>{const y=306+i*82;box(x+30,y-28,w-60,72,12,C.bg);text(k,x+54,y+8,32,C.ink,{w:700});text(v,x+w-54,y+9,28,C.mute,{a:'right',mono:/[#<-]/.test(v)})}))});
 form(100,960,'.github/PULL_REQUEST_TEMPLATE.md',F1,b[0],.45);form(1100,720,'.github/ISSUE_TEMPLATE/task.md',F2,b[1],.35);
 checkRow(t,b[2],'What / Why / How',DATA.missing['What/Why/How'],740);checkRow(t,b[3],'이슈 연동',DATA.missing['이슈 연동'],862)};
EXTRA['2-2']=b=>[...[0,1,2,3].map(i=>[b[0]+.4+i*.45,'pop',i]),[b[2]+.6,'ok',0],[b[3]+.6,'warn',0,.6]];
ANSWER['2-3']=(t,b)=>{const KIND=['질문','대안 제안','리스크 지적','개선 제안'];
 rise(t,b[0],()=>{panel(100,210,520,190);text('LGTM',360,290,70,C.pale,{w:700,a:'center'});line(250,292,250+220*seg(t,b[0]+.7,b[0]+1.1),292,C.red,8);text('이것만으로는 부족',360,362,27,C.mute,{a:'center'})});
 rise(t,b[0]+1.3,()=>{box(650,210,1170,190,18,C.ink);text('PR마다 실질 코멘트 1개 이상',1235,306,54,C.white,{w:700,a:'center'})});
 rise(t,b[1],()=>{KIND.forEach((s,i)=>rise(t,b[1]+.8+i*.35,()=>pill(s,100+i*440+200,462,{width:400,h:62,size:31,fill:C.member2T,color:C.member2})));panel(100,518,1720,130);who('leader',130,583,{left:1,size:28});text('chunk([1, 2], -1)이 오류 없이 []를 돌려줍니다.',262,584,33,C.ink,{w:600});text('PR #21',1786,584,30,C.mute,{w:600,a:'right'})});
 rise(t,b[2],()=>{const S=['코멘트','답글과 반영 커밋','대화 해결','병합'];S.forEach((s,i)=>rise(t,b[2]+i*.45,()=>{const x=100+i*440;pill(s,x+200,714,{width:330,h:62,size:29,fill:i===3?C.leader:C.white,color:i===3?C.white:C.ink,stroke:i===3?C.leader:C.line});if(i)arrow(x-62,714,x+26,714,C.mute,4,14)}))});
 checkRow(t,b[3],'실질 코멘트',DATA.missing['실질 코멘트'],840);rise(t,b[3]+1.2,()=>[23,27].forEach(n=>text('인사뿐',560+DATA.prs.findIndex(p=>p.n===n)*89,889,24,C.red,{w:700,a:'center'})))};
EXTRA['2-3']=b=>[[b[0]+.7,'drop',0,.8],[b[0]+1.3,'thud',0],...[0,1,2,3].map(i=>[b[1]+.8+i*.35,'blip',i]),...[0,1,2,3].map(i=>[b[2]+i*.45,'pop',i]),[b[3]+.7,'ok',0]];
/* 2-4: 네 단계가 차례로 이어진다 */
const FLOW=[['공유','PR 작성자',['파일과 상대 PR 알리기','마커를 먼저 저장'],'git diff > ../conflict.txt'],['해결','두 작성자',['최신 main을 merge','의도를 맞추고 테스트'],'git merge origin/main'],['기록','PR 작성자',['마커와 해결 과정','결과와 배운 점'],'conflict-resolution.md'],['확인','리뷰어',['해결 결과 보기','승인한 뒤 병합'],'Approve']];
ANSWER['2-4']=(t,b)=>{line(140,300,140+1640*clamp(b.reduce((s,x)=>s+seg(t,x-.1,x+.5),0)/4),300,C.leader,8);
 FLOW.forEach(([k,w,rows,code],i)=>rise(t,b[i],()=>{const x=100+i*436,now=t>=b[i]&&t<(b[i+1]||1e9);box(x+182,274,52,52,26,C.leader,C.white,4);text(i+1+'',x+208,301,28,C.white,{w:700,a:'center'});box(x,370,412,440,20,now?C.leaderT:C.white,now?C.leader:C.line,2);text(k,x+36,440,56,C.ink,{w:700});text(w,x+376,444,28,C.mute,{a:'right'});rows.forEach((s,j)=>text(s,x+36,540+j*56,32,C.ink));box(x+24,690,364,80,12,C.ink);fit(code,x+44,731,324,26,C.white,{mono:1})}));
 rise(t,b[0]-.2,()=>text('rebase와 강제 푸시는 쓰지 않습니다.',100,860,29,C.mute))};
EXTRA['2-4']=b=>b.map((x,i)=>[x+.2,'thud',i]);
/* 2-5: 고정한 칸과, 그 칸이 하는 일 */
ANSWER['2-5']=(t,b)=>{const L=['참여자','상황','명령과 절차','결과와 주의점','선택한 이유','관련 PR'],focus=t>=b[2]&&t<b[3]?2:t>=b[1]&&t<b[2]?1:-1;
 L.forEach((s,i)=>rise(t,b[0]+.2+i*.4,()=>{const y=214+i*114,on=i===focus;box(100,y,600,100,16,on?C.leaderT:C.white,on?C.leader:C.line,2);text(i+1+'',140,y+51,34,on?C.leader:C.mute,{w:700});text(s,200,y+51,38,C.ink,{w:700})}));
 during(t,b[1],b[2]-.05,()=>[['push 전','amend, reset --soft','나만 가진 커밋이라 고쳐도 된다','leader'],['push 후','revert','이미 공유해서 새 커밋으로 취소한다','member2']].forEach(([k,c,s,w],i)=>rise(t,b[1]+.6+i*.7,()=>{const y=214+i*346;box(750,y,1070,320,20,TINT(w));text(k,800,y+72,44,C[w],{w:700});text(c,800,y+160,50,C.ink,{mono:1,w:600});text(s,800,y+246,32,C.ink)})));
 during(t,b[2],b[3]-.05,()=>{terminal(750,214,1070,670,'docs/troubleshooting-log.md, 시나리오 3');[['$ git revert --no-edit 35c474e',1],['$ git log --oneline -3',1],['d06eb56 Revert "feat: add day first format…"'],['9a48cf7 Merge pull request #24 from newids/…'],['35c474e feat: add day first format function…'],['$ python3 -m unittest discover -s tests -t .',1],['Ran 42 tests in 0.001s'],['OK']].forEach(([s,hi],i)=>rise(t,b[2]+.3+i*.2,()=>text(s,786,312+i*70,30,hi?C.white:'#b9c4cf',{mono:1,w:hi?600:400})))});
 rise(t,b[3],()=>{command('bash scripts/demo_troubleshooting.sh',750,300,1070,t,b[3],1.1);rise(t,b[3]+1.6,()=>{panel(750,390,1070,300);text('임시 저장소에서 연습해 봅니다',800,460,38,C.ink,{w:700});['amend','reset','stash','revert'].forEach((s,i)=>pill(s,800+i*245,560,{left:1,width:220,h:66,size:30,mono:1,fill:C.leaderT,color:C.leader}));text('팀 저장소는 바뀌지 않습니다.',800,640,29,C.mute)})})};
EXTRA['2-5']=b=>[...[0,1,2,3,4,5].map(i=>[b[0]+.2+i*.4,'thud',i,.8]),[b[1],'move',0],[b[2],'move',1],...Array.from({length:12},(_,i)=>[b[3]+.35+i*.09,'key',i]),[b[3]+1.6,'ok',0]];
