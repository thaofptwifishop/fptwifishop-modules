(function(){
var DEF='__MAC_DINH__';
var store=new WeakMap();
function norm(s){return (s||'').toLowerCase().normalize('NFD').replace(/[̀-ͯ]/g,'').replace(/đ/g,'d').replace(/\s+/g,' ').trim();}
function each(list,fn){Array.prototype.forEach.call(list,fn);}
function show(root,code){
each(root.querySelectorAll('.tct__tab'),function(b){var on=b.getAttribute('data-code')===code;b.classList.toggle('tct__tab--js-on',on);b.setAttribute('aria-selected',on?'true':'false');});
each(root.querySelectorAll('.tct__panel'),function(p){var on=p.getAttribute('data-code')===code;p.classList.toggle('tct__panel--js-hide',!on);p.classList.toggle('tct__panel--js-show',on);});
each(root.querySelectorAll('.tct__ptitle'),function(t){t.classList.add('tct__ptitle--js-hide');});
each(root.querySelectorAll('.tct__item'),function(i){i.classList.remove('tct__item--js-hide');});
var e=root.querySelector('.tct__empty');if(e){e.classList.remove('tct__empty--js-show');}
}
function search(root,q){
var st=store.get(root);q=norm(q);
if(!q){show(root,st.code);return;}
var total=0;
each(root.querySelectorAll('.tct__tab'),function(b){b.classList.remove('tct__tab--js-on');});
each(root.querySelectorAll('.tct__panel'),function(p){
var n=0;
each(p.querySelectorAll('.tct__item'),function(i){var hit=norm(i.getAttribute('data-value')+' '+i.textContent).indexOf(q)>-1;i.classList.toggle('tct__item--js-hide',!hit);if(hit){n++;}});
p.classList.toggle('tct__panel--js-hide',n===0);p.classList.remove('tct__panel--js-show');total+=n;
});
each(root.querySelectorAll('.tct__ptitle'),function(t){t.classList.remove('tct__ptitle--js-hide');});
var e=root.querySelector('.tct__empty');if(e){e.classList.toggle('tct__empty--js-show',total===0);}
}
function onClick(ev){
var b=ev.target.closest('.tct__tab');if(!b){return;}
var root=ev.currentTarget;var st=store.get(root);
st.code=b.getAttribute('data-code');
var inp=root.querySelector('.tct__input');if(inp){inp.value='';}
show(root,st.code);
}
function onInput(ev){if(ev.target.classList.contains('tct__input')){search(ev.currentTarget,ev.target.value);}}
function init(){
each(document.querySelectorAll('.tct'),function(root){
if(store.has(root)){return;}
var first=root.querySelector('.tct__tab');
var code=root.querySelector('.tct__tab[data-code="'+DEF+'"]')?DEF:(first?first.getAttribute('data-code'):'');
store.set(root,{code:code});
root.addEventListener('click',onClick);
root.addEventListener('input',onInput);
var inp=root.querySelector('.tct__input');
if(inp&&inp.value){search(root,inp.value);}else{show(root,code);}
});
}
function destroy(){
each(document.querySelectorAll('.tct'),function(root){
if(!store.has(root)){return;}
root.removeEventListener('click',onClick);root.removeEventListener('input',onInput);store.delete(root);
each(root.querySelectorAll('[class*="--js-"]'),function(el){
Array.prototype.slice.call(el.classList).forEach(function(c){if(c.indexOf('--js-')>-1){el.classList.remove(c);}});
});
});
}
window.tctChonTinh={init:init,destroy:destroy};
if(document.readyState==='loading'){document.addEventListener('DOMContentLoaded',init);}else{init();}
})();
