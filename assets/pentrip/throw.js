/* 펜 던지기 맛보기. 지도는 앱과 같은 시군구 자료(map.json)이고, 칸이 가까워지면 받는다.
   펜을 당겼다 놓으면 반대쪽으로 날아가고, 버튼은 아무 데나 던진다. 기록은 남기지 않는다. */
(function(){
  var box=document.getElementById('throw');
  if(!box||!window.fetch||!('IntersectionObserver' in window))return;
  var svg=box.querySelector('svg'),map=box.querySelector('.tmap'),pen=box.querySelector('.tpen'),btn=box.querySelector('.tgo'),
      out=box.querySelector('.tout'),name=box.querySelector('.tname'),prov=box.querySelector('.tprov'),
      NS='http://www.w3.org/2000/svg',COLORS=['#FFCBD4','#C6EBD2','#DACBF4','#FFE79E','#FFD3AE'],
      calm=matchMedia('(prefers-reduced-motion:reduce)').matches,data=null,hit=null,busy=false,from=null;
  box.hidden=false;
  var io=new IntersectionObserver(function(e){if(!e.some(function(x){return x.isIntersecting}))return;io.disconnect();load()},{rootMargin:'600px'});
  io.observe(box);
  function load(){
    fetch('/assets/pentrip/map.json').then(function(r){if(!r.ok)throw 0;return r.json()}).then(function(d){
      svg.setAttribute('viewBox','0 0 '+d.w+' '+d.h);
      d.r.forEach(function(r){var p=document.createElementNS(NS,'path');p.setAttribute('d',r[5]);p.setAttribute('fill',COLORS[r[2]]);svg.appendChild(p);r.el=p});
      data=d;btn.disabled=false;
    }).catch(function(){box.hidden=true});
  }
  // 지도 좌표 → 시군구. 바다면 가장 가까운 곳.
  function at(x,y){
    var pt=svg.createSVGPoint();pt.x=x;pt.y=y;
    for(var i=0;i<data.r.length;i++)if(data.r[i].el.isPointInFill(pt))return data.r[i];
    return data.r.reduce(function(a,b){return Math.hypot(a[3]-x,a[4]-y)<=Math.hypot(b[3]-x,b[4]-y)?a:b});
  }
  function rest(){pen.style.transform='';pen.classList.remove('stuck')}
  // 펜의 제자리(끝점)와 지도 위 자리의 거리, 화면 px
  function offset(r){
    var s=svg.getBoundingClientRect(),m=map.getBoundingClientRect(),k=s.width/data.w;
    return {x:s.left-m.left+r[3]*k-m.width/2,y:s.top-m.top+r[4]*k-(m.height-24)};
  }
  function fly(r){
    if(busy)return;busy=true;btn.disabled=true;
    if(hit)hit.classList.remove('hit');
    out.classList.remove('done');
    var a=pen.style.transform||'translate(0px,0px)',o=offset(r),b='translate('+o.x+'px,'+o.y+'px)';
    pen.classList.remove('stuck');
    function land(){
      pen.style.transform=b+' scale(.7)';pen.classList.add('stuck');
      hit=r.el;svg.appendChild(hit);hit.classList.add('hit');
      prov.textContent=r[1];name.textContent=r[0];out.classList.add('done');
      btn.textContent='다시 던지기';btn.disabled=false;busy=false;
    }
    if(calm||!pen.animate){land();return}
    pen.animate([{transform:a},{transform:'translate('+o.x*.55+'px,'+(o.y-60)*.7+'px) scale(1.25) rotate(300deg)',offset:.6},{transform:b+' scale(.7) rotate(360deg)'}],{duration:900,easing:'cubic-bezier(.2,.7,.3,1)'}).onfinish=land;
  }
  btn.addEventListener('click',function(){if(data)fly(data.r[Math.floor(Math.random()*data.r.length)])});
  pen.addEventListener('pointerdown',function(e){
    if(!data||busy)return;e.preventDefault();rest();pen.setPointerCapture(e.pointerId);from={x:e.clientX,y:e.clientY};
  });
  pen.addEventListener('pointermove',function(e){
    if(!from)return;
    var x=e.clientX-from.x,y=Math.max(0,e.clientY-from.y),n=Math.hypot(x,y),k=n>80?80/n:1;
    pen.style.transform='translate('+x*k+'px,'+y*k+'px)';
  });
  pen.addEventListener('pointerup',function(e){
    if(!from)return;
    var x=e.clientX-from.x,y=e.clientY-from.y,n=Math.hypot(x,y);from=null;
    if(n<16||y<=0){rest();return}
    var p=Math.min(n,80)/80,m=map.getBoundingClientRect(),s=svg.getBoundingClientRect(),k=data.w/s.width,reach=(m.height-24)*1.02*p;
    // 당긴 반대쪽으로, 당긴 만큼 멀리
    fly(at((m.left+m.width/2-x/n*reach-s.left)*k,(m.top+m.height-24-y/n*reach-s.top)*k));
  });
  pen.addEventListener('pointercancel',function(){from=null;rest()});
})();
