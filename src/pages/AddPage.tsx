import { useEffect, useMemo, useState } from 'react'
import type { ChangeEvent, FormEvent } from 'react'
import { Alert, Button, Form } from 'react-bootstrap'
import { Link, useNavigate } from 'react-router-dom'

import {
  clearPatientGroupError,
  createPatientGroupDraft,
  deletePatientGroup,
  fetchPatientGroupDraft,
  publishPatientGroup,
} from '../slices/patientGroupsSlice'
import { useAppDispatch, useAppSelector } from '../store/hooks'
import type { PatientGroup } from '../types/patientGroup'
import { resolveMediaUrl } from '../utils/media'

interface DraftFormProps {
  draft: PatientGroup
  loading: boolean
  error: string | null
  onDelete: () => void
}

function DraftForm({ draft, loading, error, onDelete }: DraftFormProps) {
  const dispatch = useAppDispatch()
  const navigate = useNavigate()
  const [description, setDescription] = useState(draft.description)
  const [age, setAge] = useState(draft.age?.toString() ?? '')
  const [pressure, setPressure] = useState(draft.pressure?.toString() ?? '')
  const [formError, setFormError] = useState<string | null>(null)

  const imageUrl = resolveMediaUrl(draft.image_url)
  const videoUrl = resolveMediaUrl(draft.video_url)

  const handlePublish = async (event: FormEvent<HTMLFormElement>) => {
    event.preventDefault()
    setFormError(null)

    const ageNumber = Number(age)
    const pressureNumber = Number(pressure)

    if (
      !description.trim() ||
      !age.trim() ||
      !pressure.trim() ||
      !Number.isFinite(ageNumber) ||
      !Number.isFinite(pressureNumber)
    ) {
      setFormError('Заполните описание, возраст и давление.')
      return
    }

    const result = await dispatch(
      publishPatientGroup({
        id: draft.id,
        description: description.trim(),
        age: ageNumber,
        pressure: pressureNumber,
      }),
    )

    if (publishPatientGroup.fulfilled.match(result)) {
      navigate('/grid')
    }
  }

  return (
    <Form onSubmit={handlePublish}>
      <div className="draft-title">{draft.title}</div>

      <div className="draft-preview">
        {videoUrl ? (
          <video src={videoUrl} poster={imageUrl} controls muted playsInline />
        ) : imageUrl ? (
          <img src={imageUrl} alt={draft.title} />
        ) : (
          <span>Медиа не загружено</span>
        )}
      </div>

      {error ? <Alert variant="danger">{error}</Alert> : null}
      {formError ? <Alert variant="warning">{formError}</Alert> : null}

      <Alert variant="info" className="add-alert">
        Черновик создан. Заполните описание, возраст и давление, затем
        опубликуйте группу.
      </Alert>

      <Form.Group className="mb-3" controlId="addDescription">
        <Form.Label>Краткое описание</Form.Label>
        <Form.Control
          as="textarea"
          rows={3}
          maxLength={500}
          value={description}
          disabled={loading}
          onChange={(event) => setDescription(event.target.value)}
        />
      </Form.Group>

      <Form.Group className="mb-3" controlId="addAge">
        <Form.Label>Возраст, лет</Form.Label>
        <Form.Control
          type="number"
          min={0}
          max={150}
          value={age}
          disabled={loading}
          onChange={(event) => setAge(event.target.value)}
        />
      </Form.Group>

      <Form.Group className="mb-3" controlId="addPressure">
        <Form.Label>Давление, мм рт. ст.</Form.Label>
        <Form.Control
          type="number"
          min={0}
          max={300}
          value={pressure}
          disabled={loading}
          onChange={(event) => setPressure(event.target.value)}
        />
      </Form.Group>

      <Button type="submit" className="filter-btn" disabled={loading}>
        Опубликовать
      </Button>

      <Button
        type="button"
        variant="outline-danger"
        className="draft-delete-btn"
        disabled={loading}
        onClick={onDelete}
      >
        Удалить черновик
      </Button>
    </Form>
  )
}

export default function AddPage() {
  const dispatch = useAppDispatch()
  const { isAuthenticated } = useAppSelector((state) => state.user)
  const { draft, loading, error } = useAppSelector(
    (state) => state.patientGroups,
  )

  const [title, setTitle] = useState('')
  const [image, setImage] = useState<File | null>(null)
  const [video, setVideo] = useState<File | null>(null)
  const [formError, setFormError] = useState<string | null>(null)

  const imagePreview = useMemo(
    () => (image ? URL.createObjectURL(image) : null),
    [image],
  )
  const videoPreview = useMemo(
    () => (video ? URL.createObjectURL(video) : null),
    [video],
  )

  useEffect(() => {
    return () => {
      if (imagePreview) {
        URL.revokeObjectURL(imagePreview)
      }
    }
  }, [imagePreview])

  useEffect(() => {
    return () => {
      if (videoPreview) {
        URL.revokeObjectURL(videoPreview)
      }
    }
  }, [videoPreview])

  useEffect(() => {
    dispatch(clearPatientGroupError())
  }, [dispatch])

  useEffect(() => {
    if (isAuthenticated) {
      dispatch(fetchPatientGroupDraft())
    }
  }, [dispatch, isAuthenticated])

  if (!isAuthenticated) {
    return (
      <div className="add-wrapper">
        <div className="add-form">
          <div className="add-header">Добавление группы пациентов</div>
          <Alert variant="info" className="add-alert">
            Добавление доступно только авторизованным пользователям. Гость
            может просматривать ленту и плитку.
          </Alert>
          <Link
            to="/login"
            className="filter-btn btn btn-primary d-block text-center text-decoration-none"
          >
            Войти
          </Link>
          <Link to="/feed" className="add-back">
            Вернуться в ленту
          </Link>
        </div>
      </div>
    )
  }

  const handleCreate = async (event: FormEvent<HTMLFormElement>) => {
    event.preventDefault()
    setFormError(null)

    if (!title.trim() || !image || !video) {
      setFormError('Укажите название и прикрепите изображение и видео.')
      return
    }

    await dispatch(
      createPatientGroupDraft({
        title: title.trim(),
        image,
        video,
      }),
    )
  }

  const handleDeleteDraft = () => {
    if (draft && window.confirm('Удалить черновик группы пациентов?')) {
      void dispatch(deletePatientGroup(draft.id))
    }
  }

  const handleImage = (event: ChangeEvent<HTMLInputElement>) => {
    setImage(event.target.files?.[0] ?? null)
  }

  const handleVideo = (event: ChangeEvent<HTMLInputElement>) => {
    setVideo(event.target.files?.[0] ?? null)
  }

  return (
    <div className="add-wrapper">
      <div className="add-form">
        <div className="add-header">Добавление группы пациентов</div>

        {!draft ? (
          <Form onSubmit={handleCreate}>
            <Alert variant="info" className="add-alert">
              Сначала создаётся черновик: название, изображение и короткое
              видео. Затем черновик заполняется и публикуется.
            </Alert>

            {error ? <Alert variant="danger">{error}</Alert> : null}
            {formError ? <Alert variant="warning">{formError}</Alert> : null}

            <Form.Group className="mb-3" controlId="addTitle">
              <Form.Label>Название</Form.Label>
              <Form.Control
                type="text"
                value={title}
                maxLength={100}
                placeholder="Например, наблюдение при гипертензии"
                disabled={loading}
                onChange={(event) => setTitle(event.target.value)}
              />
            </Form.Group>

            <Form.Group className="mb-3" controlId="addImage">
              <Form.Label>Изображение</Form.Label>
              <Form.Control
                type="file"
                accept="image/*"
                disabled={loading}
                onChange={handleImage}
              />
              {imagePreview ? (
                <div className="file-preview">
                  <img src={imagePreview} alt="Предпросмотр изображения" />
                </div>
              ) : null}
            </Form.Group>

            <Form.Group className="mb-3" controlId="addVideo">
              <Form.Label>Короткое видео</Form.Label>
              <Form.Control
                type="file"
                accept="video/*"
                disabled={loading}
                onChange={handleVideo}
              />
              {videoPreview ? (
                <div className="file-preview">
                  <video
                    src={videoPreview}
                    controls
                    muted
                    playsInline
                    aria-label="Предпросмотр видео"
                  />
                </div>
              ) : null}
            </Form.Group>

            <Button type="submit" className="filter-btn" disabled={loading}>
              Создать черновик
            </Button>
          </Form>
        ) : (
          <DraftForm
            key={draft.id}
            draft={draft}
            loading={loading}
            error={error}
            onDelete={handleDeleteDraft}
          />
        )}

        <Link to="/feed" className="add-back">
          Вернуться в ленту
        </Link>
      </div>
    </div>
  )
}
