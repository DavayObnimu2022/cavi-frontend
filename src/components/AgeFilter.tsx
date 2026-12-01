import type { FormEvent } from 'react'
import { Button, Form } from 'react-bootstrap'

export interface AgeFilterValues {
  ageMin: number
  ageMax: number
}

interface AgeFilterProps {
  values: AgeFilterValues
  loading?: boolean
  onChange: (values: AgeFilterValues) => void
  onApply: () => void
}

export default function AgeFilter({
  values,
  loading = false,
  onChange,
  onApply,
}: AgeFilterProps) {
  const handleSubmit = (event: FormEvent<HTMLFormElement>) => {
    event.preventDefault()
    onApply()
  }

  return (
    <Form className="filter-card" onSubmit={handleSubmit}>
      <div className="filter-labels">
        Возраст: <span>{values.ageMin}</span> – <span>{values.ageMax}</span>
      </div>

      <div className="slider-row">
        <span className="slider-label">От</span>
        <Form.Range
          min={0}
          max={100}
          step={1}
          value={values.ageMin}
          aria-label="Минимальный возраст"
          onChange={(event) =>
            onChange({
              ...values,
              ageMin: Math.min(Number(event.target.value), values.ageMax),
            })
          }
        />
        <span className="slider-value">{values.ageMin}</span>
      </div>

      <div className="slider-row">
        <span className="slider-label">До</span>
        <Form.Range
          min={0}
          max={100}
          step={1}
          value={values.ageMax}
          aria-label="Максимальный возраст"
          onChange={(event) =>
            onChange({
              ...values,
              ageMax: Math.max(Number(event.target.value), values.ageMin),
            })
          }
        />
        <span className="slider-value">{values.ageMax}</span>
      </div>

      <div className="filter-actions">
        <Button type="submit" className="filter-btn" disabled={loading}>
          Применить
        </Button>
      </div>
    </Form>
  )
}
