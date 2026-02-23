import { defineStore } from 'pinia'
import { ref, watch } from 'vue'

const STORAGE_KEY = 'weather_history'
const MAX_HISTORY = 20

export const useHistoryStore = defineStore('history', () => {
  const history = ref([])
  
  function loadHistory() {
    try {
      const stored = localStorage.getItem(STORAGE_KEY)
      if (stored) {
        history.value = JSON.parse(stored)
      }
    } catch (e) {
      console.error('Failed to load history:', e)
    }
  }
  
  function saveHistory() {
    try {
      localStorage.setItem(STORAGE_KEY, JSON.stringify(history.value))
    } catch (e) {
      console.error('Failed to save history:', e)
    }
  }
  
  function addToHistory(city) {
    const existing = history.value.findIndex(h => 
      h.name === city.name && h.country === city.country
    )
    
    if (existing !== -1) {
      history.value.splice(existing, 1)
    }
    
    history.value.unshift({
      ...city,
      timestamp: Date.now()
    })
    
    if (history.value.length > MAX_HISTORY) {
      history.value = history.value.slice(0, MAX_HISTORY)
    }
    
    saveHistory()
  }
  
  function clearHistory() {
    history.value = []
    saveHistory()
  }
  
  function removeFromHistory(index) {
    history.value.splice(index, 1)
    saveHistory()
  }
  
  // Load on init
  loadHistory()
  
  return {
    history,
    addToHistory,
    clearHistory,
    removeFromHistory
  }
})
