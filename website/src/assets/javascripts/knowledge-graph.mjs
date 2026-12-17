import {ancestors, selectNodes, neighborhood, layout, reviewOrder} from './graph-model.mjs';

const root = document.getElementById('course-graph');
if (root) initialize().catch(error => {
  root.replaceChildren();
  const message = document.createElement('p');
  message.setAttribute('role', 'alert');
  message.textContent = '知识地图暂时无法加载。请刷新重试，或使用下方的概念卡片目录。';
  root.append(message);
  console.error('Course graph:', error);
});

async function initialize() {
  const response = await fetch(new URL('../data/course-graph.json', import.meta.url));
  if (!response.ok) throw new Error(`HTTP ${response.status}`);
  const graph = await response.json();
  if (graph.schema_version !== 1) throw new Error('Unsupported graph schema');
  const byId = new Map(graph.nodes.map(n => [n.id, n]));
  const siteBase = new URL('../../', import.meta.url);
  const state = {level:'card', query:'', pillar:'', session:'', group:'', card:'', selected:'', all:false, related:false, sheet:false, reference:false};
  const el = (tag, text = '', cls = '') => { const e = document.createElement(tag); if (text) e.textContent=text; if(cls) e.className=cls; return e; };
  const button = (text, action, cls='') => {const b=el('button',text,cls); b.type='button'; b.addEventListener('click',action); return b;};
  const label = (text, control) => {const l=el('label',text); l.append(control); return l;};
  const select = (name, entries, action) => {
    const s=el('select'); s.setAttribute('aria-label',name);
    for(const [value,text] of entries) {const o=el('option',text);o.value=value;s.append(o);}
    s.addEventListener('change',()=>action(s.value));return s;
  };
  root.replaceChildren();
  const toolbar=el('div','','kg-toolbar');
  const count=level=>graph.nodes.filter(n=>n.level===level).length;
  const levelSelect=select('地图层级',[['card',`全课概览 · ${count('card')} 张卡片`],['topic',`按课细化 · ${count('topic')} 个知识点`]],value=>{state.level=value;state.card='';state.group='';state.selected='';render();});
  const search=el('input');search.type='search';search.placeholder='搜索名称、英文或别名';search.setAttribute('aria-label','搜索知识点');
  search.addEventListener('input',()=>{state.query=search.value;state.selected='';render();});
  const pillar=select('思维支柱',[['','全部思维'],...graph.pillars.map(p=>[p,p])],v=>{state.pillar=v;state.selected='';render();});
  const sessions=select('实际课次',[['','全部实际课次'],...graph.sessions.map((s,i)=>[s.id,`${i+1}. ${s.date.slice(5)} ${s.title}`])],v=>{state.session=v;state.selected='';render();});
  toolbar.append(label('查看',levelSelect),label('查找',search),label('思维',pillar),label('2026 实际课程',sessions));root.append(toolbar);
  const options=el('div','','kg-options');
  const group=select('重点主题',[['','全部重点主题'],...graph.groups.filter(g=>graph.nodes.some(n=>n.group===g.id)).map(g=>[g.id,g.title])],v=>{state.group=v;state.card='';state.selected='';render();});
  const related=el('input');related.type='checkbox';related.addEventListener('change',()=>{state.related=related.checked;render();});
  const reset=button('清除筛选',()=>{Object.assign(state,{query:'',pillar:'',session:'',group:'',card:'',selected:'',all:false});search.value='';pillar.value='';sessions.value='';group.value='';render();});
  const sheetButton=button('复习单',()=>{state.sheet=!state.sheet;state.reference=false;if(!state.sheet&&state.level==='card'){state.group='';group.value='';}render();(state.sheet?root.querySelector('.kg-sheet-tools button'):sheetButton)?.focus();});sheetButton.setAttribute('aria-pressed','false');
  options.append(group,label('显示选中节点的相关知识',related),reset,sheetButton);root.append(options);
  const status=el('p','','kg-status');status.setAttribute('role','status');status.setAttribute('aria-live','polite');root.append(status);
  const workspace=el('div','','kg-workspace'), explorer=el('section','','kg-explorer'), detail=el('section','','kg-detail');
  detail.setAttribute('aria-label','知识详情');detail.tabIndex=-1;
  const mapArea=el('div','','kg-map-area');
  const mapTools=el('div','','kg-map-tools');
  const canvas=el('div','','kg-canvas');canvas.tabIndex=0;canvas.setAttribute('aria-label','知识地图。方向键平移，加减号缩放；所有节点也可通过下方列表选择。');
  const ns='http://www.w3.org/2000/svg';
  const svg=(tag,attrs={})=>{const e=document.createElementNS(ns,tag);Object.entries(attrs).forEach(([k,v])=>e.setAttribute(k,v));return e;};
  const drawing=svg('svg',{'role':'img','aria-label':'课程知识关系图；箭头从先修指向后续知识'});canvas.append(drawing);
  let geometry, view, visibleIds=new Set(), dragging=null;
  function applyView(){drawing.setAttribute('viewBox',`${view.x} ${view.y} ${view.w} ${view.h}`);}
  function fit(){view={x:0,y:0,w:geometry.width,h:geometry.height};applyView();}
  function zoom(factor){const w=Math.max(230,Math.min(4000,view.w*factor)),h=view.h*w/view.w;view={x:view.x+(view.w-w)/2,y:view.y+(view.h-h)/2,w,h};applyView();}
  function focusMap(id){
    const points=[...neighborhood(id,graph.edges,state.all,state.related)].filter(v=>visibleIds.has(v)).map(v=>geometry.positions.get(v)).filter(Boolean);
    if(!points.length)return;
    const left=Math.min(...points.map(p=>p.x)),top=Math.min(...points.map(p=>p.y));
    view={x:left-22,y:top-30,w:Math.max(520,Math.max(...points.map(p=>p.x))-left+268),h:Math.max(350,Math.max(...points.map(p=>p.y))-top+110)};applyView();
  }
  mapTools.append(button('＋',()=>zoom(.78)),button('−',()=>zoom(1.28)),button('适配视图',fit),button('定位选中',()=>focusMap(state.selected)));
  mapTools.children[0].setAttribute('aria-label','放大地图');mapTools.children[1].setAttribute('aria-label','缩小地图');
  mapTools.append(el('span','拖动平移 · 实线必要先修 · 虚线建议先修','kg-hint'));
  canvas.addEventListener('pointerdown',e=>{if(e.button!==0)return;dragging={x:e.clientX,y:e.clientY,v:{...view},moved:false};});
  canvas.addEventListener('pointermove',e=>{if(!dragging)return;if(!e.buttons){dragging=null;return;}const rect=drawing.getBoundingClientRect(),scale=Math.max(view.w/rect.width,view.h/rect.height);const dx=e.clientX-dragging.x,dy=e.clientY-dragging.y;if(Math.abs(dx)+Math.abs(dy)>5){dragging.moved=true;canvas.setPointerCapture(e.pointerId);}view.x=dragging.v.x-dx*scale;view.y=dragging.v.y-dy*scale;applyView();});
  canvas.addEventListener('pointerup',()=>{setTimeout(()=>{dragging=null;},0);});
  canvas.addEventListener('pointercancel',()=>{dragging=null;});
  canvas.addEventListener('wheel',e=>{if(e.ctrlKey||e.metaKey){e.preventDefault();zoom(e.deltaY>0?1.1:.9);}}, {passive:false});
  canvas.addEventListener('keydown',e=>{if(e.target!==canvas)return;const step=view.w*.1;const keys={ArrowLeft:[-step,0],ArrowRight:[step,0],ArrowUp:[0,-step],ArrowDown:[0,step]};if(keys[e.key]){e.preventDefault();view.x+=keys[e.key][0];view.y+=keys[e.key][1];applyView();}else if(['+','=','-'].includes(e.key)){e.preventDefault();zoom(e.key==='-'?1.2:.8);}});
  mapArea.append(mapTools,canvas);explorer.append(mapArea);
  const listHeading=el('h2','知识列表'), list=el('div','','kg-node-list');list.setAttribute('aria-label','可用知识节点');explorer.append(listHeading,list);
  workspace.append(explorer,detail);root.append(workspace);

  function choose(id,fromList=false){
    if(!byId.has(id))return;
    const node=byId.get(id);
    if(state.level!==node.level){state.level=node.level;state.card='';state.group='';}
    state.selected=id;state.all=false;
    // 路径导航可跳出当前过滤；明确重置以保证目标始终可见。
    if(!selectNodes(graph,state).some(n=>n.id===id)){state.query='';state.pillar='';state.session='';state.group='';state.card='';search.value='';pillar.value='';sessions.value='';}
    history.replaceState(null,'',`#node=${encodeURIComponent(id)}`);
    render();focusMap(id);
    if(fromList)detail.focus({preventScroll:true});
    if(fromList && matchMedia('(max-width: 760px)').matches){detail.focus({preventScroll:true});detail.scrollIntoView({block:'start',behavior:'auto'});}
  }
  function nodeLink(id){return button(byId.get(id).title,()=>choose(id,true),'kg-text-button');}
  function draw(visible){
    drawing.replaceChildren();
    geometry=layout(visible,graph.edges,graph.groups);
    const defs=svg('defs'), marker=svg('marker',{id:'kg-arrow',viewBox:'0 0 10 10',refX:9,refY:5,markerWidth:6,markerHeight:6,orient:'auto-start-reverse'});
    marker.append(svg('path',{d:'M 0 0 L 10 5 L 0 10 z',fill:'context-stroke'}));defs.append(marker);drawing.append(defs);
    geometry.columns.forEach((title,i)=>{drawing.append(svg('rect',{x:i*250,y:0,width:246,height:geometry.height,rx:12,class:`kg-lane lane-${i}`}));const t=svg('text',{x:i*250+20,y:27,class:'kg-lane-label'});t.textContent=title;drawing.append(t);});
    const neighbors=state.selected?neighborhood(state.selected,graph.edges,state.all,state.related):new Set();
    const pathNodes=state.all?ancestors(state.selected,graph.edges):new Set();pathNodes.add(state.selected);
    const relevantEdges=graph.edges.filter(e=>visibleIds.has(e.source)&&visibleIds.has(e.target)&&
      (e.type==='prerequisite' || state.related)&&
      (e.source===state.selected||e.target===state.selected||(state.all&&e.type==='prerequisite'&&pathNodes.has(e.source)&&pathNodes.has(e.target))));
    for(const [index,edge] of relevantEdges.entries()){
      const a=geometry.positions.get(edge.source),b=geometry.positions.get(edge.target);
      // 沿节点侧边走线，避免长边穿过中间节点造成虚假的先修链。
      const sameColumn=a.x===b.x, forward=b.x>a.x;
      const ax=a.x+(sameColumn||forward?224:0), bx=b.x+(sameColumn||!forward?224:0);
      const rail=sameColumn?ax+8+(index%3)*5:(ax+bx)/2;
      const line=svg('path',{d:`M ${ax} ${a.y+30} C ${rail} ${a.y+30}, ${rail} ${b.y+30}, ${bx} ${b.y+30}`,class:`kg-edge ${edge.type} ${edge.strength||''}`});if(edge.type==='prerequisite')line.setAttribute('marker-end','url(#kg-arrow)');const tip=svg('title');tip.textContent=edge.reason;line.append(tip);drawing.append(line);}
    for(const node of visible){const p=geometry.positions.get(node.id);const g=svg('g',{transform:`translate(${p.x},${p.y})`,class:`kg-node ${node.id===state.selected?'selected':''} ${neighbors.has(node.id)?'neighbor':''}`,'data-node':node.id});
      const tip=svg('title');tip.textContent=`${node.title} · ${node.english}`;g.append(tip,svg('rect',{width:224,height:60,rx:9}));
      const words=node.title.match(/.{1,14}/gu)||[];words.slice(0,2).forEach((word,i)=>{const t=svg('text',{x:11,y:words.length>1?22+i*21:27});t.textContent=word+(i===1&&words.length>2?'…':'');g.append(t);});
      if(words.length===1){const sub=svg('text',{x:11,y:47,class:'kg-node-kind'});sub.textContent=node.level==='topic'?'知识点':node.kind==='anchor'?'来源概览':'语义概念';g.append(sub);}
      g.addEventListener('click',()=>{if(!dragging?.moved)choose(node.id);});drawing.append(g);
    }
    view={x:0,y:0,w:geometry.width,h:geometry.width*550/Math.max(300,canvas.clientWidth)};applyView();
  }
  function renderDetail(){
    detail.replaceChildren();
    const node=byId.get(state.selected);
    if(!node){detail.append(el('p','从地图或知识列表选择一个节点。','kg-eyebrow'),el('h2','先找到问题，再追溯知识'),el('p','全课概览覆盖四大思维；重点细化按实际授课主题把各次课拆为可检查的知识点。'),el('p','复习时先自己作答，再展开核对要点与常见误区；需要时把作答带去 Pi 的 /review 诊断错因。点“复习单”可按主题打印留白页与参考页。'),el('p','选中后查看先修与后续、自测问题及卡片、演示和实验。课程入口节点位于计算思维区顶部。'));return;}
    detail.append(el('p',node.level==='topic'?'重点知识点':node.kind==='anchor'?'来源锚点 / 概览卡':'语义概念卡','kg-eyebrow'),el('h2',node.title),el('p',node.english,'kg-english'),el('p',node.summary));
    detail.append(el('p',node.pillars.join(' · '),'kg-hint'));
    detail.append(el('h3','学完能做什么'));
    const goals=el('ul');node.learning_objectives.forEach(g=>goals.append(el('li',g)));detail.append(goals);
    const incoming=graph.edges.filter(e=>e.type==='prerequisite'&&e.target===node.id);
    detail.append(el('h3','先修与学习路径'));
    if(!incoming.length)detail.append(el('p','本层未声明必要先修，可从本节点的材料开始。','kg-hint'));
    incoming.forEach(edge=>{const box=el('div','','kg-relation');box.append(el('span',edge.strength==='hard'?'必要先修':'建议先修','kg-badge'),nodeLink(edge.source),el('p',edge.reason));detail.append(box);});
    const allButton=button(state.all?'收起全部先修':'展开全部先修',()=>{state.all=!state.all;render();focusMap(node.id);detail.focus({preventScroll:true});});allButton.setAttribute('aria-pressed',String(state.all));detail.append(allButton);
    if(state.all){const ids=ancestors(node.id,graph.edges);const required=ancestors(node.id,graph.edges,false);detail.append(el('p',`共 ${ids.size} 个先修节点，其中仅沿必要关系可达 ${required.size} 个。建议路径可按需选读。`,'kg-hint'));const ul=el('ul');const ordered=[...ids].sort((a,b)=>(geometry.positions.get(a)?.rank||0)-(geometry.positions.get(b)?.rank||0)||a.localeCompare(b));ordered.forEach(id=>{const li=el('li');li.append(nodeLink(id),el('span',required.has(id)?' · 必要路径':' · 建议路径'));ul.append(li);});detail.append(ul);}
    const outgoing=graph.edges.filter(e=>e.type==='prerequisite'&&e.source===node.id);
    if(outgoing.length){detail.append(el('h3','接下来可以学'));const ul=el('ul');outgoing.forEach(e=>{const li=el('li');li.append(nodeLink(e.target),el('span',e.strength==='soft'?' · 建议联系':''));ul.append(li);});detail.append(ul);}
    if(state.related){const others=graph.edges.filter(e=>e.type==='related'&&(e.source===node.id||e.target===node.id));if(others.length){detail.append(el('h3','相关知识 · 不计作先修'));const ul=el('ul');others.forEach(e=>{const li=el('li');li.append(nodeLink(e.source===node.id?e.target:e.source));ul.append(li);});detail.append(ul);}}
    detail.append(el('h3','试着回答'));detail.append(el('p',node.self_check.prompt,'kg-question'));
    const answer=el('details','','kg-answer');answer.append(el('summary','作答后展开核对要点'),el('p',node.self_check.answer));
    if(node.pitfalls?.length){answer.append(el('h4','常见误区'));const ul=el('ul');node.pitfalls.forEach(p=>{const li=el('li');li.append(el('strong',`误：${p.claim}`),el('span',` 纠：${p.correction}`));ul.append(li);});answer.append(ul);}
    detail.append(answer);
    if(node.level==='topic')detail.append(tutorBox(node));
    const contrasts=graph.contrasts.filter(c=>c.options.includes(node.id));
    if(contrasts.length){detail.append(el('h3','选型对照 · 不点名先判断'));contrasts.forEach(c=>detail.append(contrastBlock(c)));}
    if(node.level==='card'){
      const children=graph.resource_links.filter(l=>l.target===node.id).map(l=>l.source);
      if(children.length)detail.append(button(`进入细知识点（${children.length}）`,()=>{state.level='topic';state.card=node.id;state.query='';state.pillar='';state.session='';state.group='';state.selected='';search.value='';pillar.value='';sessions.value='';history.replaceState(null,'',location.pathname);render();},'kg-primary'));
    }else{detail.append(el('h3','对应概览卡'));node.cards.forEach(id=>detail.append(nodeLink(id)));}
    detail.append(el('h3','阅读与动手验证'));
    const resources=el('ul');node.resources.forEach(r=>{const li=el('li'),a=el('a',`${r.kind} · ${r.title}`);a.href=new URL(r.url,siteBase).href;li.append(a);resources.append(li);});detail.append(resources);
    detail.append(el('h3','课程位置'));
    const schedule=node.session_ids.map(id=>graph.sessions.find(s=>s.id===id));detail.append(el('p',schedule.length?schedule.map(s=>`${s.date.slice(5)} ${s.title}${s.kind==='project'?'（综合应用）':''}`).join('；'):'未映射到实际课次，作为可选拓展。'));
    detail.append(el('p','课次关联是补充阅读建议，不代表必读清单。','kg-hint'));
    const blueprint=el('details');blueprint.append(el('summary',`补充蓝图 · ${graph.blueprint.status==='approved'?'已批准':'提案'}（${node.blueprint_refs.length} 讲关联）`));node.blueprint_refs.forEach(id=>{const l=graph.blueprint.lectures.find(l=>l.id===id);blueprint.append(el('p',`${id} ${l.title}`));});detail.append(blueprint);
    detail.append(el('p',`内容状态：${node.status==='ai-reviewed'?'已做 AI 审核，未等同教师批准':node.status==='stable'?'已记录人工审核':'待审核'}；新增自测及课次映射待教师复核。`,'kg-hint'));
    const share=button('复制此节点链接',async()=>{const url=new URL(location.href);url.hash=`node=${encodeURIComponent(node.id)}`;try{await navigator.clipboard.writeText(url.href);status.textContent='节点链接已复制。';}catch{const field=el('input');field.value=url.href;field.readOnly=true;field.setAttribute('aria-label','节点分享链接');detail.append(field);field.focus();field.select();status.textContent='请复制已选中的节点链接。';}});detail.append(share);
  }
  function tutorBox(node){
    // 先写作答再复制：AI 只在学生有具体尝试后介入，避免直接问答案。
    const box=el('div','','kg-tutor');box.append(el('h3','带去 Pi 复习'));
    const area=el('textarea');area.rows=3;area.placeholder='先在这里写下你的答案或卡住的步骤';area.setAttribute('aria-label','我的作答');
    const copy=button('复制 /review 指令',async()=>{
      const text=`/review ${node.title}（${node.id}）\n题目：${node.self_check.prompt}\n我的答案：${area.value.trim()}`;
      try{await navigator.clipboard.writeText(text);status.textContent='已复制，粘贴到 Pi 或 OpenCode 中发送。';}catch{box.querySelector('.kg-copy-fallback')?.remove();const field=el('textarea','','kg-copy-fallback');field.rows=4;field.readOnly=true;field.value=text;field.setAttribute('aria-label','可复制的 /review 指令');box.append(field);field.focus();field.select();status.textContent='请手动复制下方文本框中的指令。';}
    });
    copy.disabled=true;area.addEventListener('input',()=>{copy.disabled=!area.value.trim();});
    box.append(area,copy,el('p','先写作答，按钮才可用；粘贴到 Pi 或 OpenCode 后，助教会从你的作答定位第一处错因，再给一道变式。','kg-hint'));return box;
  }
  function contrastBlock(c){
    const box=el('div','','kg-contrast');box.append(el('p',c.prompt,'kg-question'));
    box.append(el('p','选项：'+c.options.map(id=>byId.get(id).title).join(' / '),'kg-hint'));
    const d=el('details','','kg-answer');d.append(el('summary','先自己选，再展开'),el('p',`答：${byId.get(c.answer).title}。${c.why}`),el('p',`边界：${c.boundary}`));box.append(d);return box;
  }
  function renderSheet(){
    // 复习单：留白页只给题与空行，参考页另给要点与误区；按组内先修顺序排列。
    const sheet=el('section','','kg-sheet');sheet.setAttribute('aria-label','复习单');
    const groups=graph.groups.filter(g=>(!state.group||g.id===state.group)&&graph.nodes.some(n=>n.group===g.id));
    const bar=el('div','','kg-sheet-tools');
    const pageButton=button(state.reference?'切换到留白页':'切换到参考页',()=>{state.reference=!state.reference;render();root.querySelector('.kg-sheet-tools button')?.focus();});
    bar.append(pageButton,button('打印',()=>window.print()),button('返回地图',()=>{state.sheet=false;state.reference=false;if(state.level==='card'){state.group='';group.value='';}render();sheetButton.focus();}));sheet.append(bar);
    sheet.append(el('h2',state.reference?'复习单 · 参考页':'复习单 · 留白页'));
    sheet.append(el('p',state.reference?'先完成留白页再对照。要点与误区为待审核的补充材料，不代表考试范围；整理进开卷资料前请用自己的话改写。':'每个知识点先不看资料作答，再用自己的话写一句要点、一个容易错的地方。','kg-hint'));
    for(const g of groups){
      const nodes=reviewOrder(graph.nodes.filter(n=>n.group===g.id),graph.edges,graph.sessions);
      sheet.append(el('h3',g.title));
      nodes.forEach((n,i)=>{
        const item=el('div','','kg-sheet-item');item.append(el('h4',`${i+1}. ${n.title}（${n.english}）`));
        const outside=graph.edges.filter(e=>e.type==='prerequisite'&&e.target===n.id&&byId.get(e.source).group!==g.id).map(e=>byId.get(e.source).title);
        if(outside.length)item.append(el('p',`跨主题先修：${outside.join('、')}`,'kg-hint'));
        item.append(el('p',`自测：${n.self_check.prompt}`));
        if(state.reference){item.append(el('p',`要点：${n.summary}`),el('p',`核对：${n.self_check.answer}`));(n.pitfalls||[]).forEach(p=>item.append(el('p',`误区：${p.claim} —— ${p.correction}`)));}
        else ['我的作答：','用自己的话写要点：','我容易错的地方：'].forEach(s=>item.append(el('p',s,'kg-blank')));
        sheet.append(item);
      });
      const cs=graph.contrasts.filter(c=>c.group===g.id);
      if(cs.length){sheet.append(el('h4','选型对照'));cs.forEach(c=>{const item=el('div','','kg-sheet-item');item.append(el('p',`${c.prompt}（选项：${c.options.map(id=>byId.get(id).title).join(' / ')}）`));item.append(state.reference?el('p',`答：${byId.get(c.answer).title}。${c.why} 边界：${c.boundary}`):el('p','我的选择与理由：','kg-blank'));sheet.append(item);});}
    }
    if(!state.group){
      const covered=new Set(graph.nodes.filter(n=>n.level==='topic').flatMap(n=>n.session_ids));
      const rest=graph.sessions.filter(s=>s.kind==='teaching'&&!covered.has(s.id)&&s.cards.length);
      if(rest.length){sheet.append(el('h3','其余课次 · 概览卡自测'));sheet.append(el('p','这些课次尚未细化为知识点，先用概览卡自测检查；不代表考试范围。','kg-hint'));
        rest.forEach(s=>{sheet.append(el('h4',`${s.date.slice(5)} ${s.title}`));s.cards.forEach(id=>{const n=byId.get(id);const item=el('div','','kg-sheet-item');item.append(el('p',`${n.title}：${n.self_check.prompt}`));item.append(state.reference?el('p',`核对：${n.self_check.answer}`):el('p','我的作答：','kg-blank'));sheet.append(item);});});}
    }
    return sheet;
  }
  function render(){
    root.classList.toggle('kg-sheet-mode',state.sheet);sheetButton.setAttribute('aria-pressed',String(state.sheet));
    root.querySelector('.kg-sheet')?.remove();
    if(state.sheet){root.append(renderSheet());status.textContent=`复习单：${state.group?graph.groups.find(g=>g.id===state.group).title:'全部主题'}。可用“重点主题”筛选只打印一个主题。`;group.hidden=false;return;}
    levelSelect.value=state.level;group.value=state.group;group.hidden=state.level!=='topic';
    const visible=selectNodes(graph,state);visibleIds=new Set(visible.map(n=>n.id));
    if(state.selected&&!visibleIds.has(state.selected))state.selected='';
    if(!state.selected && location.hash)history.replaceState(null,'',location.pathname+location.search);
    const countHidden=state.selected?[...neighborhood(state.selected,graph.edges,state.all,state.related)].filter(id=>!visibleIds.has(id)).length:0;
    status.textContent=`显示 ${visible.length} 个${state.level==='card'?'卡片':'知识点'}${state.card?` · 《${byId.get(state.card).title}》的细知识点`:''}${countHidden?`；${countHidden} 个关联节点不在筛选结果内，已补充到地图。`:''}${visible.length?'':'。没有匹配结果，请调整或清除筛选。'}`;
    list.replaceChildren();visible.forEach(node=>{const b=button(node.title,()=>choose(node.id,true),'kg-list-item');b.setAttribute('aria-pressed',String(node.id===state.selected));const sub=el('small',node.level==='topic'?node.english:node.kind==='anchor'?'来源概览':'语义概念');b.append(sub);list.append(b);});
    const context=state.selected?neighborhood(state.selected,graph.edges,state.all,state.related):new Set();
    const mapNodes=state.selected?graph.nodes.filter(n=>n.level===state.level&&context.has(n.id)):visible;
    if(state.selected)status.textContent+=' 地图聚焦选中节点及其联系。';
    visibleIds=new Set(mapNodes.map(n=>n.id));
    draw(mapNodes);renderDetail();
  }
  function restoreHash(){if(state.sheet){state.sheet=false;state.reference=false;}const params=new URLSearchParams(location.hash.slice(1));const id=params.get('node');if(id&&byId.has(id))choose(id,true);else{state.selected='';render();if(id)status.textContent+=' 分享链接中的节点不存在，请重新选择。';}}
  window.addEventListener('hashchange',restoreHash);
  restoreHash();
}
