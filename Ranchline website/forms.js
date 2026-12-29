/* Sends every quote form. Tries Formspree, then FormSubmit; if both fail, offers the same details as a ready-to-send text. */
(function(){
var MAIN='https://formspree.io/f/xaejvpda',BACKUP='https://formsubmit.co/ajax/0a0671d79d38ba35fe89a1b998d96f02';
function post(url,data){var c=window.AbortController?new AbortController():null,t=setTimeout(function(){if(c)c.abort()},12000);
return fetch(url,{method:'POST',headers:{'Content-Type':'application/json',Accept:'application/json'},body:JSON.stringify(data),signal:c?c.signal:undefined}).then(function(r){clearTimeout(t);if(!r.ok)throw new Error(r.status);return r.json().catch(function(){return{}})}).then(function(j){if(String(j.success)==='false')throw new Error('refused')})}
[].forEach.call(document.querySelectorAll('form[data-lead]'),function(f){
var ph=f.querySelector('[name=phone]');function okPhone(){var n=ph.value.replace(/\D/g,'');ph.setCustomValidity(!n||n.length===10||(n.length===11&&n[0]==='1')?'':'Please enter a 10-digit phone number so we can call you.')}
if(ph){ph.addEventListener('input',okPhone);okPhone()}
f.addEventListener('submit',function(e){e.preventDefault();if(f.dataset.busy)return;var b=f.querySelector('[type=submit]'),label=b.textContent,d={},next=f.querySelector('[name=_next]').value;
new FormData(f).forEach(function(v,k){if(!v)return;d[k]=d[k]?d[k]+', '+v:v});if(d._honey){location.href=next;return}
/* No phone number here: Formspree drops mail with one in the subject. */var w=(d.name||'New')+(d.town||d.address?', '+(d.town||d.address):'');d._subject=(f.id==='qf'?'META AD DEAL LEAD: ':'New quote request: ')+w.slice(0,90);f.dataset.busy=1;b.disabled=true;b.textContent='Sending…';var old=f.querySelector('.send-fail');if(old)old.remove();
var a={};Object.keys(d).forEach(function(k){if(['_next','_template','_captcha','_honey'].indexOf(k)<0)a[k]=d[k]});
post(MAIN,a).catch(function(){d._captcha='false';return post(BACKUP,d)}).then(function(){try{sessionStorage.setItem('rl_lead','1')}catch(x){}location.href=next}).catch(function(){
delete f.dataset.busy;b.disabled=false;b.textContent=label;var t='Quote request from '+(d.name||'')+(d.town||d.address?', '+(d.town||d.address):'')+'. I need: '+(d.services||d.need||'')+(d.message?'. '+d.message:'')+'. My number: '+(d.phone||'');
var p=document.createElement('div');p.className='send-fail';p.setAttribute('role','alert');p.style.cssText='border:2px solid #A6420A;padding:1rem;margin-top:.5rem';p.innerHTML='<p style="margin:0 0 .75rem"><b>That didn’t go through.</b> Text it to us instead. Your answers are already filled in.</p>';
var s=document.createElement('a');s.className='btn btn-sun';s.href='sms:+19547039683?&body='+encodeURIComponent(t);s.textContent='Text it to Evan';p.appendChild(s);b.parentNode.appendChild(p);p.scrollIntoView({block:'center'})})})})})();
