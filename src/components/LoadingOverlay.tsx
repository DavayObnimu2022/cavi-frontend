import { Spinner } from 'react-bootstrap'

interface LoadingOverlayProps {
  show: boolean
}

export default function LoadingOverlay({ show }: LoadingOverlayProps) {
  if (!show) {
    return null
  }

  return (
    <div className="loading-overlay" role="status" aria-live="polite">
      <Spinner animation="border" />
      <span>Загрузка…</span>
    </div>
  )
}
