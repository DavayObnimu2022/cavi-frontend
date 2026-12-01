import { createAsyncThunk, createSlice, isAnyOf } from '@reduxjs/toolkit'
import axios from 'axios'

import { api } from '../api'
import type { LikeResponse, PatientGroupResponse } from '../api/Api'
import { patientGroupsMock } from '../collections/patientGroups'
import type { PatientGroup, DataSource } from '../types/patientGroup'
import type { RootState } from '../store/store'

interface ListPayload {
  items: PatientGroup[]
  source: DataSource
}

interface FeedPayload {
  item: PatientGroup | null
  source: DataSource
}

export interface PatientGroupsState {
  items: PatientGroup[]
  feedItem: PatientGroup | null
  draft: PatientGroup | null
  source: DataSource | null
  loading: boolean
  error: string | null
}

const initialState: PatientGroupsState = {
  items: [],
  feedItem: null,
  draft: null,
  source: null,
  loading: false,
  error: null,
}

function getErrorMessage(error: unknown, fallback: string) {
  if (axios.isAxiosError(error)) {
    const detail = (error.response?.data as { detail?: string } | undefined)?.detail
    if (detail) {
      return detail
    }
  }

  return fallback
}

function selectMockFeed(id?: number, next?: boolean) {
  if (patientGroupsMock.length === 0) {
    return null
  }

  if (id === undefined) {
    return patientGroupsMock[0]
  }

  const index = patientGroupsMock.findIndex((group) => group.id === id)
  if (index < 0) {
    return patientGroupsMock[0]
  }

  if (!next) {
    return patientGroupsMock[index]
  }

  return patientGroupsMock[(index + 1) % patientGroupsMock.length]
}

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

export const fetchPatientGroupFeed = createAsyncThunk<
  FeedPayload,
  { id?: number; next?: boolean } | void,
  { state: RootState; rejectValue: string }
>(
  'patientGroups/fetchPatientGroupFeed',
  async (arg, { getState, rejectWithValue }) => {
    const state = getState()
    const params = (arg ?? {}) as { id?: number; next?: boolean }

    try {
      const response = await api.api.apiFeedApiPatientGroupsFeedGet({
        id: params.id,
        next: params.next,
      })

      return { item: response.data[0] ?? null, source: 'api' }
    } catch (error) {
      if (!state.user.isAuthenticated) {
        return {
          item: selectMockFeed(params.id, params.next),
          source: 'mock',
        }
      }

      return rejectWithValue(
        getErrorMessage(error, 'Не удалось загрузить ленту групп пациентов'),
      )
    }
  },
)

export const fetchPatientGroupDraft = createAsyncThunk<
  PatientGroup | null,
  void,
  { rejectValue: string }
>(
  'patientGroups/fetchPatientGroupDraft',
  async (_, { rejectWithValue }) => {
    try {
      const response = await api.api.apiGetDraftApiPatientGroupsDraftGet()
      return response.data
    } catch (error) {
      if (axios.isAxiosError(error) && error.response?.status === 404) {
        return null
      }

      return rejectWithValue(
        getErrorMessage(error, 'Не удалось загрузить черновик группы пациентов'),
      )
    }
  },
)

export const createPatientGroupDraft = createAsyncThunk<
  PatientGroupResponse,
  { title: string; image: File; video: File },
  { rejectValue: string }
>(
  'patientGroups/createPatientGroupDraft',
  async (payload, { rejectWithValue }) => {
    try {
      const response =
        await api.api.apiCreatePatientGroupApiPatientGroupsPost(payload)
      return response.data
    } catch (error) {
      return rejectWithValue(
        getErrorMessage(error, 'Не удалось создать черновик группы пациентов'),
      )
    }
  },
)

export const publishPatientGroup = createAsyncThunk<
  PatientGroupResponse,
  { id: number; description: string; age: number; pressure: number },
  { rejectValue: string }
>(
  'patientGroups/publishPatientGroup',
  async ({ id, description, age, pressure }, { rejectWithValue }) => {
    try {
      const response = await api.api.apiUpdateApiPatientGroupsServiceIdPut(
        { serviceId: id },
        { description, age, pressure },
      )
      return response.data
    } catch (error) {
      return rejectWithValue(
        getErrorMessage(error, 'Не удалось опубликовать группу пациентов'),
      )
    }
  },
)

export const deletePatientGroup = createAsyncThunk<
  number,
  number,
  { rejectValue: string }
>(
  'patientGroups/deletePatientGroup',
  async (id, { rejectWithValue }) => {
    try {
      await api.api.apiDeleteApiPatientGroupsServiceIdDelete({ serviceId: id })
      return id
    } catch (error) {
      return rejectWithValue(
        getErrorMessage(error, 'Не удалось удалить группу пациентов'),
      )
    }
  },
)

export const setPatientGroupLike = createAsyncThunk<
  LikeResponse,
  { id: number; like: boolean },
  { rejectValue: string }
>(
  'patientGroups/setPatientGroupLike',
  async ({ id, like }, { rejectWithValue }) => {
    try {
      const response = await api.api.apiLikeApiPatientGroupsServiceIdLikePost(
        { serviceId: id },
        { like: like ? 1 : 0 },
      )
      return response.data
    } catch (error) {
      return rejectWithValue(getErrorMessage(error, 'Не удалось изменить лайк'))
    }
  },
)

function applyLike(
  state: PatientGroupsState,
  id: number,
  likesCount: number,
  isLiked: number,
) {
  state.items = state.items.map((group) =>
    group.id === id
      ? { ...group, likes_count: likesCount, is_liked: isLiked }
      : group,
  )

  if (state.feedItem?.id === id) {
    state.feedItem = {
      ...state.feedItem,
      likes_count: likesCount,
      is_liked: isLiked,
    }
  }
}

const patientGroupsSlice = createSlice({
  name: 'patientGroups',
  initialState,
  reducers: {
    clearPatientGroupError(state) {
      state.error = null
    },
  },
  extraReducers: (builder) => {
    builder
      .addCase(fetchPatientGroups.fulfilled, (state, action) => {
        state.items = action.payload.items
        state.source = action.payload.source
        state.error = null
      })
      .addCase(fetchPatientGroups.rejected, (state, action) => {
        state.error = action.payload ?? 'Не удалось загрузить группы пациентов'
      })
      .addCase(fetchPatientGroupFeed.fulfilled, (state, action) => {
        state.feedItem = action.payload.item
        state.source = action.payload.source
        state.error = null
      })
      .addCase(fetchPatientGroupFeed.rejected, (state, action) => {
        state.error =
          action.payload ?? 'Не удалось загрузить ленту групп пациентов'
      })
      .addCase(fetchPatientGroupDraft.fulfilled, (state, action) => {
        state.draft = action.payload
        state.error = null
      })
      .addCase(fetchPatientGroupDraft.rejected, (state, action) => {
        state.error =
          action.payload ?? 'Не удалось загрузить черновик группы пациентов'
      })
      .addCase(createPatientGroupDraft.fulfilled, (state, action) => {
        state.draft = action.payload
        state.error = null
      })
      .addCase(createPatientGroupDraft.rejected, (state, action) => {
        state.error =
          action.payload ?? 'Не удалось создать черновик группы пациентов'
      })
      .addCase(publishPatientGroup.fulfilled, (state, action) => {
        state.draft = null
        state.items = state.items.map((group) =>
          group.id === action.payload.id
            ? { ...group, ...action.payload, is_creator: 1 }
            : group,
        )
        state.error = null
      })
      .addCase(publishPatientGroup.rejected, (state, action) => {
        state.error =
          action.payload ?? 'Не удалось опубликовать группу пациентов'
      })
      .addCase(deletePatientGroup.fulfilled, (state, action) => {
        state.items = state.items.filter((group) => group.id !== action.payload)
        if (state.feedItem?.id === action.payload) {
          state.feedItem = null
        }
        if (state.draft?.id === action.payload) {
          state.draft = null
        }
        state.error = null
      })
      .addCase(deletePatientGroup.rejected, (state, action) => {
        state.error = action.payload ?? 'Не удалось удалить группу пациентов'
      })
      .addCase(setPatientGroupLike.fulfilled, (state, action) => {
        applyLike(
          state,
          action.meta.arg.id,
          action.payload.likes_count,
          action.payload.is_liked,
        )
        state.error = null
      })
      .addCase(setPatientGroupLike.rejected, (state, action) => {
        state.error = action.payload ?? 'Не удалось изменить лайк'
      })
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
      .addMatcher(
        isAnyOf(
          fetchPatientGroups.fulfilled,
          fetchPatientGroups.rejected,
          fetchPatientGroupFeed.fulfilled,
          fetchPatientGroupFeed.rejected,
          fetchPatientGroupDraft.fulfilled,
          fetchPatientGroupDraft.rejected,
          createPatientGroupDraft.fulfilled,
          createPatientGroupDraft.rejected,
          publishPatientGroup.fulfilled,
          publishPatientGroup.rejected,
          deletePatientGroup.fulfilled,
          deletePatientGroup.rejected,
          setPatientGroupLike.fulfilled,
          setPatientGroupLike.rejected,
        ),
        (state) => {
          state.loading = false
        },
      )
  },
})

export const { clearPatientGroupError } = patientGroupsSlice.actions
export default patientGroupsSlice.reducer
