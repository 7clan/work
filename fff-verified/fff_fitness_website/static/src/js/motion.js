/* FFF cinematic signature, with local assets, keyboard skip and reduced motion. */
(function () {
    "use strict";
    function initialise() {
        const page = document.querySelector(".fff-odoo");
        if (!page || page.dataset.fffMotionReady) return;
        const intro = page.querySelector(".fo-intro");
        const skip = page.querySelector("[data-fff-skip-intro]");
        const replay = page.querySelector("[data-fff-replay-intro]");
        if (!intro || !skip || !replay) return;
        page.dataset.fffMotionReady = "true";
        const reduce = window.matchMedia("(prefers-reduced-motion: reduce)");
        const timeline = page.querySelector(".fo-timeline");
        const introMs = 2150, exitMs = 620;
        let timer = 0, exitTimer = 0, playing = false, closing = false;
        let locked = [], oldScroll = "", oldBodyScroll = "";
        let observer = null, scrollFrame = 0;

        function updateJourney() {
            if (!timeline) return;
            const all = timeline.querySelectorAll(".fo-step");
            const shown = timeline.querySelectorAll(".fo-step:not(.fo-motion-pending)");
            timeline.style.setProperty("--fo-journey", String(shown.length / (all.length || 1)));
        }

        function startReveals() {
            if (observer) observer.disconnect();
            page.querySelectorAll(".fo-motion-pending,.fo-motion-shown").forEach(el => el.classList.remove("fo-motion-pending","fo-motion-shown"));
            if (reduce.matches || !("IntersectionObserver" in window)) return;
            const targets = [...page.querySelectorAll(".fo-reveal,.fo-benefits-grid span")];
            observer = new IntersectionObserver(entries => {
                for (const entry of entries) {
                    if (!entry.isIntersecting) continue;
                    entry.target.classList.remove("fo-motion-pending");
                    entry.target.classList.add("fo-motion-shown");
                    observer.unobserve(entry.target);
                }
                updateJourney();
            }, {threshold: 0.10, rootMargin: "0px 0px -20px 0px"});
            // Existing first-screen content stays visible. Later content moves into view.
            for (const el of targets) {
                const siblings = [...el.parentElement.children].filter(e => targets.includes(e));
                el.style.setProperty("--fo-delay", (Math.max(0,siblings.indexOf(el)) % 4 * 80) + "ms");
                const rect = el.getBoundingClientRect();
                if (rect.top >= window.innerHeight - 35) {
                    el.classList.add("fo-motion-pending");
                    observer.observe(el);
                }
            }
            updateJourney();
        }

        function updateScroll() {
            scrollFrame = 0;
            const y = Math.max(0,window.scrollY - page.offsetTop);
            const total = Math.max(1,page.scrollHeight - window.innerHeight);
            page.style.setProperty("--fo-scroll", String(Math.min(1, y / total)));
        }
        function onScroll() {
            if (!scrollFrame) scrollFrame = requestAnimationFrame(updateScroll);
        }
        function launchHero() {
            page.classList.remove("fo-opening", "fo-hero-enter");
            // Restart CSS choreography after a replay.
            void page.offsetWidth;
            if (!reduce.matches) page.classList.add("fo-hero-enter");
            startReveals();
            onScroll();
        }
        function unlock() {
            locked.forEach(([el,wasInert]) => {el.inert=wasInert;});
            locked = [];
            document.documentElement.style.overflow = oldScroll;
            document.body.style.overflow = oldBodyScroll;
        }
        function finish(focusContent) {
            clearTimeout(timer);
            clearTimeout(exitTimer);
            if (!playing) return;
            intro.hidden = true;
            intro.classList.remove("fo-intro-exiting");
            playing = closing = false;
            unlock();
            page.classList.remove("fo-opening");
            if (focusContent) {
                const brand = page.querySelector(".fo-nav .fo-brand");
                if (brand) brand.focus({preventScroll:true});
            }
        }
        function closeIntro(focusContent=false, immediate=false) {
            if (!playing) return;
            if (closing && !immediate) return;
            clearTimeout(timer);
            closing = true;
            launchHero();
            if (immediate || reduce.matches) {finish(focusContent);return;}
            intro.classList.add("fo-intro-exiting");
            exitTimer=setTimeout(()=>finish(focusContent),exitMs+35);
        }
        function playIntro() {
            if (playing || reduce.matches) return;
            playing = true;
            closing = false;
            window.scrollTo({top:0,behavior:"instant"});
            oldScroll=document.documentElement.style.overflow;
            oldBodyScroll=document.body.style.overflow;
            document.documentElement.style.overflow="hidden";
            document.body.style.overflow="hidden";
            locked=[...page.children].filter(el=>el!==intro).map(el=>[el,el.inert]);
            locked.forEach(([el])=>{el.inert=true;});
            page.classList.remove("fo-hero-enter");
            page.classList.add("fo-opening");
            intro.classList.remove("fo-intro-exiting");
            intro.hidden=false;
            skip.focus({preventScroll:true});
            timer=setTimeout(()=>closeIntro(false),introMs);
        }
        skip.addEventListener("click",()=>closeIntro(true));
        replay.addEventListener("click",playIntro);
        intro.addEventListener("keydown",e=>{
            if(e.key==="Escape"){e.preventDefault();closeIntro(true);}
            if(e.key==="Tab"){e.preventDefault();skip.focus();}
        });
        function handlePreference() {
            if (reduce.matches) {
                if (playing) closeIntro(false,true);
                if (observer) observer.disconnect();
                page.querySelectorAll(".fo-motion-pending,.fo-motion-shown").forEach(el=>el.classList.remove("fo-motion-pending","fo-motion-shown"));
                page.classList.remove("fo-motion-ready","fo-hero-enter","fo-opening");
                replay.hidden=true;
            } else {
                page.classList.add("fo-motion-ready");
                replay.hidden=false;
                launchHero();
            }
        }
        if (reduce.addEventListener) reduce.addEventListener("change",handlePreference);
        window.addEventListener("scroll",onScroll,{passive:true});
        window.addEventListener("resize",onScroll,{passive:true});
        handlePreference();
        // Deep links and reduced-motion users never need to sit through the opening.
        if(!reduce.matches && !window.location.hash) playIntro();
    }
    if(document.readyState==="loading") document.addEventListener("DOMContentLoaded",initialise,{once:true});
    else initialise();
})();

(function(){
 function setup(){
 const root=document.querySelector('.fff-odoo');
 if(!root)return;
 const controls=root.querySelector('.scene-controls'),pins=root.querySelector('.pins');
 if(!controls||!pins||controls.dataset.active)return;
 controls.dataset.active='1';
 const photo=root.querySelector('.fo-hero-image img');
 const sources=[photo,root.querySelector('.fo-kit-image img'),root.querySelector('.fo-recovery-image img')].map(i=>[i.src,i.dataset.fffEnAlt,i.dataset.fffArAlt]);
 const buttons=Array.from(controls.children);
 controls.hidden=false;
 buttons.forEach((b,i)=>b.addEventListener('click',()=>{
 if(b.getAttribute('aria-pressed')==='true')return;
 buttons.forEach(e=>e.setAttribute('aria-pressed',String(e===b)));
 const [src,en,ar]=sources[i];
 photo.src=src;photo.dataset.fffEnAlt=en;photo.dataset.fffArAlt=ar;
 photo.alt=root.lang==='ar'?ar:en;
 photo.parentElement.dataset.slide=b.dataset.scene;
 if(!matchMedia('(prefers-reduced-motion: reduce)').matches)photo.animate([{opacity:.3,scale:'1.045'},{opacity:1,scale:'1'}],{duration:600,easing:'ease-out'});
 }));
 pins.hidden=false;
 function toggle(active){
 for(const b of pins.children)b.setAttribute('aria-expanded',String(b===active&&b.getAttribute('aria-expanded')!=='true'));
 }
 pins.addEventListener('click',e=>toggle(e.target));
 pins.addEventListener('keydown',e=>{if(e.key==='Escape')toggle(null);});
 root.addEventListener('click',e=>{if(!pins.contains(e.target))toggle(null);});
 }
 if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',setup);else setup();
})();

(function(){
 function setup(){
 const root=document.querySelector('.fff-odoo');if(!root)return;
 const reduced=matchMedia('(prefers-reduced-motion: reduce)');
 let frame=0;
 root.addEventListener('click',e=>{
 const link=e.target.closest('a[href^="#"]');if(!link||e.metaKey||e.ctrlKey||e.shiftKey||e.altKey)return;
 const id=link.getAttribute('href').slice(1);
 const target=document.getElementById(id);if(!target)return;
 if(reduced.matches)return;
 e.preventDefault();cancelAnimationFrame(frame);
 const y=window.scrollY, end=Math.max(0,Math.min(document.documentElement.scrollHeight-innerHeight,target.getBoundingClientRect().top+y-16));
 const start=performance.now(), duration=Math.min(1250,550+Math.abs(end-y)*.24);
 link.animate([{transform:'scale(1)'},{transform:'scale(.95)'},{transform:'scale(1)'}],{duration:300});
 function tick(now){
 const t=Math.min(1,(now-start)/duration),ease=t<.5?4*t*t*t:1-Math.pow(-2*t+2,3)/2;
 window.scrollTo(0,y+(end-y)*ease);
 if(t<1)frame=requestAnimationFrame(tick);else{
 try{history.pushState(null,'','#'+id)}catch{}
 target.classList.remove('fo-arrived');void target.offsetWidth;target.classList.add('fo-arrived');
 const heading=target.querySelector('h1,h2')||target;
 if(!heading.hasAttribute('tabindex'))heading.setAttribute('tabindex','-1');
 heading.focus({preventScroll:true});
 }
 }frame=requestAnimationFrame(tick);
 });
 ['wheel','touchstart','keydown'].forEach(name=>window.addEventListener(name,()=>cancelAnimationFrame(frame),{passive:true}));
 }
 if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',setup);else setup();
})();
