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

export type RootState = ReturnType<typeof store.getState>
export type AppDispatch = typeof store.dispatch
