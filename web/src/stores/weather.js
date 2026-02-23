import { defineStore } from 'pinia'
import { ref, computed } from 'vue'
import axios from 'axios'

const GEOCODING_API = 'https://geocoding-api.open-meteo.com/v1/search'
const WEATHER_API = 'https://api.open-meteo.com/v1/forecast'

export const useWeatherStore = defineStore('weather', () => {
  const currentWeather = ref(null)
  const loading = ref(false)
  const error = ref(null)
  const currentCity = ref(null)

  async function searchCity(query) {
    if (!query || query.length < 2) return []
    
    try {
      const response = await axios.get(GEOCODING_API, {
        params: { name: query, count: 8, language: 'zh', format: 'json' },
        timeout: 10000
      })
      return response.data.results || []
    } catch (e) {
      console.error('Search error:', e)
      return []
    }
  }

  async function fetchWeather(lat, lon, cityName) {
    loading.value = true
    error.value = null
    
    try {
      const response = await axios.get(WEATHER_API, {
        params: {
          latitude: lat,
          longitude: lon,
          current: 'temperature_2m,relative_humidity_2m,weather_code,wind_speed_10m',
          timezone: 'auto'
        },
        timeout: 10000
      })
      
      currentWeather.value = {
        temperature: response.data.current.temperature_2m,
        humidity: response.data.current.relative_humidity_2m,
        windSpeed: response.data.current.wind_speed_10m,
        weatherCode: response.data.current.weather_code,
        timezone: response.data.timezone
      }
      
      currentCity.value = cityName
      
      return currentWeather.value
    } catch (e) {
      error.value = e.message || '获取天气失败'
      throw e
    } finally {
      loading.value = false
    }
  }

  function getWeatherDescription(code) {
    const weatherMap = {
      0: { zh: '晴天', en: 'Clear', icon: 'sun' },
      1: { zh: '晴间多云', en: 'Mainly Clear', icon: 'sun' },
      2: { zh: '多云', en: 'Partly Cloudy', icon: 'cloud-sun' },
      3: { zh: '阴', en: 'Overcast', icon: 'cloud' },
      45: { zh: '雾', en: 'Fog', icon: 'cloud-fog' },
      48: { zh: '雾凇', en: 'Depositing Rime Fog', icon: 'cloud-fog' },
      51: { zh: '小毛毛雨', en: 'Light Drizzle', icon: 'cloud-drizzle' },
      53: { zh: '中毛毛雨', en: 'Moderate Drizzle', icon: 'cloud-drizzle' },
      55: { zh: '大毛毛雨', en: 'Dense Drizzle', icon: 'cloud-drizzle' },
      61: { zh: '小雨', en: 'Slight Rain', icon: 'cloud-rain' },
      63: { zh: '中雨', en: 'Moderate Rain', icon: 'cloud-rain' },
      65: { zh: '大雨', en: 'Heavy Rain', icon: 'cloud-rain' },
      71: { zh: '小雪', en: 'Slight Snow', icon: 'cloud-snow' },
      73: { zh: '中雪', en: 'Moderate Snow', icon: 'cloud-snow' },
      75: { zh: '大雪', en: 'Heavy Snow', icon: 'cloud-snow' },
      77: { zh: '雪粒', en: 'Snow Grains', icon: 'cloud-snow' },
      80: { zh: '小阵雨', en: 'Slight Rain Showers', icon: 'cloud-rain' },
      81: { zh: '中阵雨', en: 'Moderate Rain Showers', icon: 'cloud-rain' },
      82: { zh: '大阵雨', en: 'Violent Rain Showers', icon: 'cloud-rain' },
      85: { zh: '小阵雪', en: 'Slight Snow Showers', icon: 'cloud-snow' },
      86: { zh: '大阵雪', en: 'Heavy Snow Showers', icon: 'cloud-snow' },
      95: { zh: '雷暴', en: 'Thunderstorm', icon: 'cloud-lightning' },
      96: { zh: '雷暴+小冰雹', en: 'Thunderstorm with Slight Hail', icon: 'cloud-lightning' },
      99: { zh: '雷暴+大冰雹', en: 'Thunderstorm with Heavy Hail', icon: 'cloud-lightning' }
    }
    return weatherMap[code] || { zh: '未知', en: 'Unknown', icon: 'cloud' }
  }

  return {
    currentWeather,
    loading,
    error,
    currentCity,
    searchCity,
    fetchWeather,
    getWeatherDescription
  }
})
