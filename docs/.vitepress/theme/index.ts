import DefaultTheme from 'vitepress/theme'
import { withBase } from 'vitepress'
import './style.css'

const figurePattern = /\/(fg[^/]+?)(?:\.[^/.]+)?\.svg(?:[?#].*)?$/i

function syncFigureTheme() {
  if (typeof document === 'undefined') return

  const isDark = document.documentElement.classList.contains('dark')

  document.querySelectorAll<HTMLImageElement>('img').forEach((image) => {
    const lightSource = image.dataset.lightSource || image.getAttribute('src')
    const figureMatch = lightSource?.match(figurePattern)
    if (!lightSource || !figureMatch) return

    image.dataset.lightSource = lightSource
    image.src = isDark ? withBase(`/figures/dark/${figureMatch[1]}.svg`) : lightSource
  })
}

export default {
  extends: DefaultTheme,
  enhanceApp({ router }: { router: { onAfterRouteChange?: (to: string) => void } }) {
    const refresh = () => {
      if (typeof document === 'undefined') return

      syncFigureTheme()
      requestAnimationFrame(syncFigureTheme)
    }

    router.onAfterRouteChange = refresh

    if (typeof document !== 'undefined') {
      new MutationObserver(refresh).observe(document.documentElement, {
        attributes: true,
        attributeFilter: ['class'],
      })
      refresh()
    }
  },
}
