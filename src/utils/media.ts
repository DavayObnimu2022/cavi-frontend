const MEDIA_ORIGINS = ['http://localhost:9000', 'http://127.0.0.1:9000']

export function resolveMediaUrl(url?: string | null) {
  if (!url) {
    return undefined
  }

  for (const origin of MEDIA_ORIGINS) {
    if (url.startsWith(origin)) {
      return url.slice(origin.length).replace(/^\/?/, '/media/')
    }
  }

  return url
}
