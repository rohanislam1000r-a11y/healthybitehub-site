
(function(){
function calc(){
  var w=parseFloat(document.getElementById('calc-weight').value);
  var unit=document.getElementById('calc-unit').value;
  var goal=document.getElementById('calc-goal').value;
  var out=document.getElementById('calc-result');
  if(!w||w<=0){out.textContent='Please enter your weight.';return;}
  var kg=unit==='lb'?w/2.20462:w;
  var lo=goal==='muscle'?1.6:2.0, hi=goal==='muscle'?2.2:2.4, mid=goal==='muscle'?1.9:2.2;
  var target=Math.round(kg*mid), rlo=Math.round(kg*lo), rhi=Math.round(kg*hi);
  var p3=Math.round(target/3), p4=Math.round(target/4);
  out.innerHTML='<strong>'+target+' g/day</strong> (range '+rlo+'-'+rhi+' g)<br>3 meals: '+p3+' g each &middot; 4 meals: '+p4+' g each';
}
var btn=document.getElementById('calc-btn');
if(btn){btn.addEventListener('click',calc);calc();}
function paginate(list){
  var per=parseInt(list.getAttribute('data-per-page')||'4',10);
  var rows=Array.prototype.slice.call(list.querySelectorAll('.list-row'));
  var nav=list.parentElement.querySelector('.pagination');
  if(!nav||rows.length<=per){if(nav)nav.style.display='none';return;}
  var pages=Math.ceil(rows.length/per), cur=1;
  function show(p){
    cur=Math.max(1,Math.min(pages,p));
    rows.forEach(function(r,i){r.style.display=(i>=(cur-1)*per&&i<cur*per)?'':'none';});
    render();
  }
  function pageBtn(label,p,cls){
    var b=document.createElement('button');b.type='button';b.textContent=label;
    if(cls)b.className=cls;
    if(p)b.addEventListener('click',function(){show(p);window.scrollTo(0,list.getBoundingClientRect().top+window.scrollY-70);});
    else b.disabled=true;
    return b;
  }
  function render(){
    nav.innerHTML='';
    nav.appendChild(pageBtn('Newer',cur>1?cur-1:0));
    var nums=[];
    if(pages<=7){for(var i=1;i<=pages;i++)nums.push(i);}
    else{
      nums.push(1);
      if(cur>3)nums.push('...');
      for(var j=Math.max(2,cur-1);j<=Math.min(pages-1,cur+1);j++)nums.push(j);
      if(cur<pages-2)nums.push('...');
      nums.push(pages);
    }
    nums.forEach(function(n){
      if(n==='...'){var s=document.createElement('span');s.className='pg-ellipsis';s.textContent='...';nav.appendChild(s);}
      else nav.appendChild(pageBtn(String(n),n,n===cur?'pg-active':''));
    });
    nav.appendChild(pageBtn('Older',cur<pages?cur+1:0));
  }
  show(1);
}
document.querySelectorAll('.recipe-list').forEach(paginate);
})();
