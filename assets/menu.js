/* 좁은 화면: 숨은 nav를 여는 메뉴 버튼. 스크립트가 없으면 예전처럼 nav 없이 보인다. */
(function(){
  var bar=document.querySelector('.bar'),nav=bar&&bar.querySelector('nav');
  if(!nav)return;
  var ko=document.documentElement.lang==='ko',crumb=bar.querySelector('.crumb');
  var b=document.createElement('button');
  b.type='button';b.className='menu';nav.id=nav.id||'site-menu';
  b.setAttribute('aria-label',ko?'메뉴':'Menu');b.setAttribute('aria-controls',nav.id);
  b.innerHTML='<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.75" stroke-linecap="round" aria-hidden="true"><path d="M4 8h16M4 16h16"/></svg>';
  if(crumb){var c=crumb.cloneNode(true);c.className='in-menu';nav.appendChild(c)}
  bar.insertBefore(b,nav);
  function set(o){bar.classList.toggle('open',o);b.setAttribute('aria-expanded',String(o))}
  function fit(){
    var open=bar.classList.contains('open');bar.classList.remove('fold','open');
    var hidden=getComputedStyle(nav).display==='none';
    bar.classList.toggle('fold',hidden);set(hidden&&open);
  }
  b.addEventListener('click',function(){set(!bar.classList.contains('open'))});
  nav.addEventListener('click',function(e){if(e.target.closest('a'))set(false)});
  document.addEventListener('click',function(e){if(!bar.contains(e.target))set(false)});
  document.addEventListener('keydown',function(e){if(e.key==='Escape'&&bar.classList.contains('open')){set(false);b.focus()}});
  addEventListener('resize',fit);fit();
})();
