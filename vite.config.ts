import { existsSync, readFileSync } from 'node:fs'
import { resolve } from 'node:path'
import react from '@vitejs/plugin-react'
import { defineConfig } from 'vite'

const repoName = 'cavi-frontend'

export default defineConfig(({ mode }) => {
  const certKey = resolve(process.cwd(), 'cert.key')
  const certCrt = resolve(process.cwd(), 'cert.crt')
  const https =
    existsSync(certKey) && existsSync(certCrt)
      ? {
          key: readFileSync(certKey),
          cert: readFileSync(certCrt),
        }
      : undefined

  return {
    base: mode === 'production' ? `/${repoName}/` : '/',
    plugins: [react()],
    server: {
      host: true,
      https,
      proxy: {
        '/api': {
          target: 'http://127.0.0.1:8000',
          changeOrigin: true,
        },
        '/static': {
          target: 'http://127.0.0.1:8000',
          changeOrigin: true,
        },
        '/media': {
          target: 'http://127.0.0.1:9000',
          changeOrigin: true,
          rewrite: (path) => path.replace(/^\/media/, ''),
        },
      },
    },
    preview: {
      host: true,
      https,
    },
  }
})
