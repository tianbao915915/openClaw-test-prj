<script setup>
import { X, Trash2, MapPin } from 'lucide-vue-next'
import { useHistoryStore } from '../stores/history'
import { useWeatherStore } from '../stores/weather'

const historyStore = useHistoryStore()
const weatherStore = useWeatherStore()

const emit = defineEmits(['close'])

function selectCity(city) {
  weatherStore.fetchWeather(city.latitude, city.longitude, city)
  emit('close')
}

function formatTime(timestamp) {
  const date = new Date(timestamp)
  const now = new Date()
  const diff = now - date
  
  if (diff < 60000) return '刚刚'
  if (diff < 3600000) return `${Math.floor(diff / 60000)}分钟前`
  if (diff < 86400000) return `${Math.floor(diff / 3600000)}小时前`
  return date.toLocaleDateString('zh-CN')
}
</script>

<template>
  <div class="bg-white dark:bg-gray-800 rounded-2xl shadow-lg overflow-hidden mt-6 animate-fade-in">
    <!-- Header -->
    <div class="px-4 py-3 border-b border-gray-200 dark:border-gray-700 flex items-center justify-between">
      <h2 class="font-semibold text-gray-800 dark:text-white">查询历史</h2>
      <div class="flex items-center gap-2">
        <button
          v-if="historyStore.history.length > 0"
          @click="historyStore.clearHistory()"
          class="p-2 text-gray-400 hover:text-danger transition-colors"
          title="清空历史"
        >
          <Trash2 class="w-4 h-4" />
        </button>
        <button @click="emit('close')" class="p-2 text-gray-400 hover:text-gray-600 transition-colors">
          <X class="w-4 h-4" />
        </button>
      </div>
    </div>

    <!-- History List -->
    <div class="max-h-80 overflow-y-auto">
      <div v-if="historyStore.history.length === 0" class="p-8 text-center text-gray-500 dark:text-gray-400">
        暂无查询历史
      </div>
      
      <button
        v-for="(city, index) in historyStore.history"
        :key="index"
        @click="selectCity(city)"
        class="w-full px-4 py-3 flex items-center justify-between hover:bg-gray-50 dark:hover:bg-gray-700 transition-colors text-left border-b border-gray-100 dark:border-gray-700 last:border-0"
      >
        <div class="flex items-center gap-3 min-w-0">
          <MapPin class="w-4 h-4 text-gray-400 flex-shrink-0" />
          <div class="min-w-0">
            <div class="font-medium text-gray-800 dark:text-white truncate">
              {{ city.name }}
            </div>
            <div class="text-xs text-gray-500 dark:text-gray-400">
              {{ city.country }}
            </div>
          </div>
        </div>
        <span class="text-xs text-gray-400 flex-shrink-0 ml-2">
          {{ formatTime(city.timestamp) }}
        </span>
      </button>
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
