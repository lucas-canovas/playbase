

(function () {
  'use strict';

  
  const prefersReduced = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  if (prefersReduced) {
    
    document.querySelectorAll('.anim-fade-up, .anim-fade-in, .stagger > *')
      .forEach(el => el.classList.add('is-visible'));
    return;
  }

  
  if (!('IntersectionObserver' in window)) {
    document.querySelectorAll('.anim-fade-up, .anim-fade-in, .stagger > *')
      .forEach(el => el.classList.add('is-visible'));
    return;
  }

  
  const soloObserver = new IntersectionObserver(
    (entries) => {
      entries.forEach(entry => {
        if (entry.isIntersecting) {
          entry.target.classList.add('is-visible');
          soloObserver.unobserve(entry.target); 
        }
      });
    },
    { threshold: 0.1, rootMargin: '0px 0px -40px 0px' }
  );

  
  const staggerObserver = new IntersectionObserver(
    (entries) => {
      entries.forEach(entry => {
        if (!entry.isIntersecting) return;

        const children = Array.from(entry.target.children);

        
        
        const rect = entry.target.getBoundingClientRect();
        const viewH = window.innerHeight;

        let delayIndex = 0;
        children.forEach(child => {
          if (child.classList.contains('is-visible')) return;

          const childRect = child.getBoundingClientRect();
          const isInView  = childRect.top < viewH && childRect.bottom > 0;

          
          
          if (isInView) {
            const delay = delayIndex * 60; 
            setTimeout(() => child.classList.add('is-visible'), delay);
            delayIndex++;
          }
        });

        staggerObserver.unobserve(entry.target);

        
        children.forEach(child => {
          if (!child.classList.contains('is-visible')) {
            soloObserver.observe(child);
          }
        });
      });
    },
    { threshold: 0, rootMargin: '0px 0px -20px 0px' }
  );

  
  function init() {
    
    document.querySelectorAll('.anim-fade-up, .anim-fade-in').forEach(el => {
      
      if (!el.closest('.stagger')) {
        soloObserver.observe(el);
      }
    });

    
    document.querySelectorAll('.stagger').forEach(container => {
      staggerObserver.observe(container);
    });
  }

  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', init);
  } else {
    init();
  }

})();
