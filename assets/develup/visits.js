// 방문 집계 (GoatCounter). 쿠키와 기기 저장소를 쓰지 않는다. CODE가 비어 있으면 아무것도 보내지 않는다.
// 세는 것 세 가지: 페이지 방문, 문제마다 처음 고른 답 1번, App Store 단추 누름. 고른 답이 무엇인지는 보내지 않는다.
// 처리방침: /develup/privacy.html 18항
(function(){
  var CODE='';
  if(!CODE||location.hostname!=='appboong.github.io'||navigator.webdriver)return;
  if(navigator.doNotTrack==='1'||navigator.globalPrivacyControl)return;
  var page=location.pathname.replace(/index\.html$/,'');
  var m=/[?&]from=([a-z0-9-]{1,40})(?:&|$)/.exec(location.search),from=m?m[1].replace(/-\d{4}-\d{2}-\d{2}$/,''):'';
  function send(path,title,event){
    var q={p:path,t:title,r:from||(event?'':document.referrer),s:screen.width,rnd:Math.random().toString(36).slice(2,7)};
    if(event)q.e='true';
    var url='https://'+CODE+'.goatcounter.com/count?'+Object.keys(q).filter(function(k){return q[k]!==''}).map(function(k){return k+'='+encodeURIComponent(q[k])}).join('&');
    if(!navigator.sendBeacon||!navigator.sendBeacon(url))new Image().src=url;
  }
  send(page,document.title,false);
  var done=[];
  document.addEventListener('click',function(e){
    var t=e.target.closest&&e.target.closest('.opt,a[href*="apps.apple.com/"]');
    if(!t)return;
    if(t.tagName==='A'){
      var id=/\/id(\d+)/.exec(t.href);
      if(id)send('appstore '+page+' id'+id[1],'App Store 단추',true);
      return;
    }
    var box=t.parentNode;
    if(done.indexOf(box)>=0)return;
    done.push(box);
    send('quiz '+page,'문제 풀기',true);
  },true);
})();
