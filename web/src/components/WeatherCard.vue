<script setup>
import { computed } from 'vue'
import { MapPin, Thermometer, Droplets, Wind, Loader2, AlertCircle } from 'lucide-vue-next'
import { useWeatherStore } from '../stores/weather'

const weatherStore = useWeatherStore()

const weatherInfo = computed(() => {
  if (!weatherStore.currentWeather) return null
  
  const code = weatherStore.currentWeather.weather_code
  const desc = weatherStore.getWeatherDescription(code)
  
  return {
    ...weatherStore.currentWeather,
    description: desc
  }
})

const weatherIcon = computed(() => {
  if (!weatherInfo.value) return 'sun'
  return weatherInfo.value.description.icon
})

const iconClass = computed(() => {
  const icons = {
    sun: 'text-yellow-500',
    'cloud-sun': 'text-yellow-400',
    cloud: 'text-gray-400',
    'cloud-fog': 'text-gray-300',
    'cloud-drizzle': 'text-blue-300',
    'cloud-rain': 'text-blue-400',
    'cloud-snow': 'text-blue-200',
    'cloud-lightning': 'text-yellow-600'
  }
  return icons[weatherIcon.value] || 'text-gray-400'
})
</script>

<template>
  <div class="bg-white dark:bg-gray-800 rounded-2xl shadow-lg overflow-hidden animate-fade-in">
    <!-- Loading State -->
    <div v-if="weatherStore.loading" class="p-8 flex flex-col items-center justify-center">
      <Loader2 class="w-12 h-12 text-primary animate-spin mb-4" />
      <p class="text-gray-500 dark:text-gray-400">加载中...</p>
    </div>

    <!-- Error State -->
    <div v-else-if="weatherStore.error" class="p-8 flex flex-col items-center justify-center">
      <AlertCircle class="w-12 h-12 text-danger mb-4" />
      <p class="text-danger mb-2">{{ weatherStore.error }}</p>
      <button 
        @click="weatherStore.fetchWeather(weatherStore.currentCity)"
        class="text-primary hover:underline"
      >
        重试
      </button>
    </div>

    <!-- Weather Content -->
    <div v-else-if="weatherInfo" class="p-6">
      <!-- City Name -->
      <div class="flex items-center gap-2 mb-6">
        <MapPin class="w-5 h-5 text-primary" />
        <span class="text-lg font-medium text-gray-800 dark:text-white">
          {{ weatherStore.currentCity?.name }}
        </span>
        <span class="text-gray-500 dark:text-gray-400">
          {{ weatherStore.currentCity?.country }}
        </span>
      </div>

      <!-- Main Weather -->
      <div class="text-center mb-8">
        <div class="text-6xl mb-2" :class="iconClass">
          <span v-if="weatherIcon === 'sun'">☀️</span>
          <span v-else-if="weatherIcon === 'cloud-sun'">⛅</span>
          <span v-else-if="weatherIcon === 'cloud'">☁️</span>
          <span v-else-if="weatherIcon === 'cloud-fog'">🌫️</span>
          <span v-else-if="weatherIcon === 'cloud-drizzle'">🌧️</span>
          <span v-else-if="weatherIcon === 'cloud-rain'">🌧️</span>
          <span v-else-if="weatherIcon === 'cloud-snow'">❄️</span>
          <span v-else-if="weatherIcon === 'cloud-lightning'">⛈️</span>
          <span v-else>🌤️</span>
        </div>
        <div class="text-5xl font-bold text-gray-800 dark:text-white mb-2 font-mono">
          {{ Math.round(weatherInfo.temperature) }}°C
        </div>
        <div class="text-lg text-gray-600 dark:text-gray-300">
          {{ weatherInfo.description.zh }}
        </div>
      </div>

      <!-- Details Grid -->
      <div class="grid grid-cols-2 gap-4">
        <div class="bg-gray-50 dark:bg-gray-700 rounded-xl p-4 flex items-center gap-3">
          <Droplets class="w-6 h-6 text-blue-400" />
          <div>
            <div class="text-xs text-gray-500 dark:text-gray-400">湿度</div>
            <div class="font-semibold text-gray-800 dark:text-white">
              {{ weatherInfo.humidity }}%
            </div>
          </div>
        </div>
        <div class="bg-gray-50 dark:bg-gray-700 rounded-xl p-4 flex items-center gap-3">
          <Wind class="w-6 h-6 text-gray-400" />
          <div>
            <div class="text-xs text-gray-500 dark:text-gray-400">风速</div>
            <div class="font-semibold text-gray-800 dark:text-white">
              {{ weatherInfo.windSpeed }} km/h
            </div>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<style scoped>
.animate-fade-in {
  animation: fadeIn 0.3s ease-out;
}

@keyframes fadeIn {
  from {
    opacity: 0;
    transform: translateY(10px);
  }
  to {
    opacity: 1;
    transform: translateY(0);
  }
}
</style>
