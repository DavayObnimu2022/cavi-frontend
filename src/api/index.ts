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
