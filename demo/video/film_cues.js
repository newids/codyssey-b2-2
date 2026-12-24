/* ---------- 효과음 목록. 화면과 같은 상수에서 시각을 얻으므로 연출을 고쳐도 소리가 따라온다. ----------
 * sound.py가 film.cues를 읽어 소리를 만든다.
 * t: 영상 전체 기준 시각(초), kind: sound.py의 효과음 이름, n: 음 높이 순서, g: 크기 배율 */
const CUES=(()=>{const list=[];
 const on=(name,fn)=>{const s=SCENES.find(x=>x.name===name);fn((t,kind,n=0,g=1)=>list.push({t:s.at+t,kind,n,g}),s)};
 const typing=(add,a,dur,chars)=>{const n=Math.max(1,Math.min(chars,Math.round(dur/.075)));for(let i=0;i<n;i++)add(a+dur*i/n,'key',i)};
 const clash=add=>{add(.7,'move',0,.8);add(.95,'move',1,.8);add(3.4,'thud',0,1.1);add(3.45,'warn');add(8.2,'move',0,.8);add(8.8,'pop',2);add(9.1,'pop',4);add(9.9,'ok')};

 SCENES.forEach(s=>{if(s.wipe)list.push({t:s.at,kind:'whoosh',n:0,g:1});
  // main에 PR이 병합될 때마다 한 음씩 올라간다
  if(s.to>s.from){const at=s.fill??s.dur-1.3,n=s.to-s.from;for(let i=0;i<n;i++)list.push({t:s.at+at+.9*(i+1)/n,kind:'chime',n:(s.from+i)%8,g:.6})}});
 on('소개',add=>{typing(add,TYPE.a,TYPE.b-TYPE.a,DRAFT.length);typing(add,TYPE.c,TYPE.d-TYPE.c,PLAIN.length);typing(add,TYPE.d,TYPE.e-TYPE.d,FINAL.length);
  LANES.forEach((l,i)=>add(TYPE.e+.9+i*.3,'chime',i*2))});
 on('역할',add=>{JOBS.forEach((j,i)=>add(.8+i*.15,'thud',i,.8));PICK.forEach((a,i)=>{add(a,'move',i);add(a+2.5,'thud',i,.8)})});
 on('충돌 #1',clash);
 on('충돌 #2',clash);
 on('리뷰',add=>{add(PILL_POP,'pop',0);typing(add,PILL_POP+.3,PILL_TIME-PILL_POP-.4,CMD.length);STOPS.forEach((s,i)=>add(s[2],i===5?'ok':'pop',i));SAYS.forEach((s,i)=>add(s[2],'blip',i*2))});
 on('이름 변경',add=>{add(FLIP-.1,'whoosh',0,.8);SPOTS.forEach((s,i)=>add(JOIN+i*.03,'pop',i,.6));add(PIPE+.35,'shimmer')});
 on('되돌리기',add=>{BEAT.forEach((b,i)=>add(b,'blip',i*2));const at=(i,t,...cue)=>add(BEAT[i]+t,...cue);
  at(0,1.2,'warn',0,.7);at(0,1.7,'drop');at(0,2.2,'pop',3);at(1,1.3,'move');at(1,2.6,'drop');at(1,3.7,'pop',4);
  at(2,1,'move');at(2,2,'pop',2);at(2,3.8,'move',1);at(2,4.4,'thud');at(3,1.8,'pop',4);at(3,2.2,'move');at(3,3.2,'ok')});
 on('둘러보기',add=>PRS.forEach((p,i)=>{add(LAND(i),'thud',i%6,.9);add(LAND(i)+.3,'blip',i%8,.7)}));
 on('테스트',add=>{GROUPS.forEach((g,i)=>{add(CUE(i),'thud',i,1.2);add(CUE(i)+.15,'blip',i)});add(LAST_CUE+.75,'shimmer')});
 on('요약',add=>CUT.forEach((c,i)=>{if(i)add(c-.25,'whoosh',0,.6);add(c+.75,'pop',i*2)}));
 on('완성',add=>{PRS.forEach((p,i)=>add(.7+i*.09,'pop',i%8,.4));ROLL_AT.forEach((a,i)=>add(a,'move',i,.8));add(ROLL_AT[2]+ROLL_LEN*.8,'shimmer');for(let i=0;i<4;i++)add(4.4+i*.22,'blip',i*2,.8)});
 return list.sort((a,b)=>a.t-b.t)})();
/** 끝말이 'main'에 멈추는 시각. 음악의 마지막 마디가 여기서 시작한다. */
const FINALE=SCENES[SCENES.length-1].at+ROLL_AT[2]+ROLL_LEN;
