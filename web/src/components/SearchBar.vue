<script setup>
import { ref, onUnmounted } from 'vue'
import { Search, MapPin, Loader2 } from 'lucide-vue-next'
import { useWeatherStore } from '../stores/weather'
import { useHistoryStore } from '../stores/history'

const weatherStore = useWeatherStore()
const historyStore = useHistoryStore()

const searchQuery = ref('')
const searchResults = ref([])
const showResults = ref(false)
const searching = ref(false)

let debounceTimer = null

async function handleSearch() {
  if (searchQuery.value.length < 2) {
    searchResults.value = []
    return
  }
  
  searching.value = true
  try {
    searchResults.value = await weatherStore.searchCity(searchQuery.value)
    showResults.value = searchResults.value.length > 0
  } finally {
    searching.value = false
  }
}

function handleInput() {
  clearTimeout(debounceTimer)
  debounceTimer = setTimeout(handleSearch, 300)
}

async function selectCity(city) {
  searchQuery.value = `${city.name}, ${city.country || ''}`
  showResults.value = false
  
  await weatherStore.fetchWeather(city.latitude, city.longitude, city)
  historyStore.addToHistory(city)
}

function selectFromHistory(city) {
  searchQuery.value = `${city.name}, ${city.country || ''}`
  weatherStore.fetchWeather(city.latitude, city.longitude, city)
}

function handleFocus() {
  if (searchQuery.value.length >= 2 && searchResults.value.length > 0) {
    showResults.value = true
  }
}

function handleBlur() {
  setTimeout(() => {
    showResults.value = false
  }, 200)
}

onUnmounted(() => {
  clearTimeout(debounceTimer)
})

// Expose selectFromHistory for parent
defineExpose({ selectFromHistory })
</script>

<template>
  <div class="relative">
    <!-- Search Input -->
    <div class="relative">
      <Search class="absolute left-3 top-1/2 -translate-y-1/2 w-5 h-5 text-gray-400" />
      <input
        v-model="searchQuery"
        @input="handleInput"
        @focus="handleFocus"
        @blur="handleBlur"
        type="text"
        placeholder="搜索城市..."
        class="w-full pl-10 pr-4 py-3 rounded-xl bg-white dark:bg-gray-800 border border-gray-200 dark:border-gray-700 focus:border-primary focus:ring-2 focus:ring-primary/20 outline-none transition-all shadow-sm"
      />
      <Loader2 v-if="searching" class="absolute right-3 top-1/2 -translate-y-1/2 w-5 h-5 text-gray-400 animate-spin" />
    </div>

    <!-- Search Results -->
    <div 
      v-if="showResults && searchResults.length > 0"
      class="absolute top-full left-0 right-0 mt-2 bg-white dark:bg-gray-800 rounded-xl shadow-lg border border-gray-200 dark:border-gray-700 overflow-hidden z-50"
    >
      <button
        v-for="city in searchResults"
        :key="city.id"
        @click="selectCity(city)"
        class="w-full px-4 py-3 flex items-center gap-3 hover:bg-gray-50 dark:hover:bg-gray-700 transition-colors text-left"
      >
        <MapPin class="w-4 h-4 text-gray-400 flex-shrink-0" />
        <div class="min-w-0">
          <div class="font-medium text-gray-800 dark:text-white truncate">
            {{ city.name }}
          </div>
          <div class="text-sm text-gray-500 dark:text-gray-400 truncate">
            {{ city.country }}
            <span v-if="city.admin1">, {{ city.admin1 }}</span>
          </div>
        </div>
      </button>
    </div>

    <!-- Quick History (when empty) -->
    <div 
      v-if="!searchQuery && historyStore.history.length > 0 && !showResults"
      class="absolute top-full left-0 right-0 mt-2 bg-white dark:bg-gray-800 rounded-xl shadow-lg border border-gray-200 dark:border-gray-700 overflow-hidden z-40"
    >
      <div class="px-4 py-2 text-xs text-gray-500 dark:text-gray-400 border-b border-gray-200 dark:border-gray-700">
        最近搜索
      </div>
      <button
        v-for="(city, index) in historyStore.history.slice(0, 5)"
        :key="index"
        @click="selectFromHistory(city)"
        class="w-full px-4 py-3 flex items-center gap-3 hover:bg-gray-50 dark:hover:bg-gray-700 transition-colors text-left"
      >
        <MapPin class="w-4 h-4 text-gray-400 flex-shrink-0" />
        <div class="font-medium text-gray-800 dark:text-white truncate">
          {{ city.name }}, {{ city.country }}
        </div>
      </button>
    </div>
  </div>
</template>
