/* iv2 checklist: turn CSS squares into real checkboxes (Kim 2026-12-14). Idempotent, no-op if already done. */
(function(){
  function enhance(root){
    (root||document).querySelectorAll('.iv2-check li').forEach(function(li){
      if(li.querySelector('input.iv2-real-chk')) return;
      if(li.querySelector('input[type="checkbox"]')) return;
      var text=li.textContent.trim();
      if(!text) return;
      var id='iv2chk-'+Math.random().toString(36).slice(2,9);
      var label=document.createElement('label');
      label.className='iv2-check-label'; label.setAttribute('for',id);
      var input=document.createElement('input');
      input.type='checkbox'; input.className='iv2-real-chk'; input.id=id;
      var span=document.createElement('span');
      span.className='iv2-check-text'; span.textContent=text;
      label.appendChild(input); label.appendChild(span);
      li.textContent=''; li.appendChild(label);
    });
  }
  if(document.readyState==='loading'){ document.addEventListener('DOMContentLoaded',function(){enhance(document);}); }
  else enhance(document);
})();
