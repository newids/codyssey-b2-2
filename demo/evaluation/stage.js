/* ---------- 시작과 마무리, 재생 순서 ---------- */
/* 시작 (typewriter-moves): 쓰고, 지우고, 더 빠르게 고쳐 쓴다 */
const TYPE={first:'말로 답합니다',last:'기록으로 답합니다',a:.7,b:1.7,c:2.1,d:2.6,e:3.5};
function drawIntro(s,t){ctx.fillStyle=C.ink;ctx.fillRect(0,0,W,H);const Q=TYPE,typing=t<Q.c?keystrokes(Q.first):keystrokes(Q.last),p=t<Q.b?clamp((t-Q.a)/(Q.b-Q.a)):t<Q.c?1:0;
 const shown=t<Q.c?typing[Math.round((typing.length-1)*p)]:t<Q.d?Q.first.slice(0,Math.round(Q.first.length*(1-(t-Q.c)/(Q.d-Q.c)))):typing[Math.round((typing.length-1)*clamp((t-Q.d)/(Q.e-Q.d)))];
 rise(t,.05,()=>text('B2-2 Git 협업 미션',100,250,40,C.pale,{w:600}));rise(t,.2,()=>text('평가 질문 '+QUESTIONS.length+'개,',94,390,120,C.white,{w:700}));text(shown,94,545,120,C.white,{w:700});if(t<Q.e+.3||t%1<.5&&t<Q.e+1.6)box(104+width(shown,120,{w:700}),490,8,110,2,C.white);
 [...new Set(QUESTIONS.map(q=>q.id[0]))].forEach((g,i)=>rise(t,2.6+i*.22,()=>{const mine=QUESTIONS.filter(q=>q.id[0]===g),x=100+i*436;box(x,720,412,170,18,'#1c232d','#3a4552',2);text('항목 '+g,x+30,768,28,C.pale,{w:600});text(mine.length+'개',x+382,768,28,C.pale,{w:600,a:'right'});fit(mine[0].group,x+30,834,352,36,C.white,{w:700})}));
 rise(t,3.2,()=>text('나레이션은 AI 합성 음성입니다. 기록은 PR #29까지 반영했습니다.',100,980,28,C.pale))}
/* 마무리 (vertical-word-roll-blur-cycle): 끝말이 세로로 굴러 멈춘다 */
const ROLL=['이슈','PR','커밋','저장소'],ROLL_AT=[1.2,2,2.8],rollEase=u=>.7*(1-Math.pow(1-u,5))+.3*(1+2.7*Math.pow(u-1,3)+1.7*Math.pow(u-1,2));
function drawOutro(s,t){ctx.fillStyle=C.ink;ctx.fillRect(0,0,W,H);const pos=ROLL_AT.reduce((p,a)=>p+rollEase(clamp((t-a)/.55)),0);
 rise(t,.1,()=>text('답변의 근거는',120,540,110,C.white,{w:700}));ctx.save();ctx.beginPath();ctx.rect(860,330,960,420);ctx.clip();rise(t,.3,()=>ROLL.forEach((w,i)=>{const d=Math.abs(i-pos);if(d>1.6)return;fade(d<1?1-.75*d:.15,()=>{ctx.filter=d>.05&&'filter'in ctx?'blur('+Math.min(5,d*4)+'px)':'none';text(w,880,540+(i-pos)*150,110,mix('#6b7785','#4fc7ba',clamp(1-2.4*d)),{w:700});ctx.filter='none'})}));ctx.restore();
 rise(t,3.5,()=>{text('github.com/newids/codyssey-b2-2',120,760,44,C.white,{mono:1,w:600});text('질문을 골라 다시 보려면 플레이어에서 번호를 누르세요.',120,840,32,C.pale)});progress(QUESTIONS.length)}

const DURATION=FILM.scenes.reduce((a,s)=>a+s.dur,0),TURN=.35;
function drawScene(s,t){s.id==='intro'?drawIntro(s,t):s.id==='outro'?drawOutro(s,t):drawQuestion(s,t)}
/** 장면이 바뀔 때 새 화면이 아래에서 올라와 덮는다 */
function render(t){t=Math.max(0,Math.min(DURATION-1e-4,t));const i=FILM.scenes.findLastIndex(s=>s.start<=t+1e-6),s=FILM.scenes[i],l=t-s.start,p=i?seg(l,0,TURN):1;ctx.save();
 if(p<1){const before=FILM.scenes[i-1];drawScene(before,before.dur-1e-4);ctx.beginPath();ctx.rect(0,H*(1-p),W,H*p);ctx.clip()}drawScene(s,l);ctx.restore()}
/** 효과음 목록. 화면과 같은 시각을 쓴다. t는 영상 전체 기준 초다 */
const CUES=FILM.scenes.flatMap(s=>{const b=s.lines.map(l=>l[0]);const own=s.id==='intro'?[...Array.from({length:10},(_,i)=>[TYPE.a+i*.1,'key',i]),...Array.from({length:5},(_,i)=>[TYPE.c+i*.1,'key',i]),...Array.from({length:11},(_,i)=>[TYPE.d+i*.08,'key',i]),[TYPE.e+.2,'ok',0]]
  :s.id==='outro'?[[0,'whoosh',0,.8],...ROLL_AT.map((a,i)=>[a,'move',i,.8]),[3.5,'shimmer',0]]:[[0,'whoosh',0,.7],[s.card,'move',0,.8],...(EXTRA[s.id]?EXTRA[s.id](b):b.map((x,i)=>[x,'pop',i]))];
 return own.map(([t,kind,n=0,g=1])=>({t:s.start+t,kind,n,g}))}).filter(c=>c.t<DURATION-.1).sort((a,b)=>a.t-b.t);
const GLYPHS=[...new Set(document.scripts[0].textContent)].join('');
const ready=Promise.race([Promise.all([400,500,600,700].map(w=>document.fonts.load(w+' 40px "IBM Plex Sans KR"',GLYPHS)).concat([400,500,600].map(w=>document.fonts.load(w+' 40px "IBM Plex Mono"',GLYPHS)))).catch(()=>{}),new Promise(r=>setTimeout(r,8000))]);
window.film={duration:DURATION,cues:CUES,scenes:FILM.scenes,render,ready};
ready.then(()=>render(Number(location.hash.slice(1))||0));
