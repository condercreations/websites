<script>
/* Identity Shift: fill the $17 Order Form with the details entered on the AEvent registration form (same browser, within 2 hours). Nothing leaves the browser. */
(function(){
  var d; try{ d=JSON.parse(localStorage.getItem('is_reg')||'null'); }catch(e){}
  if(!d||!d.e||Date.now()-d.t>2*3600*1000) return;
  function setVal(el,v){
    if(!el||!v||el.value) return false;
    var setter=Object.getOwnPropertyDescriptor(HTMLInputElement.prototype,'value').set;
    setter.call(el,v);
    ['input','change','blur'].forEach(function(t){ el.dispatchEvent(new Event(t,{bubbles:true})); });
    return true;
  }
  function find(test){
    var all=document.querySelectorAll('.order-form__input, input');
    for(var i=0;i<all.length;i++){ if(test(all[i])) return all[i]; }
    return null;
  }
  var tries=0, done={};
  var timer=setInterval(function(){
    tries++;
    var name=find(function(i){ return i.type==='text'&&/name/i.test(i.placeholder+' '+i.name+' '+(i.getAttribute('aria-label')||'')); });
    var email=find(function(i){ return i.type==='email'||/e-?mail/i.test(i.placeholder+' '+i.name); });
    var phone=find(function(i){ return i.type==='tel'||/phone/i.test(i.placeholder+' '+i.name); });
    if(name&&!done.n) done.n=setVal(name,d.n)||!!name.value;
    if(email&&!done.e) done.e=setVal(email,d.e)||!!email.value;
    if(phone&&!done.p) done.p=setVal(phone,d.p)||!!phone.value;
    if((done.n&&done.e&&done.p)||tries>60) clearInterval(timer);
  },250);
})();
</script>
