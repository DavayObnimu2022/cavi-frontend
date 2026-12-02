import { useEffect } from 'react'
import { Alert } from 'react-bootstrap'
import { useNavigate, useSearchParams } from 'react-router-dom'

import PatientGroupFeedCard from '../components/PatientGroupFeedCard'
import {
  fetchPatientGroupFeed,
  setPatientGroupLike,
} from '../slices/patientGroupsSlice'
import { useAppDispatch, useAppSelector } from '../store/hooks'

export default function FeedPage() {
  const dispatch = useAppDispatch()
  const navigate = useNavigate()
  const [searchParams] = useSearchParams()
  const requestedId = searchParams.get('service')

  const { feedItem, source, loading, error } = useAppSelector(
    (state) => state.patientGroups,
  )
  const { isAuthenticated } = useAppSelector((state) => state.user)

  useEffect(() => {
    const id = requestedId ? Number(requestedId) : undefined
    dispatch(fetchPatientGroupFeed(id ? { id } : {}))
  }, [dispatch, requestedId])

  useEffect(() => {
    document.title = feedItem ? `${feedItem.title} — CAVI` : 'Лента — CAVI'
  }, [feedItem])

  if (!feedItem) {
    return (
      <div className="feed-wrapper">
        {error ? (
          <Alert variant="danger" className="source-alert">
            {error}
          </Alert>
        ) : (
          <p className="empty-state">
            {loading ? 'Загрузка ленты…' : 'Нет опубликованных групп пациентов'}
          </p>
        )}
      </div>
    )
  }

  const handleLike = () => {
    if (!isAuthenticated) {
      navigate('/login')
      return
    }

    void dispatch(
      setPatientGroupLike({
        id: feedItem.id,
        like: !feedItem.is_liked,
      }),
    )
  }

  return (
    <div className="feed-wrapper">
      {import.meta.env.DEV && source === 'mock' ? (
        <Alert variant="warning" className="source-alert">
          Бэкенд недоступен — показаны демонстрационные данные для гостя.
        </Alert>
      ) : null}

      {error ? (
        <Alert variant="danger" className="source-alert">
          {error}
        </Alert>
      ) : null}

      <PatientGroupFeedCard
        group={feedItem}
        onLike={handleLike}
        onNext={() =>
          void dispatch(
            fetchPatientGroupFeed({ id: feedItem.id, next: true }),
          )
        }
      />
    </div>
  )
}
