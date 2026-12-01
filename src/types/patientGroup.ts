import type { PatientGroupResponse } from '../api/Api'

export type PatientGroup = PatientGroupResponse & {
  is_creator?: number
  is_liked?: number
  likes_count?: number
}

export type DataSource = 'api' | 'mock'
