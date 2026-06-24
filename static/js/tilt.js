(function () {
  document.addEventListener('DOMContentLoaded', function () {
    var cards = document.querySelectorAll('.card, .card-hero');

    cards.forEach(function (el) {
      var currentX = 0, currentY = 0;
      var targetX  = 0, targetY  = 0;
      var rafId    = null;
      var isHover  = false;

      var maxDeg = el.classList.contains('card-hero') ? 5 : 8;
      var scale  = el.classList.contains('card-hero') ? 1.01 : 1.03;
      var persp  = el.classList.contains('card-hero') ? 1000 : 700;

      
      function lerp(a, b, t) { return a + (b - a) * t; }

      function animate() {
        currentX = lerp(currentX, targetX, 0.1);
        currentY = lerp(currentY, targetY, 0.1);

        var sc = isHover ? scale : 1;
        el.style.transform =
          'perspective(' + persp + 'px) rotateX(' + currentX + 'deg) rotateY(' + currentY + 'deg) scale(' + sc + ')';

          
        
        var shadowX = -currentY * 2;
        var shadowY =  currentX * 2 + 16;
        var spread  = isHover ? 40 : 20;
        var alpha   = isHover ? 0.6 : 0.3;
        el.style.boxShadow =
          shadowX + 'px ' + shadowY + 'px ' + spread + 'px rgba(0,0,0,' + alpha + ')' +
          (isHover ? ', 0 0 0 1px rgba(0,255,102,0.1)' : '');

        var stillMoving = Math.abs(currentX - targetX) > 0.01 || Math.abs(currentY - targetY) > 0.01;
        if (stillMoving || isHover) {
          rafId = requestAnimationFrame(animate);
        } else {
          el.style.transform = '';
          el.style.boxShadow = '';
          rafId = null;
        }
      }

      el.addEventListener('mouseenter', function () {
        el.style.animation = 'none'; 
        el.style.transition = 'none';
        isHover = true;
        if (!rafId) rafId = requestAnimationFrame(animate);
      });

      el.addEventListener('mousemove', function (e) {
        var r = el.getBoundingClientRect();
        var x = e.clientX - r.left;
        var y = e.clientY - r.top;
        targetX = ((y / r.height) - 0.5) * -maxDeg * 2;
        targetY = ((x / r.width)  - 0.5) *  maxDeg * 2;
        el.style.setProperty('--tilt-x', (x / r.width  * 100).toFixed(1) + '%');
        el.style.setProperty('--tilt-y', (y / r.height * 100).toFixed(1) + '%');
      });

      el.addEventListener('mouseleave', function () {
        isHover = false;
        targetX = 0;
        targetY = 0;
        el.style.setProperty('--tilt-x', '50%');
        el.style.setProperty('--tilt-y', '50%');
        if (!rafId) rafId = requestAnimationFrame(animate);
      });
    });
  });
})();