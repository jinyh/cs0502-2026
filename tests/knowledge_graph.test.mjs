import test from 'node:test';
import assert from 'node:assert/strict';
import {readFileSync} from 'node:fs';
import {ancestors, selectNodes, neighborhood, layout, reviewOrder} from '../website/src/assets/javascripts/graph-model.mjs';
const graph=JSON.parse(readFileSync(process.env.COURSE_GRAPH_TEST_DATA || new URL('../website/src/assets/data/course-graph.json',import.meta.url),'utf8'));
test('搜索支持中文、英文、别名及组合过滤',()=>{
  assert.equal(selectNodes(graph,{level:'topic',query:'BFS'})[0].id,'topic:bfs');
  assert.equal(selectNodes(graph,{level:'topic',query:'Breadth-first'})[0].id,'topic:bfs');
  assert.equal(selectNodes(graph,{level:'topic',query:'队列',session:'session:2026-10-12'}).length,0);
  assert.equal(selectNodes(graph,{query:'不存在的词'}).length,0);
  assert.equal(selectNodes(graph,{pillar:'系统思维'}).some(n=>n.id==='operating-systems'),true);
});
test('必要路径与建议路径分离，跨层资源不作为先修',()=>{
  assert(ancestors('topic:bfs',graph.edges,false).has('topic:queue'));
  assert(!ancestors('topic:bfs',graph.edges).has('stack-queue'));
  assert(!ancestors('topic:dijkstra',graph.edges,false).has('topic:heap'));
  assert(ancestors('topic:dijkstra',graph.edges).has('topic:heap'));
  assert(!neighborhood('topic:bfs',graph.edges,false,false).has('topic:dfs'));
  assert(neighborhood('topic:bfs',graph.edges,false,true).has('topic:dfs'));
});
test('资源卡可展开对应细知识点，节点排列确定且无重叠',()=>{
  const detail=selectNodes(graph,{level:'topic',card:'06-graph-exploration'});
  assert(detail.some(n=>n.id==='topic:bfs'));
  assert(!detail.some(n=>n.id==='topic:tm-flip'));
  for(const level of ['card','topic']){
    const nodes=selectNodes(graph,{level}), result=layout(nodes,graph.edges,graph.groups);
    assert.deepEqual(result,layout(nodes,graph.edges,graph.groups));
    assert.equal(new Set([...result.positions.values()].map(p=>`${p.x},${p.y}`)).size,nodes.length);
    for(const e of graph.edges.filter(e=>e.type==='prerequisite')){
      const a=result.positions.get(e.source),b=result.positions.get(e.target);
      if(a&&b)assert(a.y<b.y);
    }
  }
});
test('只读界面不依赖个人掌握记录；循环输入会被布局拒绝',()=>{
  const nodes=[{id:'a',level:'card',pillars:['计算思维']},{id:'b',level:'card',pillars:['计算思维']}];
  assert.throws(()=>layout(nodes,[{source:'a',target:'b',type:'prerequisite'},{source:'b',target:'a',type:'prerequisite'}]),/循环/);
  assert.equal(ancestors('missing',graph.edges).size,0);
});
test('复习单按组内先修排序，先修总在后续之前且结果确定',()=>{
  for(const g of graph.groups){
    const nodes=graph.nodes.filter(n=>n.group===g.id);if(!nodes.length)continue;
    const order=reviewOrder(nodes,graph.edges,graph.sessions), index=new Map(order.map((n,i)=>[n.id,i]));
    assert.equal(order.length,nodes.length);
    assert.deepEqual(order.map(n=>n.id),reviewOrder([...nodes].reverse(),graph.edges,graph.sessions).map(n=>n.id));
    for(const e of graph.edges.filter(e=>e.type==='prerequisite'&&index.has(e.source)&&index.has(e.target)))assert(index.get(e.source)<index.get(e.target));
  }
  const bfs=reviewOrder(graph.nodes.filter(n=>n.group==='graphs'),graph.edges,graph.sessions).map(n=>n.id);
  assert(bfs.indexOf('topic:graph-representation')<bfs.indexOf('topic:bfs'));
});
