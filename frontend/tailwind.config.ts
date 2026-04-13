import type { Config } from "tailwindcss";

const config: Config = {
  content: ["./app/**/*.{ts,tsx}", "./components/**/*.{ts,tsx}"],
  theme: {
    extend: {
      colors: {
        ink: "#101828",
        mist: "#EEF2FF",
        sea: "#0F766E",
        sand: "#F4EBD0",
        ember: "#B45309"
      },
      fontFamily: {
        sans: ["ui-sans-serif", "system-ui", "PingFang SC", "sans-serif"]
      }
    }
  },
  plugins: []
};

export default config;
