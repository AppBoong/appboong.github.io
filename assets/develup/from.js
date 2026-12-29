// 채널별 다운로드 세기 (2026-12-16).
// 페이지 주소의 ?from=<캠페인>(예: youtube-shorts-2026-12-16)을 App Store 링크의 ct로 옮긴다.
// ct에서는 끝의 날짜를 뗀다(youtube-shorts). App Store Connect는 첫 다운로드가 5명 이상인 ct만 보여 줘서, 날짜별로 나누면 숫자가 안 나온다 (2026-12-25).
// App Store Connect가 ct별로 페이지 조회와 다운로드를 센다. from이 없으면 script 태그의 data-ct(기본 web-ko)를 쓴다.
// 사이트 안 링크(자세히 보기, 앱 페이지, 메인)에도 from을 이어 붙여, 앱 페이지를 거쳐 받아도 같은 캠페인으로 센다.
(function(){
  var PT='121575173';
  var me=document.currentScript, dflt=(me&&me.getAttribute('data-ct'))||'web-ko';
  var m=/[?&]from=([a-z0-9-]{1,40})(?:&|$)/.exec(location.search), from=m&&m[1];
  var ct=from&&from.replace(/-\d{4}-\d{2}-\d{2}$/,'');
  function each(sel,fn){Array.prototype.forEach.call(document.querySelectorAll(sel),fn)}
  each('a[href*="apps.apple.com/"]',function(a){
    var u;try{u=new URL(a.href)}catch(e){return}
    if(!/\/id\d+/.test(u.pathname))return;
    u.searchParams.set('pt',PT);
    u.searchParams.set('ct',ct||u.searchParams.get('ct')||dflt);
    u.searchParams.set('mt','8');
    a.href=u.toString();
  });
  if(from)each('a[href^="/"]',function(a){
    var u;try{u=new URL(a.href)}catch(e){return}
    if(!/^\/($|(develup|pentrip|parkshot|underpocket|cambinet)\/)/.test(u.pathname)||/^\/develup\/en\/|\/(privacy|terms|support)\.html$|^\/pentrip\/c\//.test(u.pathname)||u.searchParams.has('from'))return;
    u.searchParams.set('from',from);
    a.href=u.pathname+u.search+u.hash;
  });
})();
