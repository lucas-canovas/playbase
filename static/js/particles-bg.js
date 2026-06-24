(function () {
    const canvas = document.getElementById('canvas-background');
    if (!canvas) return;
    const ctx = canvas.getContext('2d');

    canvas.width = window.innerWidth;
    canvas.height = window.innerHeight;

    const themeColors = ['#005522', '#d03e59'];
    const trailColors = ['rgba(0, 204, 82, 0.3)', 'rgba(255, 77, 109, 0.3)'];

    let networkParticles = [];
    let trailParticles = [];

    const mouse = { x: undefined, y: undefined, isClicked: false, radius: 150 };

    window.addEventListener('mousemove', function (e) {
        mouse.x = e.x;
        mouse.y = e.y;
        trailParticles.push(new TrailParticle(mouse.x, mouse.y));
    });

    window.addEventListener('mousedown', function () { mouse.isClicked = true; });
    window.addEventListener('mouseup',   function () { mouse.isClicked = false; });
    window.addEventListener('mouseout',  function () {
        mouse.x = undefined;
        mouse.y = undefined;
        mouse.isClicked = false;
    });
    window.addEventListener('resize', function () {
        canvas.width = window.innerWidth;
        canvas.height = window.innerHeight;
        init();
    });

    
    class NetworkParticle {
        constructor() {
            this.x = Math.random() * canvas.width;
            this.y = Math.random() * canvas.height;
            this.size = Math.random() * 2 + 1;
            this.color = themeColors[Math.floor(Math.random() * themeColors.length)];

            
            this.baseVx = (Math.random() - 0.5) * 1.2;
            this.baseVy = (Math.random() - 0.5) * 1.2;

            
            this.vx = this.baseVx;
            this.vy = this.baseVy;
        }

        update() {
            if (mouse.x !== undefined) {
                let dx = mouse.x - this.x;
                let dy = mouse.y - this.y;
                let distance = Math.sqrt(dx * dx + dy * dy);

                if (mouse.isClicked) {
                    
                    if (distance < 300) {
                        let force = (300 - distance) / 25;
                        this.vx -= (dx / distance) * force;
                        this.vy -= (dy / distance) * force;
                    }
                } else {
                    
                    if (distance < mouse.radius) {
                        let forceDirectionX = dx / distance;
                        let forceDirectionY = dy / distance;
                        let force = (mouse.radius - distance) / mouse.radius;
                        this.vx -= forceDirectionX * force * 0.8;
                        this.vy -= forceDirectionY * force * 0.8;
                    }
                }
            }

            
            this.vx += (this.baseVx - this.vx) * 0.05;
            this.vy += (this.baseVy - this.vy) * 0.05;

            this.x += this.vx;
            this.y += this.vy;

            
            if (this.x < 0 || this.x > canvas.width) {
                this.vx    *= -1;
                this.baseVx *= -1;
            }
            if (this.y < 0 || this.y > canvas.height) {
                this.vy    *= -1;
                this.baseVy *= -1;
            }
        }

        draw() {
            ctx.beginPath();
            ctx.arc(this.x, this.y, this.size, 0, Math.PI * 2);
            ctx.fillStyle = this.color;
            ctx.shadowBlur = 8;
            ctx.shadowColor = this.color;
            ctx.fill();
            ctx.shadowBlur = 0;
        }
    }

    
    class TrailParticle {
        constructor(x, y) {
            this.x = x;
            this.y = y;
            this.size = Math.random() * 2.5 + 1;
            this.vx = (Math.random() - 0.5) * 1;
            this.vy = (Math.random() - 0.5) * 1;
            this.color = trailColors[Math.floor(Math.random() * trailColors.length)];
        }

        update() {
            if (mouse.isClicked && mouse.x !== undefined) {
                let dx = mouse.x - this.x;
                let dy = mouse.y - this.y;
                let distance = Math.sqrt(dx * dx + dy * dy);
                if (distance < 250) {
                    let force = (250 - distance) / 15;
                    this.vx -= (dx / distance) * force;
                    this.vy -= (dy / distance) * force;
                }
            }

            this.x += this.vx;
            this.y += this.vy;
            this.size -= 0.05;
        }

        draw() {
            if (this.size > 0) {
                ctx.beginPath();
                ctx.arc(this.x, this.y, this.size, 0, Math.PI * 2);
                ctx.fillStyle = this.color;
                ctx.fill();
            }
        }
    }

    
    function connectNetwork() {
        let opacityValue = 1;
        for (let a = 0; a < networkParticles.length; a++) {
            for (let b = a; b < networkParticles.length; b++) {
                let dx = networkParticles[a].x - networkParticles[b].x;
                let dy = networkParticles[a].y - networkParticles[b].y;
                let distance = (dx * dx) + (dy * dy);

                if (distance < (canvas.width / 9) * (canvas.height / 9)) {
                    opacityValue = 1 - (distance / 10000);
                    ctx.strokeStyle = `rgba(150, 150, 160, ${opacityValue * 0.25})`;
                    ctx.lineWidth = 1;
                    ctx.beginPath();
                    ctx.moveTo(networkParticles[a].x, networkParticles[a].y);
                    ctx.lineTo(networkParticles[b].x, networkParticles[b].y);
                    ctx.stroke();
                }
            }
        }
    }

    function init() {
        networkParticles = [];
        trailParticles = [];
        let numberOfParticles = (canvas.height * canvas.width) / 6000;
        for (let i = 0; i < numberOfParticles; i++) {
            networkParticles.push(new NetworkParticle());
        }
    }

    function animate() {
        requestAnimationFrame(animate);
        ctx.clearRect(0, 0, canvas.width, canvas.height);

        for (let i = 0; i < networkParticles.length; i++) {
            networkParticles[i].update();
            networkParticles[i].draw();
        }

        connectNetwork();

        for (let i = 0; i < trailParticles.length; i++) {
            trailParticles[i].update();
            trailParticles[i].draw();
            if (trailParticles[i].size <= 0) {
                trailParticles.splice(i, 1);
                i--;
            }
        }
    }

    init();
    animate();
})();
