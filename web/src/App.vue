<script setup>
import { ref } from 'vue'
import { CloudSun, History, X } from 'lucide-vue-next'
import SearchBar from './components/SearchBar.vue'
import WeatherCard from './components/WeatherCard.vue'
import HistoryPanel from './components/HistoryPanel.vue'
import { useWeatherStore } from './stores/weather'

const weatherStore = useWeatherStore()
const showHistory = ref(false)

function toggleHistory() {
  showHistory.value = !showHistory.value
}
</script>

<template>
  <div class="min-h-screen p-4 md:p-8">
    <div class="max-w-md mx-auto">
      <!-- Header -->
      <header class="flex items-center justify-between mb-6">
        <div class="flex items-center gap-2">
          <CloudSun class="w-8 h-8 text-primary" />
          <h1 class="text-xl font-semibold text-gray-800 dark:text-white">
            Weather Tool
          </h1>
        </div>
        <button 
          @click="toggleHistory"
          class="p-2 rounded-lg hover:bg-gray-100 dark:hover:bg-gray-700 transition-colors"
          :class="{ 'bg-gray-100 dark:bg-gray-700': showHistory }"
        >
          <History class="w-5 h-5 text-gray-600 dark:text-gray-300" />
        </button>
      </header>

      <!-- Search -->
      <SearchBar class="mb-6" />

      <!-- Weather Card -->
      <WeatherCard v-if="weatherStore.currentWeather" />

      <!-- History Panel -->
      <HistoryPanel v-if="showHistory" @close="showHistory = false" />
    </div>
  </div>
</template>
