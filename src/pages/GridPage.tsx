import { useEffect } from 'react'
import { Alert, Col, Row } from 'react-bootstrap'

import AgeFilter from '../components/AgeFilter'
import PatientGroupCard from '../components/PatientGroupCard'
import { setAgeRange } from '../slices/filterSlice'
import {
  deletePatientGroup,
  fetchPatientGroups,
} from '../slices/patientGroupsSlice'
import { useAppDispatch, useAppSelector } from '../store/hooks'

export default function GridPage() {
  const dispatch = useAppDispatch()
  const { ageMin, ageMax } = useAppSelector((state) => state.filter)
  const { items, source, loading, error } = useAppSelector(
    (state) => state.patientGroups,
  )
  const { isAuthenticated } = useAppSelector((state) => state.user)

  useEffect(() => {
    dispatch(fetchPatientGroups())
  }, [dispatch])

  const handleDelete = (id: number) => {
    if (window.confirm('Удалить эту группу пациентов?')) {
      void dispatch(deletePatientGroup(id))
    }
  }

  return (
    <div className="grid-page">
      <div className="grid-header">
        <h3>Плитка</h3>
        <span className="grid-count">{items.length} групп</span>
      </div>

      <AgeFilter
        values={{ ageMin, ageMax }}
        loading={loading}
        onChange={(values) => dispatch(setAgeRange(values))}
        onApply={() => dispatch(fetchPatientGroups())}
      />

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

      <div className="grid-scroll-area">
        {items.length === 0 ? (
          <p className="empty-state">
            {loading
              ? 'Загрузка групп пациентов…'
              : 'Нет групп пациентов по выбранным фильтрам'}
          </p>
        ) : (
          <Row
            xs={2}
            sm={2}
            md={3}
            lg={4}
            xl={5}
            className="g-3 grid-container"
          >
            {items.map((group) => (
              <Col key={group.id}>
                <PatientGroupCard
                  group={group}
                  canDelete={isAuthenticated && group.is_creator === 1}
                  deleting={loading}
                  onDelete={handleDelete}
                />
              </Col>
            ))}
          </Row>
        )}
      </div>
    </div>
  )
}
