Н# Лабораторная работа № 6

## Завершение интерфейса пользователя в React

### Тема: CAVI-мониторинг — группы пациентов

---

## 1. Цель работы

Цель — завершить клиентское приложение CAVI на React и связать его с реальным
REST API. В ходе работы требовалось:

- вынести фильтры и состояние авторизации в Redux Toolkit;
- получать данные предметной области через axios, сгенерированный по OpenAPI
  клиент и `redux-thunk`;
- реализовать добавление, публикацию, удаление и лайки групп пациентов;
- обеспечить работу гостя на демонстрационных данных при недоступном бэкенде;
- решить проблему CORS через прокси Vite, включая проксирование медиафайлов
  MinIO;
- показывать блокирующую анимацию загрузки;
- включить Redux DevTools и подготовить документацию.

---

## 2. Тема и принятые допущения

В формулировке лабораторной работы используется общее слово «услуги». В
реальном проекте CAVI и в REST API используется сущность **«группа пациентов»**
(`patient_groups`). Поэтому во всём интерфейсе, слайсах, thunk-функциях и
документации используется предметная область «группы пациентов», а не
абстрактные услуги.

Фильтрация в этой предметной области выполняется по возрасту пациента. В
Redux хранятся значения `ageMin` и `ageMax`, а в API они передаются как
`age_min` и `age_max`.

Моковые данные разрешены только гостю и только при недоступном бэкенде. Если
пользователь авторизован, ошибка API показывается как ошибка, а не подменяется
демонстрационными данными.

---

## 3. Архитектура решения

```text
Браузер
  React SPA (Vite, порт 5173)
        |
        |  /api, /static, /media
        v
  Vite dev server (proxy)
        |
        +----------------------> FastAPI (127.0.0.1:8000)
        |                              |
        |                              +--> PostgreSQL
        |                              +--> Redis (сессии)
        |                              +--> MinIO (изображения и видео)
        |
        +----------------------> MinIO (127.0.0.1:9000)
```

Поток данных при запросе списка групп:

```text
GridPage
  -> dispatch(fetchPatientGroups())
  -> createAsyncThunk
  -> api.api.apiListPatientGroupsApiPatientGroupsGet(...)
  -> axios (withCredentials: true)
  -> Vite proxy /api
  -> FastAPI
  -> extraReducers обновляют Redux
  -> useSelector перерисовывает компонент
```

Такое разделение позволяет компонентам не работать с axios напрямую:
компонент отправляет действие, thunk выполняет запрос, а слайс централизованно
обновляет состояние, загрузку и ошибку.

---

## 4. Установка зависимостей и запуск

### 4.1. Frontend

```bash
npm install
npm install axios react-redux @reduxjs/toolkit
npm install -D swagger-typescript-api
```

В проекте уже используются React 19, TypeScript, Vite, React-Bootstrap и
React Router.

### 4.2. Backend

Бэкенд расположен отдельно и запускается по своему README:

```bash
cd C:\Users\davay\OneDrive\Desktop\cavi
docker compose up -d
python main.py
```

Проверка:

```text
Swagger UI: http://127.0.0.1:8000/docs
OpenAPI:    http://127.0.0.1:8000/openapi.json
```

Для работы нужны PostgreSQL, Redis и MinIO. В текущем окружении использовались
контейнеры:

| Контейнер | Порт |
|---|---|
| `cavi_postgres` | `5433` |
| `cavi_redis` | `6379` |
| `cavi_minio` | `9000`, `9001` |
| `cavi_adminer` | `8081` |

### 4.3. Генерация API-клиента

```bash
npm run generate-api
```

Скрипт `scripts/generate-api.mjs` обращается к
`http://127.0.0.1:8000/openapi.json` и создаёт `src/api/Api.ts`. Бэкенд должен
быть запущен до генерации.

### 4.4. Запуск frontend

```bash
npm run dev
```

Приложение доступно по адресу `http://127.0.0.1:5173`.

### 4.5. Проверки

```bash
npm run typecheck
npm run lint
npm run build
```

Все три команды должны завершаться без ошибок. `oxlint` не должен выдавать
предупреждений.

---

## 5. Генерация клиента по OpenAPI

### 5.1. Зачем нужен сгенерированный клиент

Ручное описание каждого запроса приводит к расхождению с бэкендом: меняются
пути, имена полей, форматы тела запроса. Генерация из OpenAPI даёт единый
источник истины и типы ответов.

Скрипт генерации:

```js
// scripts/generate-api.mjs
import { resolve } from 'node:path'
import { generateApi } from 'swagger-typescript-api'

await generateApi({
  fileName: 'Api.ts',
  output: resolve(process.cwd(), './src/api'),
  url: 'http://127.0.0.1:8000/openapi.json',
  httpClientType: 'axios',
  extractRequestParams: true,
  sortTypes: true,
  sortRoutes: true,
  cleanOutput: false,
})
```

Параметр `httpClientType: 'axios'` создаёт клиент на axios, поэтому
сгенерированный код использует тот же транспорт, что и остальное приложение.
`cleanOutput: false` не удаляет соседние файлы (`index.ts`, `auth.ts`).

Сгенерированный файл начинается со служебных комментариев и `// @ts-nocheck`.
Это стандартное поведение генератора; файл не редактируется вручную.

### 5.2. Используемые методы

| Действие | Метод сгенерированного клиента |
|---|---|
| Список групп с фильтром | `api.api.apiListPatientGroupsApiPatientGroupsGet` |
| Лента | `api.api.apiFeedApiPatientGroupsFeedGet` |
| Черновик | `api.api.apiGetDraftApiPatientGroupsDraftGet` |
| Создание черновика | `api.api.apiCreatePatientGroupApiPatientGroupsPost` |
| Публикация | `api.api.apiUpdateApiPatientGroupsServiceIdPut` |
| Удаление | `api.api.apiDeleteApiPatientGroupsServiceIdDelete` |
| Лайк | `api.api.apiLikeApiPatientGroupsServiceIdLikePost` |

Авторизация намеренно не используется из сгенерированного клиента: по заданию
вход и выход должны выполняться вручную через axios.

---

## 6. Redux Toolkit

### 6.1. Store

```ts
// src/store/store.ts
import { configureStore } from '@reduxjs/toolkit'

import filterReducer from '../slices/filterSlice'
import patientGroupsReducer from '../slices/patientGroupsSlice'
import userReducer from '../slices/userSlice'

export const store = configureStore({
  reducer: {
    filter: filterReducer,
    patientGroups: patientGroupsReducer,
    user: userReducer,
  },
  middleware: (getDefaultMiddleware) =>
    getDefaultMiddleware({
      serializableCheck: {
        ignoredActions: ['patientGroups/createPatientGroupDraft/pending'],
      },
    }),
  devTools: true,
})
```

`devTools: true` включает Redux DevTools. Исключение для
`createPatientGroupDraft/pending` нужно потому, что в action попадают объекты
`File` (изображение и видео), а стандартная проверка сериализуемости считает
их несериализуемыми. Игнорируется только это действие, а не вся проверка.

### 6.2. Слайс фильтра

```ts
// src/slices/filterSlice.ts
export const initialFilterState = {
  ageMin: 0,
  ageMax: 100,
}

const filterSlice = createSlice({
  name: 'filter',
  initialState: initialFilterState,
  reducers: {
    setAgeMin(state, action) {
      state.ageMin = Math.min(action.payload, state.ageMax)
    },
    setAgeMax(state, action) {
      state.ageMax = Math.max(action.payload, state.ageMin)
    },
    setAgeRange(state, action) {
      state.ageMin = Math.min(action.payload.ageMin, action.payload.ageMax)
      state.ageMax = Math.max(action.payload.ageMin, action.payload.ageMax)
    },
    resetFilter() {
      return initialFilterState
    },
  },
})
```

`setAgeRange` нужен для согласованного изменения двух ползунков. `resetFilter`
вызывается при выходе, чтобы после смены пользователя фильтр не оставался от
предыдущей сессии.

### 6.3. Слайс пользователя

```ts
// src/slices/userSlice.ts
const userSlice = createSlice({
  name: 'user',
  initialState: {
    user: null,
    isAuthenticated: false,
    loading: false,
    error: null,
  },
  reducers: {
    setUser(state, action) {
      state.user = action.payload
      state.isAuthenticated = true
      state.error = null
    },
    clearUser(state) {
      state.user = null
      state.isAuthenticated = false
      state.loading = false
      state.error = null
    },
    setAuthLoading(state, action) {
      state.loading = action.payload
    },
    setAuthError(state, action) {
      state.error = action.payload
    },
  },
})
```

Важное следствие: Redux хранит только состояние текущей вкладки. После F5
пользователь снова считается гостем, хотя HttpOnly-cookie `session_id` остаётся
в браузере. Это соответствует требованию лабораторной работы.

### 6.4. Слайс групп пациентов и thunk-функции

Состояние:

```ts
interface PatientGroupsState {
  items: PatientGroup[]
  feedItem: PatientGroup | null
  draft: PatientGroup | null
  source: 'api' | 'mock' | null
  loading: boolean
  error: string | null
}
```

Thunk-функции:

| Thunk | Назначение |
|---|---|
| `fetchPatientGroups` | список для плитки с `age_min` и `age_max` |
| `fetchPatientGroupFeed` | текущая группа для ленты, переход к следующей |
| `fetchPatientGroupDraft` | загрузка черновика авторизованного пользователя |
| `createPatientGroupDraft` | multipart-загрузка названия, изображения и видео |
| `publishPatientGroup` | публикация черновика |
| `deletePatientGroup` | мягкое удаление своей группы |
| `setPatientGroupLike` | установка или снятие лайка |

Пример thunk для списка:

```ts
export const fetchPatientGroups = createAsyncThunk<
  ListPayload,
  void,
  { state: RootState; rejectValue: string }
>(
  'patientGroups/fetchPatientGroups',
  async (_, { getState, rejectWithValue }) => {
    const state = getState()

    try {
      const response = await api.api.apiListPatientGroupsApiPatientGroupsGet({
        age_min: state.filter.ageMin,
        age_max: state.filter.ageMax,
      })

      return { items: response.data, source: 'api' }
    } catch (error) {
      if (!state.user.isAuthenticated) {
        const items = patientGroupsMock.filter((group) => {
          const age = group.age ?? 0
          return age >= state.filter.ageMin && age <= state.filter.ageMax
        })

        return { items, source: 'mock' }
      }

      return rejectWithValue(
        getErrorMessage(error, 'Не удалось загрузить список групп пациентов'),
      )
    }
  },
)
```

Thunk получает доступ к `filter` и `user` через `getState()`. Это позволяет
принимать решение о fallback в одном месте, а не в компоненте.

`extraReducers` обрабатывают `pending`, `fulfilled` и `rejected`. Общий matcher
включает индикатор загрузки для всех запросов предметной области:

```ts
.addMatcher(
  isAnyOf(
    fetchPatientGroups.pending,
    fetchPatientGroupFeed.pending,
    fetchPatientGroupDraft.pending,
    createPatientGroupDraft.pending,
    publishPatientGroup.pending,
    deletePatientGroup.pending,
    setPatientGroupLike.pending,
  ),
  (state) => {
    state.loading = true
    state.error = null
  },
)
```

---

## 7. Axios

### 7.1. Единый экземпляр для предметной области

```ts
// src/api/index.ts
import axios from 'axios'
import type { AxiosRequestTransformer } from 'axios'
import { Api } from './Api'

const defaultTransformRequest = axios.defaults.transformRequest as
  | AxiosRequestTransformer[]
  | undefined

const formDataTransformRequest: AxiosRequestTransformer = (data, headers) => {
  if (typeof FormData !== 'undefined' && data instanceof FormData) {
    headers.delete('Content-Type')
  }

  return data
}

export const api = new Api({
  baseURL: '/',
  withCredentials: true,
  headers: {
    Accept: 'application/json',
  },
  transformRequest: [
    formDataTransformRequest,
    ...(defaultTransformRequest ?? []),
  ],
})
```

Почему нужен `formDataTransformRequest`:

- сгенерированный клиент для `POST /api/patient_groups` выставляет
  `Content-Type: multipart/form-data` без boundary;
- браузер должен сам добавить boundary;
- transform удаляет заголовок, после чего браузер формирует корректный
  multipart-запрос.

`withCredentials: true` обязателен, чтобы браузер отправлял HttpOnly-cookie
`session_id` на `/api`.

### 7.2. Авторизация вручную

```ts
// src/api/auth.ts
import axios from 'axios'

const authClient = axios.create({
  baseURL: '/',
  withCredentials: true,
  headers: { Accept: 'application/json' },
})

export async function loginRequest(username: string, password: string) {
  await authClient.post(
    '/api/auth/login',
    new URLSearchParams({ username, password }),
  )
}

export async function logoutRequest() {
  await authClient.post('/api/auth/logout')
}
```

`URLSearchParams` формирует `application/x-www-form-urlencoded`, который
ожидает FastAPI. Логин и выход не используют `createAsyncThunk` и
сгенерированный клиент — это прямое требование задания.

После успешного логина в Redux сохраняется введённый `username` с `id: 0`:
бэкенд возвращает только `{"session": "..."}`, а не объект пользователя. Для
отображения имени этого достаточно. Видимость удаления определяется не
локальным `id`, а полем `is_creator`, которое возвращает бэкенд.

### 7.3. Медиафайлы

Бэкенд возвращает ссылки MinIO вида
`http://localhost:9000/img/patient_img_....jpg`. В dev-режиме браузер не должен
ходить напрямую на MinIO, поэтому `src/utils/media.ts` преобразует такой URL в
`/media/img/...`. Vite проксирует `/media` на MinIO.

Для старых записей бэкенд может вернуть `/static/img/default.jpg`. Этот путь
проксируется на FastAPI через правило `/static`.

---

## 8. Прокси Vite и решение CORS

```ts
// vite.config.ts
server: {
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
}
```

Без прокси браузер обращается к `127.0.0.1:5173` и `127.0.0.1:8000` как к
разным origin. Для запросов с cookie это требует CORS, `credentials` и
разрешения конкретного origin. Прокси делает запросы same-origin: браузер
видит только `5173`, а Vite пересылает их на бэкенд и MinIO.

Это одновременно решает две задачи:

1. Cookie `session_id` отправляется без CORS-сложностей.
2. Изображения и видео MinIO загружаются через тот же origin, что и SPA.

---

## 9. Реализованный интерфейс

### 9.1. Маршруты

| Маршрут | Страница | Доступ |
|---|---|---|
| `/feed` | лента | гость и пользователь |
| `/grid` | плитка | гость и пользователь |
| `/add` | добавление | только авторизованный |
| `/login` | вход | гость |

### 9.2. Лента

- Показывает одну группу пациентов с изображением, видео, возрастом,
  давлением, описанием и количеством лайков.
- Кнопка «Ещё» запрашивает следующую группу через
  `fetchPatientGroupFeed({ id, next: true })`.
- Лайк для гостя переводит на страницу входа.
- Лайк для авторизованного пользователя вызывает
  `setPatientGroupLike` и обновляет счётчик и состояние кнопки.

### 9.3. Плитка

- Загружает список через `fetchPatientGroups`.
- Фильтр возраста хранится в Redux, а не в локальном состоянии страницы.
- Кнопка «Применить» отправляет текущие `ageMin` и `ageMax` в API.
- Для своей группы показывается кнопка удаления. Она появляется по
  `is_creator === 1`, а не по локальному `id`.
- Удаление вызывает `DELETE`, после успеха группа исчезает из Redux.

### 9.4. Добавление и публикация

Процесс состоит из двух шагов, как в API:

1. `POST /api/patient_groups` с `title`, `image`, `video` создаёт черновик
   (`status=draft`).
2. `PUT /api/patient_groups/{id}` с `description`, `age`, `pressure`
   публикует его (`status=published`).

В интерфейсе это две формы: создание черновика и заполнение черновика. После
публикации выполняется переход на `/grid`. Удалить черновик можно отдельной
кнопкой.

### 9.5. Вход и выход

- Вход: `POST /api/auth/login`, затем `setUser` и переход на `/grid`.
- Выход: `POST /api/auth/logout`, `clearUser`, `resetFilter`, переход на
  `/feed`.
- В меню при авторизации отображаются имя пользователя и кнопка «Выход».
- После F5 Redux сбрасывается, интерфейс снова гостевой, но HttpOnly-cookie
  остаётся.

### 9.6. Блокирующая загрузка

`LoadingOverlay` показывается при `patientGroups.loading` или
`user.loading`. Он перекрывает весь экран полупрозрачным слоем, поэтому кнопки
и поля недоступны до завершения запроса. Это исключает повторную отправку
формы и повторные лайки.

### 9.7. Демонстрационные данные

Моковые группы лежат в `src/collections/patientGroups.ts`. Fallback
срабатывает только в двух условиях одновременно:

- пользователь не авторизован;
- запрос к API завершился ошибкой.

В этом случае показывается предупреждение
«Бэкенд недоступен — показаны демонстрационные данные для гостя».
Для авторизованного пользователя ошибка выводится как ошибка, потому что
подмена данных могла бы скрыть проблему с сессией или правами доступа.

---

## 10. Проверка работы

### 10.1. Автоматические проверки

```bash
npm run typecheck
npm run lint
npm run build
```

Результат: ошибок нет, предупреждений линтера нет, production-сборка
создаётся.

### 10.2. Проверенные сценарии

Проверка выполнялась на запущенном бэкенде с тестовым пользователем
`demo` / `demo123`.

| Сценарий | Результат |
|---|---|
| Вход через форму | выполнен, в меню появилось имя `demo` |
| Загрузка плитки после входа | 13 опубликованных групп |
| Создание черновика с изображением и видео | `201 Created`, `status=draft` |
| Публикация черновика | `status=published`, карточка появилась в плитке |
| Лайк в ленте | счётчик увеличился, кнопка перешла в состояние `liked` |
| Удаление своей группы | карточка исчезла, количество уменьшилось |
| Выход | имя исчезло, снова отображается «Вход» |
| F5 после входа | интерфейс гостевой, cookie `session_id` осталась |
| Ошибка API у гостя | показаны mock-данные и предупреждение |
| Ошибка API у пользователя | показана ошибка, mock не подставлен |

### 10.3. Проверка через Postman

1. Выполнить `POST /api/auth/login` с form-data `username=demo`,
   `password=demo123`.
2. Скопировать `session_id` из `Set-Cookie` или DevTools → Application →
   Cookies.
3. Передавать заголовок `Cookie: session_id=<значение>` в запросах
   `GET /api/patient_groups`, `POST /api/patient_groups` и других.
4. Убедиться, что для созданных пользователем групп `is_creator = 1`.

Это же значение можно увидеть в браузере: после F5 интерфейс гостевой, но
cookie остаётся, поэтому запросы через Postman продолжают выполняться от
имени пользователя.

### 10.4. Скриншоты

Скриншоты лежат в `docs/assets/lab6/`.

#### Вход

![Страница входа](assets/lab6/00-login.png)

#### Плитка авторизованного пользователя

![Плитка после входа](assets/lab6/01-grid-auth.png)

#### Создание черновика

![Форма добавления](assets/lab6/08-add-create.png)

#### Заполнение и публикация черновика

![Черновик](assets/lab6/02-add-draft.png)

#### Опубликованная группа в плитке

![Плитка после публикации](assets/lab6/03-grid-published.png)

#### Лайк в ленте

![Лента с лайком](assets/lab6/04-feed-liked.png)

#### Гость после выхода

![Лента гостя](assets/lab6/05-feed-guest-after-logout.png)

#### Mock-данные при недоступном бэкенде

![Лента на mock-данных](assets/lab6/06-feed-mock.png)

![Плитка на mock-данных](assets/lab6/07-grid-mock.png)

---

## 11. Порядок показа на защите

Рекомендуемый порядок соответствует требованию лабораторной работы:

1. **Гость на mock-данных.** Остановить бэкенд, открыть `/feed` и `/grid`,
   показать предупреждение и демонстрационные группы.
2. **Четыре страницы с бэкендом.** Запустить бэкенд, показать ленту, плитку,
   добавление и вход.
3. **Изменения в БД видны во frontend.** Создать и опубликовать группу,
   обновить плитку, показать новую карточку.
4. **Авторизация и F5.** Войти, обновить страницу: интерфейс снова гостевой,
   но cookie `session_id` осталась.
5. **Postman.** Использовать cookie из браузера, показать плитку с
   `is_creator=1`.
6. **Redux DevTools и код.** Показать состояния `filter`, `user`,
   `patientGroups`, действия thunk и axios в сгенерированном клиенте.
7. **Сеть.** В Network показать запросы через `/api` и изображения через
   `/media`, то есть работу прокси.

---

## 12. Use-case диаграмма интерфейса

```mermaid
flowchart LR
  Guest((Гость))
  User((Авторизованный<br/>пользователь))

  subgraph SPA["React SPA CAVI"]
    UC1([Просмотр ленты])
    UC2([Просмотр плитки])
    UC3([Фильтрация по возрасту])
    UC4([Вход])
    UC5([Просмотр mock-данных])
    UC6([Добавление группы])
    UC7([Создание черновика])
    UC8([Публикация группы])
    UC9([Лайк группы])
    UC10([Удаление своей группы])
    UC11([Выход])
  end

  Guest --> UC1
  Guest --> UC2
  Guest --> UC3
  Guest --> UC4
  Guest --> UC9
  Guest --> UC5

  User --> UC1
  User --> UC2
  User --> UC3
  User --> UC6
  User --> UC9
  User --> UC10
  User --> UC11

  UC6 -.->|include| UC7
  UC7 -.->|include| UC8
  UC4 -.->|после входа| UC2
  UC11 -.->|сброс фильтра| UC1
  UC5 -.->|только при ошибке API| Guest
```

Пояснение:

- гость может просматривать ленту, плитку, фильтровать по возрасту, пытаться
  поставить лайк (будет перенаправлен на вход) и видеть mock-данные при
  недоступном бэкенде;
- авторизованный пользователь дополнительно добавляет, публикует, лайкает и
  удаляет свои группы;
- добавление включает создание черновика и публикацию;
- выход сбрасывает фильтр и возвращает гостевой режим.

---

## 13. Ответы на контрольные вопросы

### 13.1. Что такое reducer, store и middleware в Redux Toolkit?

**Store** — централизованное хранилище состояния приложения. В нём находятся
срезы `filter`, `user` и `patientGroups`.

**Reducer** — чистая функция, которая получает текущее состояние и действие и
возвращает новое состояние. В Redux Toolkit редьюсеры создаются через
`createSlice`; внутри можно мутировать состояние благодаря Immer.

**Middleware** — слой между `dispatch` и reducer. Он может перехватывать
действия, выполнять побочные эффекты и передавать действие дальше. В проекте
используется `redux-thunk` (входит в стандартную настройку Toolkit) для
асинхронных запросов. Также настроен `serializableCheck`, который проверяет,
что в действиях нет несериализуемых значений.

### 13.2. Зачем нужен axios?

Axios даёт единый HTTP-клиент с:

- базовым URL и общими заголовками;
- `withCredentials` для cookie;
- удобной обработкой ошибок (`axios.isAxiosError`);
- преобразованием `FormData` и `URLSearchParams`;
- возможностью подключать interceptors;
- поддержкой отмены запросов и таймаутов.

В проекте axios используется и напрямую для авторизации, и внутри
сгенерированного клиента для предметных запросов.

### 13.3. Почему не используется localStorage для авторизации?

В проекте авторизация основана на HttpOnly-cookie `session_id`. Такую cookie
нельзя прочитать из JavaScript, что снижает риск кражи токена через XSS.

`localStorage` доступен любому JavaScript на странице. Если хранить там токен,
успешная XSS-атака сможет его прочитать. Кроме того, `localStorage` не
привязан к HTTP-сессии и требует ручной очистки.

Redux хранит только данные текущей вкладки и сбрасывается при перезагрузке.
Серверная сессия при этом остаётся в Redis, а cookie — в браузере. Именно это
демонстрируется после F5.

### 13.4. Что такое CORS и как прокси решает проблему?

CORS — механизм браузера, который запрещает чтение ответа с другого origin,
если сервер не разрешил это специальными заголовками. Для запросов с cookie
нужны одновременно:

- `Access-Control-Allow-Origin` с конкретным origin;
- `Access-Control-Allow-Credentials: true`;
- `withCredentials` на клиенте.

В dev-режиме вместо настройки CORS используется reverse proxy Vite. Браузер
обращается к `http://127.0.0.1:5173/api/...`, то есть к тому же origin, а Vite
пересылает запрос на `http://127.0.0.1:8000/api/...`. Для браузера это
same-origin, поэтому CORS-проверка не применяется, а cookie отправляется
нормально.

В production аналогичную роль выполняет nginx или другой reverse proxy.

### 13.5. Что такое BFF и GraphQL?

**BFF (Backend for Frontend)** — отдельный слой бэкенда, ориентированный на
конкретный клиент. Он агрегирует несколько внутренних сервисов, приводит
данные к удобному для интерфейса виду и скрывает детали домена.

**GraphQL** — язык запросов к API, при котором клиент сам описывает нужные
поля и связи. Это уменьшает over-fetching и under-fetching, но добавляет
сложность: схему, резолверы, кэширование и защиту от тяжёлых запросов.

В лабораторной работе используется готовый REST API, поэтому BFF и GraphQL не
внедрялись: для четырёх страниц и одной сущности достаточно REST.

### 13.6. Чем отличаются SPA, SSR, SSG и Next.js?

- **SPA** — приложение загружается один раз, дальше маршрутизацией управляет
  JavaScript. Так работает текущий Vite-проект.
- **SSR** — HTML формируется на сервере для каждого запроса. Это ускоряет
  первую отрисовку и улучшает SEO, но требует серверного runtime.
- **SSG** — HTML генерируется заранее на этапе сборки. Подходит для
  статического контента.
- **Next.js** — React-фреймворк, который поддерживает SSR, SSG, ISR и
  серверные компоненты.

Для личного кабинета с авторизацией и динамическими данными SPA проще:
данные всё равно загружаются после входа, а SEO не требуется. Next.js был бы
оправдан при необходимости SSR или публичных SEO-страниц.

### 13.7. Что такое FSD?

**FSD (Feature-Sliced Design)** — архитектурная методология, которая делит
код на слои: `app`, `pages`, `widgets`, `features`, `entities`, `shared`.
Внутри слоёв код группируется по бизнес-смыслам, а импорты разрешены только
сверху вниз.

Текущая структура небольшая и близка к FSD:

- `pages` — страницы;
- `components` — переиспользуемые блоки;
- `slices` — состояние;
- `api`, `utils`, `types`, `collections` — общий слой.

При росте проекта логично выделить `entities/patient-group` и
`features/auth`, `features/like`, `features/add-patient-group`, но для
лабораторной работы дробление было бы избыточным.

---

## 14. Вывод

В ходе лабораторной работы интерфейс CAVI был полностью связан с REST API.
Фильтры и авторизация вынесены в Redux Toolkit, предметные запросы выполняются
через axios, сгенерированный по OpenAPI клиент и `redux-thunk`. Реализованы
создание черновика, публикация, лайки и удаление групп пациентов, гостевой
режим с mock-данными, блокирующая загрузка и Redux DevTools.

Проблема CORS решена через прокси Vite для API, статических файлов и MinIO.
Авторизация использует HttpOnly-cookie и серверную сессию Redis, поэтому
Redux после F5 сбрасывается в гостя, а сессия остаётся. Все проверки
`typecheck`, `lint` и `build` проходят, а сценарии проверены на реальном
бэкенде.

---

## Приложение А. Основные файлы

```text
src/
  api/
    Api.ts                  сгенерированный клиент OpenAPI
    auth.ts                 ручной вход и выход через axios
    index.ts                экземпляр axios, withCredentials, FormData
  collections/
    patientGroups.ts        mock-данные для гостя
  components/
    AgeFilter.tsx           фильтр возраста
    AppLayout.tsx           каркас, меню, выход, overlay
    LoadingOverlay.tsx      блокирующая загрузка
    PatientGroupCard.tsx    карточка плитки и удаление
    PatientGroupFeedCard.tsx карточка ленты и лайк
    PatientGroupMedia.tsx   изображение или видео
  pages/
    AddPage.tsx             создание и публикация
    FeedPage.tsx            лента
    GridPage.tsx            плитка
    LoginPage.tsx           вход
  slices/
    filterSlice.ts          ageMin, ageMax, reset
    patientGroupsSlice.ts   thunk-функции и данные
    userSlice.ts            авторизация
  store/
    store.ts                configureStore
    hooks.ts                useAppDispatch, useAppSelector
  types/
    patientGroup.ts         типы предметной области
  utils/
    media.ts                URL MinIO -> /media
  App.tsx
  main.tsx
```

## Приложение Б. Основные команды

```bash
npm run generate-api   # перегенерировать src/api/Api.ts
npm run dev            # запустить Vite на 5173
npm run typecheck      # проверить TypeScript
npm run lint           # проверить oxlint
npm run build          # production-сборка
```

## Приложение В. Основные endpoint-ы

| Метод | Endpoint | Назначение |
|---|---|---|
| `GET` | `/api/patient_groups` | список с `age_min`, `age_max` |
| `GET` | `/api/patient_groups/feed` | лента с `id`, `next` |
| `GET` | `/api/patient_groups/draft` | черновик пользователя |
| `POST` | `/api/patient_groups` | создать черновик (multipart) |
| `PUT` | `/api/patient_groups/{id}` | опубликовать черновик |
| `DELETE` | `/api/patient_groups/{id}` | мягкое удаление |
| `POST` | `/api/patient_groups/{id}/like` | лайк или снятие лайка |
| `POST` | `/api/auth/login` | вход |
| `POST` | `/api/auth/logout` | выход |
