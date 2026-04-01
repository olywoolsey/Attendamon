<script>
  import Navbar from '$lib/Navbar.svelte';
  import { onMount } from 'svelte';
  
  let showLeaderboard = false;
  let gryphonsFighting = true;
  
  onMount(() => {
    // Fight animation for 3 seconds
    setTimeout(() => {
      gryphonsFighting = false;
      showLeaderboard = true;
    }, 3000);
  });
</script>

<div class="min-h-screen bg-gradient-to-br from-blue-100 via-sky-200 to-indigo-200 p-8">
  {#if gryphonsFighting}
    <!-- Fighting Gryphons Animation -->
    <div class="flex items-center space-x-[-100px] animate-pulse">
      <!-- Left Gryphon (attacking right) -->
      <img 
        src="Gryphon.svg" 
        class="h-96 w-96 animate-bounce animate-ping shadow-2xl drop-shadow-2xl"
        style="transform: scaleX(-1) translateX(-50px) rotate(20deg); animation-duration: 0.8s;"
      />

      <img 
      src="fight-cloud.png"
      class="absolute inset-0 m-auto w-48 h-48 animate-ping animate-pulse z-10"
      />

      <!-- Right Gryphon (attacking left) -->
      <img 
        src="Gryphon.svg" 
        class="h-96 w-96 animate-bounce"
        style="transform: translateX(5px) rotate(-20deg); animation-duration: 1.2s; animation-delay: 0.2s;"
      />

      
      <!-- Sparks/Effects -->
      <div class="absolute w-4 h-4 bg-yellow-400 rounded-full animate-ping" style="top: 40%; left: 45%; animation-duration: 0.3s;"></div>
      <div class="absolute w-3 h-3 bg-orange-400 rounded-full animate-ping" style="top: 45%; left: 48%; animation-duration: 0.4s; animation-delay: 0.1s;"></div>
    </div>
    
    <div class="text-center mt-16">
      <h1 class="text-4xl font-bold text-gray-800 mb-4 animate-pulse">GRYPHON BATTLE!</h1>
      <p class="text-xl text-gray-600">Leaderboard loading...</p>
    </div>
    
  {:else if showLeaderboard}
    <!-- Leaderboard Content -->

        <Navbar />


      <!-- Your leaderboard here -->
      <h1 class="text-5xl font-bold text-center text-gray-800 mb-12">Leaderboard</h1>
      <!-- table/content -->
  {/if}
</div>

<style>
  @keyframes shake {
    0%, 100% { transform: translateX(0); }
    25% { transform: translateX(-10px); }
    75% { transform: translateX(10px); }
  }
  
  .animate-shake {
    animation: shake 0.5s infinite;
  }
</style>

