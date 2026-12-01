import { Badge, Button } from 'react-bootstrap'
import { Link } from 'react-router-dom'

import type { PatientGroup } from '../types/patientGroup'
import PatientGroupMedia from './PatientGroupMedia'
import { AgeIcon, ArrowRightIcon, HeartIcon, PulseIcon, SoundIcon } from './icons'

interface PatientGroupFeedCardProps {
  group: PatientGroup
  onLike: () => void
  onNext: () => void
}

export default function PatientGroupFeedCard({
  group,
  onLike,
  onNext,
}: PatientGroupFeedCardProps) {
  const liked = Boolean(group.is_liked)
  const likes = group.likes_count ?? 0

  return (
    <article className="feed-card">
      <div className="video-wrapper">
        <PatientGroupMedia
          key={group.id}
          variant="feed"
          imageUrl={group.image_url}
          videoUrl={group.video_url}
          title={group.title}
        />

        <div className="video-top-left">
          <span className="cavi-dot">●</span>
          <span className="cavi-logo">CAVI Мониторинг</span>
        </div>

        <div className="video-top-right">
          <SoundIcon className="sound-icon" />
        </div>

        <div className="feed-actions">
          <div className="feed-params">
            <Badge className="feed-chip">
              <AgeIcon />
              <span className="feed-chip-text">
                <span className="chip-val">{group.age ?? '—'}</span>
                <span className="chip-unit">лет</span>
              </span>
            </Badge>
            <Badge className="feed-chip">
              <PulseIcon />
              <span className="feed-chip-text">
                <span className="chip-val">{group.pressure ?? '—'}</span>
                <span className="chip-unit">мм рт. ст.</span>
              </span>
            </Badge>
          </div>

          <Button
            type="button"
            className={liked ? 'action-circle liked' : 'action-circle'}
            onClick={onLike}
            aria-label={liked ? 'Убрать лайк' : 'Поставить лайк'}
          >
            <HeartIcon className="heart" />
            <span className="likes-num">{likes}</span>
          </Button>

          <Button
            type="button"
            className="action-circle"
            onClick={onNext}
            aria-label="Следующая группа пациентов"
          >
            <ArrowRightIcon className="arrow" />
          </Button>
        </div>

        <div className="feed-bottom">
          <div className="feed-title">{group.title}</div>
          <div className="feed-desc">{group.description}</div>
          <Link to="/grid" className="feed-more">
            Ещё
          </Link>
        </div>
      </div>
    </article>
  )
}
