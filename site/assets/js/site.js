
(function(){
function calc(){
  var w=parseFloat(document.getElementById('calc-weight').value);
  var goal=document.getElementById('calc-goal').value;
  var out=document.getElementById('calc-result');
  if(!w||w<=0){out.innerHTML='<strong>&mdash; g/day</strong>Enter your weight to see your daily target.';return;}
  var factors={'muscle':1.9,'fit':1.6,'fat':2.0,'health':0.8};
  var target=Math.round(w*(factors[goal]||1.9));
  var p3=Math.round(target/3), p4=Math.round(target/4);
  out.innerHTML='<strong>'+target+' g/day</strong>3 meals: '+p3+' g each &middot; 4 meals: '+p4+' g each';
}
var btn=document.getElementById('calc-btn');
if(btn){btn.addEventListener('click',calc);calc();}
function setupList(list){
  var per=parseInt(list.getAttribute('data-per-page')||'4',10);
  var rows=Array.prototype.slice.call(list.querySelectorAll('.list-row'));
  var col=list.closest('.list-col');
  var nav=col?col.querySelector('.pagination'):null;
  var count=col?col.querySelector('.count'):null;
  var chips=col?col.querySelectorAll('.chip'):null;
  if(!nav||rows.length===0)return;
  var filter='all', pages=1, cur=1;
  function visibleRows(){
    return rows.filter(function(r){return filter==='all'||r.getAttribute('data-cat')===filter;});
  }
  function show(p){
    var vis=visibleRows();
    pages=Math.max(1,Math.ceil(vis.length/per));
    cur=Math.max(1,Math.min(pages,p));
    rows.forEach(function(r){r.style.display='none';});
    vis.forEach(function(r,i){r.style.display=(i>=(cur-1)*per&&i<cur*per)?'':'none';});
    if(count){
      var total=vis.length;
      var from=total===0?0:(cur-1)*per+1;
      var to=Math.min(cur*per,total);
      count.textContent='Showing '+from+'–'+to+' of '+total+' recipes';
    }
    render();
  }
  function scrollToList(){
    window.scrollTo(0,list.getBoundingClientRect().top+window.scrollY-70);
  }
  function render(){
    nav.innerHTML='';
    var prev=document.createElement('button');prev.type='button';prev.className='pg-nav prev';prev.textContent='← Newer Posts';
    if(cur>1){prev.addEventListener('click',function(){show(cur-1);scrollToList();});}else{prev.style.visibility='hidden';}
    nav.appendChild(prev);
    var nums=document.createElement('div');nums.className='pg-nums';
    var ns=[];
    if(pages<=7){for(var i=1;i<=pages;i++)ns.push(i);}
    else{
      ns.push(1);
      if(cur>3)ns.push('...');
      for(var j=Math.max(2,cur-1);j<=Math.min(pages-1,cur+1);j++)ns.push(j);
      if(cur<pages-2)ns.push('...');
      ns.push(pages);
    }
    ns.forEach(function(n){
      if(n==='...'){var s=document.createElement('span');s.className='pg-ellipsis';s.textContent='...';nums.appendChild(s);}
      else{var b=document.createElement('button');b.type='button';b.textContent=String(n);if(n===cur)b.className='pg-active';b.addEventListener('click',function(){show(n);scrollToList();});nums.appendChild(b);}
    });
    nav.appendChild(nums);
    var next=document.createElement('button');next.type='button';next.className='pg-nav next';next.textContent='Older Posts →';
    if(cur<pages){next.addEventListener('click',function(){show(cur+1);scrollToList();});}else{next.style.visibility='hidden';}
    nav.appendChild(next);
  }
  if(chips){Array.prototype.forEach.call(chips,function(ch){ch.addEventListener('click',function(){
    Array.prototype.forEach.call(chips,function(c){c.classList.remove('active');});
    ch.classList.add('active');
    filter=ch.getAttribute('data-filter');
    show(1);
  });});}
  show(1);
}
document.querySelectorAll('.recipe-list').forEach(setupList);
})();
