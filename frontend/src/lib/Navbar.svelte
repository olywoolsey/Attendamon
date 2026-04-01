<!-- Navigation -->

<script>
  import { page } from '$app/stores';
  
  const links = [
    { href: '/', label: 'Home' },
    { href: '/attendemon', label: 'Attendemon' },
    { href: '/leaderboard', label: 'Leaderboard' },
    { href: '/statistics', label: 'Battle' }
  ];
</script>


<nav class="max-w-4xl mx-auto py-6 sm:py-8 pb-12 sm:pb-16 flex justify-center">
  <div class="flex gap-1 sm:gap-2 bg-white/20 backdrop-blur-xl rounded-xl sm:rounded-2xl p-1.5 sm:p-2 shadow-lg sm:shadow-xl border border-white/30">
    {#each links as link}
      <a 
        href={link.href}
        class="px-3 sm:px-5 py-2 sm:py-2.5 text-xs sm:text-sm font-semibold rounded-lg sm:rounded-xl transition-all duration-200 flex items-center justify-center
          {link.href === $page.url.pathname
            ? 'bg-sky-500/70 text-white shadow-md sm:shadow-lg scale-105'
            : 'text-gray-700 hover:bg-white hover:shadow-md hover:scale-105'
          }"
      >
        {link.label}
      </a>
    {/each}
  </div>
</nav>

