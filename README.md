# CAVI Мониторинг — фронтенд (лабораторная 6)

SPA на `React` + `TypeScript` (сборщик `Vite`) с компонентами
`React-Bootstrap`. Тема проекта — CAVI-мониторинг и **группы пациентов**:
возраст, давление, изображение, видео, лайки и публикация новых групп.

В лабораторной 6 приложение подключено к реальному REST API FastAPI. Подробный
отчёт со скриншотами, use-case диаграммой и ответами на контрольные вопросы:
[`docs/lab6.md`](docs/lab6.md).

## Возможности

- лента групп пациентов с лайками и переходом к следующей группе;
- плитка групп с фильтром по возрасту;
- вход и выход, HttpOnly-cookie `session_id`;
- создание черновика с изображением и видео;
- публикация, удаление своей группы;
- гостевой mock-режим только при недоступном бэкенде;
- блокирующая анимация загрузки;
- Redux DevTools.

## Стек

- React 19, TypeScript, Vite;
- React Router, React-Bootstrap;
- Redux Toolkit, React Redux;
- axios;
- `swagger-typescript-api` для генерации клиента по OpenAPI;
- FastAPI, PostgreSQL, Redis, MinIO на бэкенде.

## Быстрый запуск

### 1. Бэкенд

```bash
cd C:\Users\davay\OneDrive\Desktop\cavi
docker compose up -d
python main.py
```

Swagger UI: `http://127.0.0.1:8000/docs`

### 2. Frontend

```bash
npm install
npm run generate-api
npm run dev
```

`npm run generate-api` требует запущенный бэкенд: клиент генерируется из
`http://127.0.0.1:8000/openapi.json` в `src/api/Api.ts`.

Приложение: `http://127.0.0.1:5173`

### 3. Проверки

```bash
npm run typecheck
npm run lint
npm run build
```

## Маршруты

| Маршрут | Страница | Доступ |
|---|---|---|
| `/feed` | лента | гость и пользователь |
| `/grid` | плитка | гость и пользователь |
| `/add` | добавление | только авторизованный |
| `/login` | вход | гость |

## Как устроены запросы

```text
Компонент
  -> dispatch(thunk)
  -> сгенерированный клиент src/api/Api.ts
  -> axios с withCredentials
  -> Vite proxy /api
  -> FastAPI
  -> extraReducers обновляют Redux
```

Фильтр возраста хранится в Redux (`ageMin`, `ageMax`) и передаётся в API как
`age_min`, `age_max`.

Авторизация и выход выполняются вручную через axios в `src/api/auth.ts`, без
сгенерированного клиента и без thunk. После F5 Redux сбрасывается в гостя, но
HttpOnly-cookie остаётся в браузере.

## Медиа и прокси

- `/api` → `http://127.0.0.1:8000`;
- `/static` → `http://127.0.0.1:8000`;
- `/media` → `http://127.0.0.1:9000` с удалением префикса `/media`.

Ссылки MinIO вида `http://localhost:9000/img/...` преобразуются в `/media/...`,
чтобы изображения и видео шли через тот же origin, что и SPA.

## Mock-режим

Демонстрационные группы лежат в `src/collections/patientGroups.ts`. Они
показываются только гостю и только при ошибке API. Для авторизованного
пользователя ошибка выводится как ошибка, без подмены данных.

## Структура

```text
src/
  main.tsx                       точка входа, Provider, роутер
  App.tsx                        маршруты
  api/
    Api.ts                       сгенерированный клиент OpenAPI
    auth.ts                      ручной вход и выход через axios
    index.ts                     экземпляр axios и FormData
  collections/patientGroups.ts   mock-данные для гостя
  components/
    AppLayout.tsx                каркас, меню, выход, overlay
    AgeFilter.tsx                фильтр возраста
    LoadingOverlay.tsx           блокирующая загрузка
    PatientGroupCard.tsx         карточка плитки, удаление
    PatientGroupFeedCard.tsx     карточка ленты, лайк
    PatientGroupMedia.tsx        изображение или видео
  pages/
    FeedPage.tsx                 лента
    GridPage.tsx                 плитка
    AddPage.tsx                  черновик и публикация
    LoginPage.tsx                вход
  slices/
    filterSlice.ts               ageMin, ageMax, reset
    patientGroupsSlice.ts        thunk-функции и данные
    userSlice.ts                 авторизация
  store/
    store.ts                     configureStore
    hooks.ts                     useAppDispatch, useAppSelector
  types/patientGroup.ts          типы предметной области
  utils/media.ts                 URL MinIO -> /media
  assets/                        медиа по умолчанию
```
