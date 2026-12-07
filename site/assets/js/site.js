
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
// sticky sidebar boxes for short layouts (homepage / recipes index): CSS sticky on
// the whole sidebar has no room to move when the list column is about as tall as
// the sidebar, so pin the calculator (and the shopping-list box below it) to the
// viewport while the layout is in view (desktop only). Each pinned box gets a
// same-height placeholder so the other boxes never jump. A pinned box switches
// to absolute (frozen, so boxes never cover each other) once the layout bottom
// reaches it, and scrolls away with the page after that.
function stickySidebars(){
  document.querySelectorAll('.layout').forEach(function(layout){
    var sb=layout.querySelector('.sidebar');
    if(!sb) return;
    var calc=sb.querySelector('.calc-box');
    var shop=sb.querySelector('.side-box:not(.calc-box)');
    if(!calc||!shop) return;
    function resetEl(el, phClass){
      el.style.position=''; el.style.top=''; el.style.left=''; el.style.width='';
      var ph=sb.querySelector('.'+phClass); if(ph) ph.remove();
      el._pin='';
    }
    function reset(){ resetEl(calc,'calc-ph'); resetEl(shop,'shop-ph'); }
    if(window.innerWidth<=860){ reset(); return; }
    if(layout.offsetHeight - sb.offsetHeight > 300){
      reset(); // long page (recipe article): CSS sticky already works
      return;
    }
    var top=78, gap=20;
    var calcH=calc.offsetHeight, shopH=shop.offsetHeight;
    var lr=layout.getBoundingClientRect();
    var left=(lr.left+lr.width-sb.offsetWidth)+'px', w=sb.offsetWidth+'px';
    function manage(el, phClass, fixedTop, triggerBottom){
      if(lr.top>=70){ resetEl(el, phClass); return; }
      var ph=sb.querySelector('.'+phClass);
      if(!ph){ ph=document.createElement('div'); ph.className=phClass; sb.insertBefore(ph,el); }
      ph.style.height=el.offsetHeight+'px';
      if(lr.bottom<=triggerBottom){
        if(el._pin!=='absolute'){
          el.style.position='absolute';
          el.style.top=(fixedTop-lr.top)+'px';
          el.style.left='0';
          el.style.width=w;
          el._pin='absolute';
        }
      } else {
        el.style.position='fixed';
        el.style.top=fixedTop+'px';
        el.style.left=left;
        el.style.width=w;
        el._pin='fixed';
      }
    }
    manage(calc, 'calc-ph', top, top+calcH);
    manage(shop, 'shop-ph', top+calcH+gap, top+calcH+gap+shopH);
  });
}
window.addEventListener('scroll',stickySidebars,{passive:true});
window.addEventListener('resize',function(){document.querySelectorAll('.calc-box,.side-box').forEach(function(el){el._pin='';}); stickySidebars();});
stickySidebars();
})();
