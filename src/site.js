(function(){
var d=document,hd=d.getElementById('hd'),mb=d.getElementById('mb'),mn=d.getElementById('mnav');
function onS(){hd.classList.toggle('on',window.scrollY>40||!mn.hidden)}
onS();addEventListener('scroll',onS,{passive:true});
function menu(o){mn.hidden=!o;mb.setAttribute('aria-expanded',o?'true':'false');mb.setAttribute('aria-label',o?'Fechar menu':'Abrir menu');onS()}
mb.addEventListener('click',function(){menu(mn.hidden)});
mn.addEventListener('click',function(e){if(e.target.closest('a'))menu(false)});
d.addEventListener('keydown',function(e){if(e.key==='Escape'&&!mn.hidden){menu(false);mb.focus()}});
function onMQ(q,f){var m=matchMedia(q);if(m.addEventListener)m.addEventListener('change',f);else if(m.addListener)m.addListener(f);return m}
onMQ('(min-width:1100px)',function(e){if(e.matches)menu(false)});
addEventListener('load',function(){setTimeout(function(){d.documentElement.classList.add('sm')},800)});
try{d.getElementById('yr').textContent=new Date().getFullYear()}catch(e){}

/* serviços: no computador, a foto acompanha o item ativo */
var list=d.getElementById('svclist'),vis=d.getElementById('svcvis'),items=[].slice.call(list.children),imgs={},built=false;
function build(){
if(built)return;built=true;
items.forEach(function(el){var n=el.dataset.img;if(!n||imgs[n])return;
var i=new Image();i.alt='';i.decoding='async';i.dataset.src='img/'+n+'-960.webp';if(!Object.keys(imgs).length)i.src=i.dataset.src;i.style.objectPosition=el.dataset.pos||'50% 50%';vis.appendChild(i);imgs[n]=i});
list.classList.add('js');setA(0);
if('IntersectionObserver' in window){var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting)setA(items.indexOf(e.target))})},{rootMargin:'-45% 0px -45% 0px'});items.forEach(function(el){io.observe(el)})}
}
function setA(k){items.forEach(function(el,j){el.classList.toggle('on',j===k)});
var n=items[k].dataset.img;if(!n)return;
var im=imgs[n];if(im&&!im.src)im.src=im.dataset.src;
var nx=items[k+1]&&imgs[items[k+1].dataset.img];if(nx&&!nx.src)nx.src=nx.dataset.src;
for(var key in imgs)imgs[key].classList.toggle('on',key===n)}
var mq=onMQ('(min-width:960px)',function(e){if(e.matches)build()});if(mq.matches)build();

/* botão flutuante some quando já existe um botão de WhatsApp na tela */
var fab=d.getElementById('wafab');
if('IntersectionObserver' in window){var seen={};
var fo=new IntersectionObserver(function(es){es.forEach(function(e){seen[e.target.id]=e.isIntersecting});
var any=false;for(var k in seen)any=any||seen[k];fab.classList.toggle('off',any)},{threshold:.01});
['heroctas','ctbtn'].forEach(function(id){var el=d.getElementById(id);if(el)fo.observe(el)})}

/* animações: só depois que o GSAP carregar; sem ele, tudo fica visível */
addEventListener('DOMContentLoaded',function(){
if(!window.gsap||!window.ScrollTrigger||matchMedia('(prefers-reduced-motion: reduce)').matches)return;
try{
gsap.registerPlugin(ScrollTrigger);
d.documentElement.classList.add('anim');
if(performance.now()<1500)gsap.timeline({defaults:{ease:'power4.out'}})
 .from('.hero h1 .ln span',{yPercent:110,duration:1,stagger:.09})
 .from('.hx',{autoAlpha:0,y:20,duration:.8,stagger:.08},'-=.6');
gsap.utils.toArray('.rv').forEach(function(el){
gsap.to(el,{autoAlpha:1,y:0,duration:.8,ease:'power3.out',scrollTrigger:{trigger:el,start:'top 90%',once:true}})});
setTimeout(function(){ScrollTrigger.refresh()},600);
}catch(e){d.documentElement.classList.remove('anim')}
});
})();
