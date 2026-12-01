import { createSlice } from '@reduxjs/toolkit'
import type { PayloadAction } from '@reduxjs/toolkit'

import type { UserResponse } from '../api/Api'

export interface UserState {
  user: UserResponse | null
  isAuthenticated: boolean
  loading: boolean
  error: string | null
}

const initialState: UserState = {
  user: null,
  isAuthenticated: false,
  loading: false,
  error: null,
}

const userSlice = createSlice({
  name: 'user',
  initialState,
  reducers: {
    setUser(state, action: PayloadAction<UserResponse>) {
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
    setAuthLoading(state, action: PayloadAction<boolean>) {
      state.loading = action.payload
    },
    setAuthError(state, action: PayloadAction<string | null>) {
      state.error = action.payload
    },
  },
})

export const { setUser, clearUser, setAuthLoading, setAuthError } = userSlice.actions
export default userSlice.reducer
