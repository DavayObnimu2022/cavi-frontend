import { copyFileSync, writeFileSync } from 'node:fs'
import { resolve } from 'node:path'

const dist = resolve(process.cwd(), 'dist')

// GitHub Pages не умеет отдавать index.html для произвольных путей SPA.
// Копия index.html в 404.html позволяет открывать /cavi-frontend/grid и т.п.
copyFileSync(resolve(dist, 'index.html'), resolve(dist, '404.html'))

// Отключаем обработку Jekyll, чтобы файлы вида _... не игнорировались.
writeFileSync(resolve(dist, '.nojekyll'), '')

console.log('postbuild: created dist/404.html and dist/.nojekyll')
