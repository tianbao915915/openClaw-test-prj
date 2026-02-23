/** @type {import('tailwindcss').Config} */
export default {
  content: [
    "./index.html",
    "./src/**/*.{vue,js,ts,jsx,tsx}",
  ],
  darkMode: 'class',
  theme: {
    extend: {
      colors: {
        primary: '#4A90D9',
        accent: '#FF9500',
        success: '#34C759',
        danger: '#FF3B30',
      },
      fontFamily: {
        sans: ['Inter', '-apple-system', 'BlinkMacSystemFont', 'sans-serif'],
        mono: ['DIN Alternate', 'Roboto Mono', 'monospace'],
      },
    },
  },
  plugins: [],
}
