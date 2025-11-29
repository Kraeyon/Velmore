module.exports = {
  content: [
    './chat/templates/**/*.html',
    './static/js/**/*.js',
  ],
  theme: {
    extend: {
      colors: {
        'velmore-gold': '#F5B800',
        'velmore-gold-dark': '#C69320',
        'velmore-dark': '#1a1a1a',
      },
      fontFamily: {
        'sans': ['Segoe UI', 'Tahoma', 'Geneva', 'Verdana', 'sans-serif'],
      },
    },
  },
  plugins: [],
}
