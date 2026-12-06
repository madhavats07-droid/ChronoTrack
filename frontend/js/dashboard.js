document.write('<script src="js/common.js"><\/script>');
window.addEventListener('DOMContentLoaded', async()=>{
 const d=new Date(); document.getElementById('today').textContent=d.toLocaleDateString(undefined,{weekday:'long',year:'numeric',month:'long',day:'numeric'});
 try{
  const s=await api('/analytics');
  document.getElementById('stats').innerHTML=`<div class="stat"><strong>${s.total_tasks}</strong><span>Total tasks</span></div><div class="stat"><strong>${s.pending_tasks}</strong><span>Pending tasks</span></div><div class="stat"><strong>${s.tracked_hours}h</strong><span>Time tracked</span></div>`;
  const tasks=await api('/tasks'); const pending=tasks.filter(t=>t.completed!=='1').slice(0,5);
  document.getElementById('task-preview').innerHTML=pending.length?pending.map(t=>`<div class="task"><div><b>${esc(t.title)}</b><p>${esc(t.category)} · ${esc(t.due_date||'No due date')}</p></div><span class="pill">${esc(t.priority)}</span></div>`).join(''):empty('No pending tasks. Add one from the Tasks page.');
 }catch(e){document.getElementById('stats').innerHTML=empty(e.message);}
});
