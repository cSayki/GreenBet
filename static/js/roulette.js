/**
 * GreenBet — Roulette vanilla JS
 * Green IT : zéro dépendance, < 2 Ko
 * Le résultat est généré côté SERVEUR pour éviter toute manipulation.
 */
"use strict";

const MISE = 50;

let choix = null;

const betBtns     = document.querySelectorAll(".bet-btn");
const btnJouer    = document.getElementById("btn-jouer");
const btnReset    = document.getElementById("btn-reset");
const resultBanner= document.getElementById("result-banner");
const rouletteRes = document.getElementById("roulette-result");
const rouletteWrapper = document.getElementById("roulette-wrapper");
const rouletteWheel = document.getElementById("roulette-wheel");
const numeroTire  = document.getElementById("numero-tire");
const couleurTire = document.getElementById("couleur-tire");
const soldeDisplay= document.getElementById("solde-display");

let currentRotation = 0;

// Draw realistic SVG wheel
const wheelNums = [0,32,15,19,4,21,2,25,17,34,6,27,13,36,11,30,8,23,10,5,24,16,33,1,20,14,31,9,22,18,29,7,28,12,35,3,26];
const sliceAngle = 360 / 37;

let svgHTML = `<svg viewBox="-100 -100 200 200" xmlns="http://www.w3.org/2000/svg">`;
for (let i = 0; i < 37; i++) {
  const rot = i * sliceAngle;
  // Wedge geometry
  const a1 = -sliceAngle / 2 * Math.PI / 180;
  const a2 = sliceAngle / 2 * Math.PI / 180;
  const x1 = 100 * Math.sin(a1), y1 = -100 * Math.cos(a1);
  const x2 = 100 * Math.sin(a2), y2 = -100 * Math.cos(a2);
  
  let fill = i === 0 ? '#27ae60' : (i % 2 === 1 ? '#c0392b' : '#1a1a1a');

  svgHTML += `
    <g transform="rotate(${rot})">
      <path d="M 0 0 L ${x1} ${y1} A 100 100 0 0 1 ${x2} ${y2} Z" fill="${fill}" stroke="#fff" stroke-width="0.3" />
      <text x="0" y="-84" fill="#fff" font-size="8" font-weight="bold" font-family="sans-serif" text-anchor="middle" transform="rotate(0, 0, -84)">${wheelNums[i]}</text>
    </g>
  `;
}
svgHTML += `
  <circle cx="0" cy="0" r="60" fill="#222" stroke="#444" stroke-width="2"/>
  <text x="0" y="4" fill="#666" font-size="12" font-weight="bold" font-family="sans-serif" text-anchor="middle">GreenBet</text>
</svg>`;
if (rouletteWheel) rouletteWheel.innerHTML = svgHTML;

// ── Bet selection ──────────────────────────────────────────────
betBtns.forEach(btn => {
  btn.addEventListener("click", () => {
    betBtns.forEach(b => b.classList.remove("selected"));
    btn.classList.add("selected");
    choix = btn.dataset.choix;
    btnJouer.disabled = false;
  });
});

// ── Reset ──────────────────────────────────────────────────────
btnReset.addEventListener("click", () => {
  choix = null;
  betBtns.forEach(b => b.classList.remove("selected"));
  btnJouer.disabled = true;
  resultBanner.className = "result-banner";
  resultBanner.textContent = "";
  rouletteRes.style.display = "none";
  rouletteWrapper.style.display = "none";
});

// ── Play ───────────────────────────────────────────────────────
btnJouer.addEventListener("click", () => {
  if (!choix) return;
  btnJouer.disabled = true;
  resultBanner.className = "result-banner";
  resultBanner.textContent = "";
  rouletteRes.style.display = "none";

  fetch("/api/roulette/jouer", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ mise: MISE, choix }),
  })
    .then(r => r.json())
    .then(data => {
      if (data.error) {
        showResult("perdu", data.error);
        return;
      }

      // Show spinning wheel
      rouletteWrapper.style.display = "block";
      
      // Calculate rotation accurately based on drawn number
      const drawnNum = data.numero;
      const idx = wheelNums.indexOf(drawnNum);
      let targetAngle = 360 - (idx * sliceAngle);
      // Add randomness within the slice
      targetAngle += (Math.random() - 0.5) * (sliceAngle * 0.8);

      const diff = targetAngle - (currentRotation % 360);
      let diffToAdd = diff;
      if (diffToAdd < 0) diffToAdd += 360; // ensure positive

      const spins = 5 * 360; // 5 full rotations
      currentRotation += spins + diffToAdd;
      rouletteWheel.style.transform = `rotate(${currentRotation}deg)`;

      // Wait for animation to finish
      setTimeout(() => {
        // Show drawn number + colour
        numeroTire.textContent = data.numero;
        couleurTire.className = "badge";
        if (data.couleur === "rouge") {
          couleurTire.textContent = "Rouge";
          couleurTire.className += " badge-red";
        } else if (data.couleur === "vert") {
          couleurTire.textContent = "Vert (0)";
          couleurTire.className += " badge-green";
        } else {
          couleurTire.textContent = "Noir";
          couleurTire.className += " badge-gray";
        }
        rouletteRes.style.display = "block";

        // Result banner
        const sign = data.points >= 0 ? "+" : "";
        if (data.resultat === "gagne") {
          showResult("gagne", `Gagné ! ${sign}${data.points} pts`);
        } else {
          showResult("perdu", `Perdu. ${sign}${data.points} pts`);
        }

        if (data.new_solde !== undefined && soldeDisplay) {
          soldeDisplay.textContent = data.new_solde;
        }

        // Re-enable for next round
        btnJouer.disabled = false;
      }, 3000); // Wait exactly 3s as the CSS transition
    })
    .catch(() => {
      showResult("perdu", "Erreur réseau. Êtes-vous connecté ?");
      btnJouer.disabled = false;
    });
});

// ── Helpers ────────────────────────────────────────────────────
function showResult(cls, msg) {
  resultBanner.className = `result-banner ${cls} show`;
  resultBanner.textContent = msg;
}
