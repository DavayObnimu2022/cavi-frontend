import { Button, Card } from 'react-bootstrap'
import { Link } from 'react-router-dom'

import type { PatientGroup } from '../types/patientGroup'
import PatientGroupMedia from './PatientGroupMedia'

interface PatientGroupCardProps {
  group: PatientGroup
  canDelete?: boolean
  deleting?: boolean
  onDelete?: (id: number) => void
}

export default function PatientGroupCard({
  group,
  canDelete = false,
  deleting = false,
  onDelete,
}: PatientGroupCardProps) {
  return (
    <Card className="grid-card">
      <Link to={`/feed?service=${group.id}`} className="grid-card-link">
        <PatientGroupMedia
          variant="grid"
          imageUrl={group.image_url}
          videoUrl={group.video_url}
          title={group.title}
        />
        <Card.Body className="card-info">
          <Card.Title as="h4">{group.title}</Card.Title>
          <div className="meta">
            <span>Возраст: {group.age ?? '—'}</span>
            <span className="pressure">Давление: {group.pressure ?? '—'}</span>
            <span className="likes">❤ {group.likes_count ?? 0}</span>
          </div>
        </Card.Body>
      </Link>

      {canDelete && onDelete ? (
        <Button
          type="button"
          className="grid-delete-btn"
          disabled={deleting}
          onClick={() => onDelete(group.id)}
        >
          Удалить
        </Button>
      ) : null}
    </Card>
  )
}
