const backToTop = document.createElement("button");
backToTop.innerText = "⬆";
backToTop.id = "backToTop";
document.body.appendChild(backToTop);

backToTop.style.cssText = `
  position: fixed;
  bottom: 20px;
  right: 20px;
  background: #5E2C4B;
  color: #fff;
  border: none;
  border-radius: 50%;
  width: 45px; height: 45px;
  cursor: pointer;
  font-size: 18px;
  display: none;
  transition: 0.3s;
  z-index: 999;
`;
backToTop.onmouseover = () => backToTop.style.background = "#A5C93B";
backToTop.onmouseout = () => backToTop.style.background = "#5E2C4B";

window.onscroll = () => {
  backToTop.style.display = window.scrollY > 200 ? "block" : "none";
};
backToTop.onclick = () => window.scrollTo({ top: 0, behavior: "smooth" });

const reveals = document.querySelectorAll(".reveal");
window.addEventListener("scroll", () => {
  for (let r of reveals) {
    const windowHeight = window.innerHeight;
    const elementTop = r.getBoundingClientRect().top;
    if (elementTop < windowHeight - 100) {
      r.classList.add("active");
    }
  }
});

const canvas = document.createElement("canvas");
const ctx = canvas.getContext("2d");
document.body.appendChild(canvas);

canvas.style.position = "fixed";
canvas.style.top = "0";
canvas.style.left = "0";
canvas.style.zIndex = "9999";
canvas.style.pointerEvents = "none";

function resizeCanvas() {
  canvas.width = window.innerWidth;
  canvas.height = window.innerHeight;
}
resizeCanvas();
window.addEventListener("resize", resizeCanvas);

let circles = [];
const colors = ["#9DBB30", "#5E2C4B"];
let circlesEnabled = false; // تعريفه مرة وحدة فقط هنا

document.addEventListener("mousemove", (e) => {
  if (!circlesEnabled) return;
  for (let i = 0; i < 3; i++) {
    circles.push({
      x: e.clientX,
      y: e.clientY,
      radius: Math.random() * 8 + 4,
      color: colors[Math.floor(Math.random() * colors.length)],
      alpha: 1,
      dx: (Math.random() - 0.5) * 2,
      dy: (Math.random() - 0.5) * 2
    });
  }
});

function animate() {
  ctx.clearRect(0, 0, canvas.width, canvas.height);
  circles.forEach((circle, i) => {
    ctx.beginPath();
    ctx.arc(circle.x, circle.y, circle.radius, 0, Math.PI * 2);
    ctx.fillStyle = circle.color;
    ctx.globalAlpha = circle.alpha;
    ctx.fill();
    circle.x += circle.dx * 0.5;
    circle.y += circle.dy * 0.5;
    circle.alpha -= 0.01;
    if (circle.alpha <= 0) {
      circles.splice(i, 1);
    }
  });
  requestAnimationFrame(animate);
}
animate();

const toggleBtn = document.getElementById("toggleCircles");
toggleBtn.style.cssText = `
  position: fixed;
  bottom: 20px;
  left: 20px;
  background: #5E2C4B;
  color: #fff;
  border: none;
  border-radius: 50%;
  width: 45px; height: 45px;
  font-size: 20px;
  cursor: pointer;
  z-index: 1000;
  transition: 0.3s;
`;

toggleBtn.onclick = () => {
  circlesEnabled = !circlesEnabled;
  toggleBtn.style.background = circlesEnabled ? "#A5C93B" : "#5E2C4B";
  toggleBtn.innerText = circlesEnabled ? "🛑" : "🎨";
};
 const video = document.getElementById("heroVideo");

  video.addEventListener("loadedmetadata", () => {
    const duration = video.duration;
    const startTime = duration - 2; 

    video.currentTime = startTime;

    video.addEventListener("timeupdate", () => {
      if (video.currentTime >= duration) {
        video.currentTime = startTime;
        video.play();
      }
    });
  });