/** @type {import('tailwindcss').Config} */
export default {
  content: ["./index.html", "./src/**/*.{vue,js,ts,jsx,tsx}"],
  theme: {
    extend: {
      colors: {
        primary: {
          DEFAULT: "#9117e8",
          light: "#d8b4fe",
          dark: "#6b21a8",
          50: "#faf5ff",
          100: "#f3e8ff",
          200: "#e9d5ff",
          300: "#d8b4fe",
          400: "#c084fc",
          500: "#9117e8",
          600: "#7c13c9",
          700: "#6b21a8",
          800: "#581c87",
          900: "#3b0764",
        },
        "teal-soft": "#2dd4bf",
        "coral-soft": "#fb7185",
        "lilac-soft": "#c084fc",
        "alert-yellow": "#facc15",
        "bg-light": "#f7f6f8",
        "bg-dark": "#1a1121",
      },
      fontFamily: {
        sans: ["Lexend", "system-ui", "sans-serif"],
        display: ["Lexend", "system-ui", "sans-serif"],
      },
      borderRadius: {
        DEFAULT: "0.5rem",
        lg: "1rem",
        xl: "1.5rem",
        "2xl": "2rem",
        full: "9999px",
      },
    },
  },
  plugins: [],
};
