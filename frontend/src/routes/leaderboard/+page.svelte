<script>
  import Navbar from '$lib/Navbar.svelte';
  let leaderboard = [ "Oly1", "Oly 2", "Oly 3.5" ];
</script>


<div class="min-h-screen bg-gradient-to-br from-blue-100 via-sky-200 to-indigo-200 p-8">

  <Navbar />

  <!-- Stats Container -->
  <div class="max-w-2xl mx-auto">
    <div class="card bg-white/95 backdrop-blur-xl shadow-2xl border border-white/50 rounded-3xl p-10">
      <h1 class="h2 text-center mb-10 text-gray-800 font-bold text-4xl">
        Leaderboard
      </h1>
      
      <!-- Leaderboard -->
      <div class="space-y-6">
        {#each leaderboard as leaderboard, i}
          <div class="flex items-center justify-between p-6 bg-gradient-to-r border-3 border-sky-500/50 rounded-2xl shadow-lg transform hover:scale-[1.02] transition-all duration-200">
            <div class="text-4xl font-bold text-black">{i+1}</div>
            <div class="text-2xl font-black text-black">{leaderboard}</div>
          </div>
        {/each}
      </div>
    </div>
  </div>
</div>

