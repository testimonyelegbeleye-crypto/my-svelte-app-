<script>
  import { onMount } from 'svelte';

  // --- GAME CONFIGURATION & ECONOMY (Stored entirely in the browser) ---
  let score = 0;
  let cowrieWallet = 0; // Local wallet tracking collected shells
  let gameSpeed = 3;
  let isGameOver = false;

  // Reference variables to bind the canvas element
  let canvasElement;
  let ctx;

  // --- FAKE PRESET OBJECTS FOR PHYSICS PRACTICE ---
  let playerX = 150;
  let playerY = 250;
  let obstacleX = 750;

  // This lifecycle hook initializes the system automatically once the page loads
  onMount(() => {
    ctx = canvasElement.getContext('2d');
    
    // Launch the localized 60 FPS animation clock
    function localEngineLoop() {
      if (isGameOver) return;

      // 1. Calculations: Automatically scale speed and move assets
      score += 1;
      gameSpeed = 3 + (score / 500); // Dynamic difficulty acceleration
      obstacleX -= gameSpeed;

      // Reset the obstacle when it scrolls past the left margin
      if (obstacleX < -40) {
        obstacleX = 800;
        cowrieWallet += 1; // Award a local Cowrie Shell every time a barrier is cleared!
      }

      // 2. Rendering Phase: Paint the 2.5D visual frames
      ctx.fillStyle = '#0b0c16'; // Deep midnight cavern hue
      ctx.fillRect(0, 0, canvasElement.width, canvasElement.height);

      // Draw a practice obstacle (Dangerous Rock Block)
      ctx.fillStyle = '#ff4d4d';
      ctx.fillRect(obstacleX, 230, 40, 40);

      // Draw the Player (Your character silhouette anchor)
      ctx.fillStyle = '#00d2f3'; // Neon glow center
      ctx.beginPath();
      ctx.arc(playerX, playerY, 20, 0, Math.PI * 2);
      ctx.fill();
      ctx.closePath();

      // Keep the frame-by-frame loop ticking offline
      requestAnimationFrame(localEngineLoop);
    }

    localEngineLoop();
  });

  // Tap interaction handler
  function triggerLocalAction() {
    console.log("Input captured directly by SvelteKit! Current Wallet:", cowrieWallet);
  }
</script>

<main>
  <!-- CSS HUD Layer: Completely reactive to internal Svelte variables -->
  <div class="hud-interface">
    <div class="stat-bubble">🐚 Cowries: {cowrieWallet}</div>
    <div class="stat-bubble">⚡ Current Speed: {gameSpeed.toFixed(1)}</div>
    <div class="stat-bubble glow">Score: {score}</div>
  </div>

  <!-- The Core Canvas Box: Self-contained graphics canvas -->
  <canvas 
    bind:this={canvasElement} 
    on:click={triggerLocalAction} 
    width="800" 
    height="400"
  ></canvas>
  
  <p class="guide-text">Tap the arena to simulate actions. Everything is running client-side!</p>
</main>

<style>
  main {
    font-family: system-ui, -apple-system, sans-serif;
    background: #05050a;
    min-height: 100vh;
    display: flex;
    flex-direction: column;
    align-items: center;
    justify-content: center;
    color: white;
    padding: 20px;
  }

  /* Beautiful layout styling managed entirely by CSS overlays */
  .hud-interface {
    display: flex;
    gap: 15px;
    margin-bottom: 15px;
    width: 800_px;
    max-width: 100%;
    justify-content: space-around;
  }

  .stat-bubble {
    background: #141526;
    padding: 10px 20px;
    border-radius: 20px;
    font-size: 0.9rem;
    font-weight: bold;
    border: 1px solid #232545;
  }

  .stat-bubble.glow {
    color: #ff9f43;
    border-color: #ff9f43;
    box-shadow: 0 0 10px rgba(255, 159, 67, 0.2);
  }

  canvas {
    border: 2px solid #232545;
    border-radius: 8px;
    box-shadow: 0 10px 30px rgba(0,0,0,0.7);
    max-width: 100%;
    cursor: pointer;
  }

  .guide-text {
    color: #576574;
    font-size: 0.85rem;
    margin-top: 15px;
  }
</style>
