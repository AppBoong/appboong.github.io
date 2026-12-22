// 앱 페이지의 맛보기 문제 (2026-12-23). 고르면 해설과 앱으로 가는 버튼을 보여 준다.
(function(){
  var box=document.getElementById('qbox');if(!box)return;
  var why=box.querySelector('.why'),t=why.querySelector('strong'),next=box.querySelector('.qnext'),right=box.querySelector('.opt[data-ok]');
  box.querySelector('.nojs-answer').hidden=true;next.hidden=true;
  box.querySelectorAll('.opt').forEach(function(b){
    b.addEventListener('click',function(){
      box.querySelectorAll('.opt').forEach(function(o){o.classList.remove('right','wrong')});
      var ok=b===right;
      right.classList.add('right');if(!ok)b.classList.add('wrong');
      why.className='why '+(ok?'ok':'no');
      t.textContent=ok?'정답이에요':'아쉬워요. 정답은 '+right.querySelector('b').textContent+'예요';
      why.hidden=false;next.hidden=false;
    });
  });
})();
