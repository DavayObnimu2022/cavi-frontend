import { useState } from 'react'
import type { FormEvent } from 'react'
import { Alert, Button, Form } from 'react-bootstrap'
import { Link, useNavigate } from 'react-router-dom'

import { loginRequest } from '../api/auth'
import { useAppDispatch, useAppSelector } from '../store/hooks'
import {
  setAuthError,
  setAuthLoading,
  setUser,
} from '../slices/userSlice'

export default function LoginPage() {
  const dispatch = useAppDispatch()
  const navigate = useNavigate()
  const { user, isAuthenticated, loading, error } = useAppSelector(
    (state) => state.user,
  )

  const [username, setUsername] = useState('')
  const [password, setPassword] = useState('')

  const handleSubmit = async (event: FormEvent<HTMLFormElement>) => {
    event.preventDefault()

    if (!username.trim() || !password) {
      dispatch(setAuthError('Введите имя пользователя и пароль.'))
      return
    }

    dispatch(setAuthError(null))
    dispatch(setAuthLoading(true))

    try {
      await loginRequest(username.trim(), password)
      dispatch(setUser({ id: 0, username: username.trim() }))
      navigate('/grid')
    } catch {
      dispatch(setAuthError('Неверное имя пользователя или пароль.'))
    } finally {
      dispatch(setAuthLoading(false))
    }
  }

  if (isAuthenticated) {
    return (
      <div className="add-wrapper">
        <div className="add-form">
          <div className="add-header">Вход выполнен</div>
          <Alert variant="success">
            Вы вошли как <strong>{user?.username}</strong>.
          </Alert>
          <Link to="/grid" className="filter-btn btn btn-primary d-block text-center text-decoration-none">
            Перейти к плитке
          </Link>
          <Link to="/feed" className="add-back">
            Вернуться в ленту
          </Link>
        </div>
      </div>
    )
  }

  return (
    <div className="add-wrapper">
      <div className="add-form">
        <div className="add-header">Вход</div>

        <Alert variant="info" className="add-alert">
          После входа доступны добавление групп пациентов, лайки и удаление
          собственных записей.
        </Alert>

        {error ? <Alert variant="danger">{error}</Alert> : null}

        <Form onSubmit={handleSubmit}>
          <Form.Group className="mb-3" controlId="loginUsername">
            <Form.Label>Имя пользователя</Form.Label>
            <Form.Control
              type="text"
              autoComplete="username"
              value={username}
              disabled={loading}
              onChange={(event) => setUsername(event.target.value)}
            />
          </Form.Group>

          <Form.Group className="mb-3" controlId="loginPassword">
            <Form.Label>Пароль</Form.Label>
            <Form.Control
              type="password"
              autoComplete="current-password"
              value={password}
              disabled={loading}
              onChange={(event) => setPassword(event.target.value)}
            />
          </Form.Group>

          <Button type="submit" className="filter-btn" disabled={loading}>
            Войти
          </Button>
        </Form>

        <Link to="/feed" className="add-back">
          Продолжить как гость
        </Link>
      </div>
    </div>
  )
}
