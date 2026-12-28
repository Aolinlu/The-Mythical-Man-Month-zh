import DefaultTheme from 'vitepress/theme'
import './style.css'

function syncFigureTheme() {
  if (typeof document === 'undefined') return

  const isDark = document.documentElement.classList.contains('dark')

  document.querySelectorAll<HTMLImageElement>('img[src*="/figures/"]').forEach((image) => {
    const lightSource = image.dataset.lightSource || image.getAttribute('src')
    if (!lightSource) return

    image.dataset.lightSource = lightSource
    image.src = isDark
      ? lightSource.replace('/figures/', '/figures/dark/')
      : lightSource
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
