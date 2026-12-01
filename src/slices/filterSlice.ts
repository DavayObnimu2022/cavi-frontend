import { createSlice } from '@reduxjs/toolkit'
import type { PayloadAction } from '@reduxjs/toolkit'

export interface FilterState {
  ageMin: number
  ageMax: number
}

export const initialFilterState: FilterState = {
  ageMin: 0,
  ageMax: 100,
}

const filterSlice = createSlice({
  name: 'filter',
  initialState: initialFilterState,
  reducers: {
    setAgeMin(state, action: PayloadAction<number>) {
      state.ageMin = Math.min(action.payload, state.ageMax)
    },
    setAgeMax(state, action: PayloadAction<number>) {
      state.ageMax = Math.max(action.payload, state.ageMin)
    },
    setAgeRange(state, action: PayloadAction<{ ageMin: number; ageMax: number }>) {
      state.ageMin = Math.min(action.payload.ageMin, action.payload.ageMax)
      state.ageMax = Math.max(action.payload.ageMin, action.payload.ageMax)
    },
    resetFilter() {
      return initialFilterState
    },
  },
})

export const { setAgeMin, setAgeMax, setAgeRange, resetFilter } =
  filterSlice.actions
export default filterSlice.reducer
