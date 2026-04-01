<script>
  import Navbar from '$lib/Navbar.svelte';
  import { onMount } from 'svelte';
  let stats = [
    { name: 'HP', value: 85 },
    { name: 'Attack', value: 90 },
    { name: 'Defense', value: 75 },
    { name: 'Speed', value: 10 },
  ];
  let user = {
    name: "Oly",
    level: 3,
    xp: 87,
    character_name: "Gryphon"
  };
  let allData = $state(null);
  let gryphonSrc = $state('/Gryphon.svg');
  function switchCharacter(charName) {
    if (charName == "Red") {
      gryphonSrc = '/gryphon-red.svg';
    } else if (charName == "Orange") {
      gryphonSrc = '/gryphon-orange.svg';
    } else if (charName == "Yellow") {
      gryphonSrc = '/gryphon-yellow.svg';
    } else if (charName == "Lime") {
      gryphonSrc = '/gryphon-lime.svg';
    } else if (charName == "Blue") {
      gryphonSrc = '/gryphon-blue.svg';
    } else if (charName == "Purple") {
      gryphonSrc = '/gryphon-purple.svg';
    } else if (charName == "Pink") {
      gryphonSrc = '/gryphon-pink.svg';
    } else {
      gryphonSrc = '/Gryphon.svg';
    }
  }
  async function fetchAllAttendamonData(userId = 3) {
    const id = Number(userId);  // Convert to number
    const response = await fetch(`http://127.0.0.1:8080/users/${id}`);
    try {
      console.log(`Fetching data for user ${userId}...`);
      
      const response = await fetch(`http://127.0.0.1:8080/users/${userId}`);
      
      if (!response.ok) {
        throw new Error(`HTTP ${response.status}: ${response.statusText}`);
      }
      
      const data = await response.json();
      
      // Print entire response
      console.log('COMPLETE API RESPONSE:', data);
      
      // Print structured breakdown
      console.log('USER INFO:', {
        id: data.id,
        email: data.email,
        is_active: data.is_active
      });
      
      console.log('ATTENDAMON STATS:', {
        name: data.attendamon.name,
        colour: data.attendamon.colour,
        level: data.attendamon.level,
        xp: data.attendamon.xp,
        attack: data.attendamon.attack,
        defense: data.attendamon.defense,
        speed: data.attendamon.speed,
        health: data.attendamon.health,
        items: data.attendamon.items
      });
      
      allData = data
      return data; // Return for component use
      
    } catch (error) {
      console.error('FETCH ERROR:', error.message);
      throw error;
    }
  }
  onMount(() => {
    fetchAllAttendamonData(4);
  });
</script>


<div class="min-h-screen bg-gradient-to-br from-blue-100 via-sky-200 to-indigo-200 p-8">

  <Navbar />

  <!-- Attendidon Character -->
  <img 
  src={gryphonSrc} 
  alt="Gryphon illustration" 
  class="mx-auto w-full h-auto md:w-1/2 lg:w-1/3 hover:scale-105 transition-transform duration-300" />

  <div class="flex justify-center gap-3 py-8">
    <button class="bg-red-500    hover:bg-red-700    font-bold py-4 px-4 rounded" aria-label="Switch to Red character"    onclick={() => switchCharacter('Red')}> </button>
    <button class="bg-green-500  hover:bg-green-700  font-bold py-4 px-4 rounded" aria-label="Switch to Green character"  onclick={() => switchCharacter('Green')}> </button>
    <button class="bg-blue-500   hover:bg-blue-700   font-bold py-4 px-4 rounded" aria-label="Switch to Blue character"   onclick={() => switchCharacter('Blue')}> </button>
    <button class="bg-yellow-500 hover:bg-yellow-700 font-bold py-4 px-4 rounded" aria-label="Switch to Yellow character" onclick={() => switchCharacter('Yellow')}> </button>
    <button class="bg-orange-500 hover:bg-orange-700 font-bold py-4 px-4 rounded" aria-label="Switch to Orange character" onclick={() => switchCharacter('Orange')}> </button>
    <button class="bg-pink-500   hover:bg-pink-700   font-bold py-4 px-4 rounded" aria-label="Switch to Pink character"   onclick={() => switchCharacter('Pink')}> </button>
    <button class="bg-purple-500 hover:bg-purple-700 font-bold py-4 px-4 rounded" aria-label="Switch to Purple character" onclick={() => switchCharacter('Purple')}> </button>
    <button class="bg-lime-500   hover:bg-lime-700   font-bold py-4 px-4 rounded" aria-label="Switch to Lime character"   onclick={() => switchCharacter('Lime')}> </button>
  </div>

  <!-- Character Stats -->
  <div class="flex flex-col items-center max-w-md mx-auto mb-12 p-6">
    <div class="flex items-center p-6 mb-4 w-full text-center">
      <div class="text-2xl font-bold text-black drop-shadow-md w-full">
        {allData? allData.attendamon.name:"Loading Name"} | Level {allData? allData.attendamon.level:"Loading Level"}
      </div>
    </div>
    
    <!-- Progress Bar -->
    <div class="w-full bg-gray-200 rounded-full h-4 shadow-inner">
      <div 
        class="bg-gradient-to-r from-emerald-500 to-green-600 h-4 rounded-full shadow-md transition-all duration-700 ease-out"
        style="width: {user.xp}%"
      ></div>
    </div>
    <div class="text-sm text-gray-600 mt-2">Level Progress</div>
  </div>

  <!-- Stats Container -->
  <div class="max-w-2xl mx-auto">
    <div class="card bg-white/95 backdrop-blur-xl shadow-2xl border border-white/50 rounded-3xl p-1 sm:p-10">
      <h1 class="h2 text-center mb-10 text-gray-800 font-bold text-4xl drop-shadow-sm">
        Stats
      </h1>
      
      <!-- Stats List -->
      <div class="space-y-6">
        <div class="flex items-center justify-between p-6 bg-gradient-to-r border-3 border-sky-500/50 rounded-2xl shadow-lg transform hover:scale-[1.02] transition-all duration-200">
          <div>
            <div class="text-2xl font-bold text-black">Health</div>
            <div class="text-black/90 text-sm font-medium">Base Value</div>
          </div>
          <div class="text-4xl font-black text-black">{allData? allData.attendamon.health:"Loading Health"}</div>
        </div>
        <div class="flex items-center justify-between p-6 bg-gradient-to-r border-3 border-sky-500/50 rounded-2xl shadow-lg transform hover:scale-[1.02] transition-all duration-200">
          <div>
            <div class="text-2xl font-bold text-black">Defense</div>
            <div class="text-black/90 text-sm font-medium">Base Value</div>
          </div>
          <div class="text-4xl font-black text-black">{allData? allData.attendamon.defense:"Loading Health"}</div>
        </div>

        <div class="flex items-center justify-between p-6 bg-gradient-to-r border-3 border-sky-500/50 rounded-2xl shadow-lg transform hover:scale-[1.02] transition-all duration-200">
          <div>
            <div class="text-2xl font-bold text-black">Attack</div>
            <div class="text-black/90 text-sm font-medium">Base Value</div>
          </div>
          <div class="text-4xl font-black text-black">{allData? allData.attendamon.attack:"Loading Attack"}</div>
        </div>

        <div class="flex items-center justify-between p-6 bg-gradient-to-r border-3 border-sky-500/50 rounded-2xl shadow-lg transform hover:scale-[1.02] transition-all duration-200">
          <div>
            <div class="text-2xl font-bold text-black">Speed</div>
            <div class="text-black/90 text-sm font-medium">Base Value</div>
          </div>
          <div class="text-4xl font-black text-black">{allData? allData.attendamon.speed:"Loading Speed"}</div>
        </div>

      </div>
    </div>
  </div>
</div>

