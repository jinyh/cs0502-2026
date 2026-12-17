// 纯数据逻辑：路径仅沿同层先修边追溯，不跨资源对应边。
export function ancestors(id, edges, includeSoft = true) {
  const seen = new Set(), pending = [id];
  while (pending.length) {
    const target = pending.pop();
    for (const edge of edges) {
      if (edge.type !== 'prerequisite' || edge.target !== target || (!includeSoft && edge.strength === 'soft')) continue;
      if (edge.source !== id && !seen.has(edge.source)) { seen.add(edge.source); pending.push(edge.source); }
    }
  }
  return seen;
}

export function selectNodes(graph, {level = 'card', query = '', pillar = '', session = '', group = '', card = ''} = {}) {
  const words = query.trim().toLocaleLowerCase().split(/\s+/).filter(Boolean);
  return graph.nodes.filter(node => node.level === level &&
    (!pillar || node.pillars.includes(pillar)) && (!session || node.session_ids.includes(session)) &&
    (!group || node.group === group) && (!card || node.cards?.includes(card)) &&
    words.every(word => [node.title, node.english, ...node.aliases, node.id].join(' ').toLocaleLowerCase().includes(word)));
}

export function neighborhood(id, edges, all = false, related = false) {
  const selected = new Set([id]);
  if (all) ancestors(id, edges).forEach(v => selected.add(v));
  for (const edge of edges) {
    if (edge.type === 'prerequisite' || related) {
      if (edge.source === id) selected.add(edge.target);
      if (edge.target === id) selected.add(edge.source);
    }
  }
  return selected;
}

const DEFAULT_GROUPS = [{id:'structures',title:'数据结构'},{id:'graphs',title:'图与算法'},{id:'turing',title:'图灵机'}];

export function layout(nodes, edges, groups = DEFAULT_GROUPS) {
  const byId = new Map(nodes.map(n => [n.id, n]));
  const ranks = new Map(), visiting = new Set();
  function rank(id) {
    if (ranks.has(id)) return ranks.get(id);
    if (visiting.has(id)) throw new Error('先修关系存在循环');
    visiting.add(id);
    const previous = edges.filter(e => e.type === 'prerequisite' && e.target === id && byId.has(e.source));
    const value = previous.length ? 1 + Math.max(...previous.map(e => rank(e.source))) : 0;
    visiting.delete(id); ranks.set(id, value); return value;
  }
  nodes.forEach(n => rank(n.id));
  const pillars = ['计算思维', '系统思维', '数据思维', '智能思维'];
  const isTopics = nodes.length && nodes[0].level === 'topic';
  const candidates = isTopics ? groups.map(g => g.id) : pillars;
  let columns = candidates.filter(c => nodes.some(n => isTopics ? n.group === c : (n.pillars[0] === c || (c === '计算思维' && n.pillars[0] === '课程入口'))));
  if (!columns.length) columns = candidates;
  const buckets = new Map();
  for (const node of nodes) {
    const column = isTopics ? columns.indexOf(node.group) : Math.max(0, columns.indexOf(node.pillars[0]));
    const r = ranks.get(node.id), key = `${r}:${column}`;
    if (!buckets.has(key)) buckets.set(key, []);
    buckets.get(key).push(node);
  }
  const positions = new Map();
  let top = 50;
  for (let r = 0; r <= Math.max(0, ...ranks.values()); r++) {
    let height = 1;
    columns.forEach((_, col) => {
      const row = (buckets.get(`${r}:${col}`) || []).sort((a,b) => a.id.localeCompare(b.id));
      height = Math.max(height, row.length);
      row.forEach((n,i) => positions.set(n.id, {x: col * 250 + 12, y: top + i * 78, rank: r}));
    });
    top += height * 78 + 24;
  }
  return {positions, width: columns.length * 250, height: top + 15, columns: isTopics ? columns.map(c => groups.find(g => g.id === c).title) : columns};
}

// 复习单顺序：按授课先后排列，但先修总在后续之前（Kahn 拓扑排序，候选按首次课次、再按 ID 取最小）。
export function reviewOrder(nodes, edges, sessions = []) {
  const ids = new Set(nodes.map(n => n.id)), order = new Map(sessions.map((s, i) => [s.id, i]));
  const first = n => Math.min(Infinity, ...(n.session_ids || []).map(id => order.get(id) ?? Infinity));
  const local = edges.filter(e => e.type === 'prerequisite' && ids.has(e.source) && ids.has(e.target));
  const waiting = new Map(nodes.map(n => [n.id, local.filter(e => e.target === n.id).length]));
  const key = (a, b) => first(a) - first(b) || a.id.localeCompare(b.id);
  const ready = nodes.filter(n => !waiting.get(n.id)), result = [];
  while (ready.length) {
    ready.sort(key);
    const node = ready.shift(); result.push(node);
    for (const e of local.filter(e => e.source === node.id)) {
      waiting.set(e.target, waiting.get(e.target) - 1);
      if (!waiting.get(e.target)) ready.push(nodes.find(n => n.id === e.target));
    }
  }
  if (result.length !== nodes.length) throw new Error('先修关系存在循环');
  return result;
}
