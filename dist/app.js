const frenchUI=document.documentElement.lang==='fr';
const menu=document.querySelector('.menu'),nav=document.getElementById('nav');
function closeMenu(){nav?.classList.remove('open');menu?.setAttribute('aria-expanded','false')}
menu?.addEventListener('click',()=>{const open=menu.getAttribute('aria-expanded')!=='true';menu.setAttribute('aria-expanded',String(open));nav.classList.toggle('open',open)});
nav?.querySelectorAll('a').forEach(a=>a.addEventListener('click',closeMenu));
document.addEventListener('keydown',e=>{if(e.key==='Escape')closeMenu()});
document.getElementById('method')?.addEventListener('change',e=>{document.getElementById('phone-field').hidden=e.target.value==='Email'});
document.getElementById('contact-form')?.addEventListener('submit',e=>{e.preventDefault();document.getElementById('form-status').textContent='Submission is not enabled in this design review. No information has been sent.'});
const search=document.getElementById('search'),author=document.getElementById('author-filter'),category=document.getElementById('category-filter');
function filter(){let visible=0;document.querySelectorAll('.article-card').forEach(a=>{const match=(!search.value||a.textContent.toLowerCase().includes(search.value.toLowerCase()))&&(!author.value||a.dataset.author===author.value)&&(!category.value||a.dataset.category===category.value);a.hidden=!match;if(match)visible++});document.getElementById('results-count').textContent=`${visible} article${visible===1?'':'s'}`}
if(search){[search,author,category].forEach(el=>el.addEventListener('input',filter));filter()}

const heroVideo=document.getElementById('hero-video'),heroMotion=document.getElementById('hero-motion');
if(heroVideo&&heroMotion){
 const reducedMotion=window.matchMedia('(prefers-reduced-motion: reduce)');
 function updateVideoControl(){heroMotion.textContent=heroVideo.paused?(frenchUI?'Lire la vidéo':'Play video'):(frenchUI?'Mettre la vidéo en pause':'Pause video');heroMotion.setAttribute('aria-label',heroVideo.paused?(frenchUI?'Lire la vidéo de fond':'Play background video'):(frenchUI?'Mettre la vidéo de fond en pause':'Pause background video'))}
 heroVideo.muted=true;
 heroVideo.addEventListener('play',updateVideoControl);heroVideo.addEventListener('pause',updateVideoControl);
 heroVideo.addEventListener('error',()=>{heroVideo.style.visibility='hidden';heroMotion.hidden=true});
 heroMotion.addEventListener('click',()=>{if(heroVideo.paused)heroVideo.play().catch(updateVideoControl);else heroVideo.pause()});
 if(reducedMotion.matches){heroVideo.autoplay=false;heroVideo.pause()}else{heroVideo.play().catch(updateVideoControl)}
 reducedMotion.addEventListener('change',e=>{if(e.matches)heroVideo.pause()});updateVideoControl();
}
