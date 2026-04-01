<script>
  import Navbar from '$lib/Navbar.svelte';
  import { onMount } from 'svelte';

  async function sendBssidsToBackend() {
    console.log("Checked in!");
    
    pullData();
    
    
    checkedInMessage = true;

    try {
      // Construct URL: /query?bssids=00:11&bssids=AA:BB...
      const response = await fetch(`https://ban-counter-taylor-counseling.trycloudflare.com/rooms/query${bssidList.length>0?"?bssids="+bssidList.join("&bssids="):""}`, {
        method: 'GET',
        headers: {
          'Accept': 'application/json'
        }
      });

      if (response.ok) {
        const backendResponse = await response.json();
        estimatedRoom = `${backendResponse[0].name} (${backendResponse[0].match_count} matches)`
        console.log("Backend updated:", backendResponse);
      } else {
        let data = await response.json()
        status =  "Backend error: "+ JSON.stringify(data)
      }
    } catch (err) {
      status = "Network error calling /query: " +  err
    }
  }




  // Svelte 5 Runes for deep reactivity
  let wifiNetworks = $state([]);
  let status = $state("Waiting for Android...");
  let checkedInMessage = $state(false);
  let bssidList = $derived(wifiNetworks.map(net => net.BSSID));
  let estimatedRoom = $state("Loading Room...");
  let seeAdvanced = $state(false);

  // Function to pull data manually from the Kotlin Interface
  function pullData() {
    // @ts-ignore
    if (window.Android && window.Android.getLatestScan) {
      // @ts-ignore
      const json = window.Android.getLatestScan();
      updateLocalData(json);
    }
  }

  function updateLocalData(jsonString) {
    try {
      const data = JSON.parse(jsonString);
      wifiNetworks = data;
      status = `Synced: ${new Date().toLocaleTimeString()}`;
    } catch (e) {
      status = "JSON Parse Error";
    }
  }

  onMount(() => {
    // Expose this function globally so Android's evaluateJavascript can find it
    // @ts-ignore
    window.updateWifiData = (jsonString) => {
      updateLocalData(jsonString);
    };

    // Initial check
    pullData();
  });
</script>

<style lang="postcss">
  @reference "tailwindcss";

  :global(html) {
    background-color: theme(--color-gray-100);
  }
</style>

<div class="min-h-screen bg-gradient-to-br from-blue-100 via-sky-200 to-indigo-200 p-8">

  <Navbar />

  <!-- Attendance Container -->
  <div class="max-w-md sm:max-w-2xl mx-auto my-auto">
    <div class="card bg-white/95 backdrop-blur-xl shadow-2xl border border-white/50 rounded-3xl p-4 sm:p-10">
      
      <!-- University Logo -->
      <div class="flex justify-center mb-8">
        <img 
          src="/University-Of-Leeds-Logo.png" 
          alt="University of Leeds" 
          class="w-24 h-24 sm:w-32 sm:h-32 object-contain drop-shadow-xl mx-auto"
        />
      </div>

      <!-- Title -->
      <h1 class="text-2xl sm:text-4xl md:text-5xl font-black text-center mb-2 sm:mb-6 text-gray-800 leading-tight px-4">
        Log Your Attendance
      </h1>
      
      <!-- Subtitle -->
      <p class="text-center text-gray-600 text-sm sm:text-base mb-10 px-4">
        Tap to mark present for today's session
      </p>

      <!-- Button -->
      <div class="flex flex-col items-center space-y-6">
        <!-- Svelte 5 uses standard HTML 'onclick' attribute -->
        <button 
          onclick={sendBssidsToBackend} 
          aria-label="Check In" 
          class="w-28 h-28 sm:w-36 sm:h-36 bg-gradient-to-r from-emerald-400 to-teal-500 rounded-3xl flex items-center justify-center shadow-2xl transform hover:scale-105 transition-all duration-300 cursor-pointer"
        >
          <svg class="w-12 h-12 sm:w-16 sm:h-16 text-white" fill="none" stroke="currentColor" viewBox="0 0 24 24">
            <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M5 13l4 4L19 7"></path>
          </svg>
        </button>
        
        <!-- Message -->
         {#if checkedInMessage}
          <div class="text-center text-emerald-600 font-semibold text-lg animate-pulse">
          Attendance Logged ({estimatedRoom})
        </div>
         {/if}
        
      </div>
    </div>

    <!-- Debug Section -->
    <!-- <div class="mt-8 p-4 bg-white/50 rounded-xl overflow-hidden">
      <h1 class="font-bold">Joe temp</h1>
      <div>
        <h1 class="font-bold">Attendance Monitor</h1>
        <p>{status}</p>
        
        <pre class="text-xs overflow-auto mt-2 max-h-40 border p-2 bg-gray-100 rounded">
          {JSON.stringify(wifiNetworks, null, 2)}
        </pre>
      </div>
    </div> -->
  </div>


<div class="flex justify-center items-center py-5">
  <button
    onclick={() => { seeAdvanced = !seeAdvanced }}
    class="
      px-4 py-2
      text-sm bg-white/95 backdrop-blur-xl shadow-2xl border border-white/50 rounded-3xl
      hover:bg-gray-200 hover:text-gray-600
      focus:outline-none focus:ring-2 focus:ring-gray-300
      transition
    "
  >
    See advanced information
  </button>
</div>
<div class={(seeAdvanced ? "bg-gray-100 p-6 font-sans rounded-3xl": "hidden")}>
  <div class="max-w-md mx-auto bg-white rounded-3xl shadow-xl overflow-hidden p-6 border border-gray-200">
    
    <div class="flex justify-between items-center mb-6">
        <h1 class="text-2xl font-black text-gray-800">Wifi Monitor</h1>
        <button 
            onclick={pullData}
            class="px-4 py-2 bg-blue-500 text-white text-xs font-bold rounded-full hover:bg-blue-600 transition"
        >
            FORCE SYNC
        </button>
    </div>

    <div class="bg-blue-50 p-4 rounded-2xl mb-6 border border-blue-100">
        <p class="text-xs font-bold text-blue-400 uppercase tracking-widest">Status</p>
        <p class="text-gray-700 font-medium">{status}</p>
    </div>

    <div class="space-y-4">
      {#if wifiNetworks.length === 0}
        <p class="text-center text-gray-400 py-10">No networks found yet.</p>
      {:else}
        {#each wifiNetworks as net}
          <div class="flex justify-between items-center p-4 bg-gray-50 rounded-2xl border border-gray-100">
            <div>
              <p class="font-bold text-gray-800">{net.SSID || "Hidden Network"}</p>
              <p class="text-xs text-gray-400 font-mono">{net.BSSID}</p>
            </div>
            <div class="text-right">
              <p class="text-lg font-black text-blue-600">{net.level} <span class="text-[10px] text-gray-400">dBm</span></p>
              <p class="text-[10px] text-gray-400">{net.frequency} MHz</p>
            </div>
          </div>
        {/each}
      {/if}
    </div>
  </div>
<!-- {"?bssids="+bssidList.join("&bssids=")} -->
</div>
</div>
