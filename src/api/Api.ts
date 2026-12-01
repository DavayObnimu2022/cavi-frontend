/* eslint-disable */
/* tslint:disable */
// @ts-nocheck
/*
 * ---------------------------------------------------------------
 * ## THIS FILE WAS GENERATED VIA SWAGGER-TYPESCRIPT-API        ##
 * ##                                                           ##
 * ## AUTHOR: acacode                                           ##
 * ## SOURCE: https://github.com/acacode/swagger-typescript-api ##
 * ---------------------------------------------------------------
 */

export interface ApiDeleteApiPatientGroupsServiceIdDeleteParams {
  /** Service Id */
  serviceId: number;
}

export interface ApiFeedApiPatientGroupsFeedGetParams {
  /** Id */
  id?: number | null;
  /**
   * Next
   * @default false
   */
  next?: boolean;
}

export interface ApiLikeApiPatientGroupsServiceIdLikePostParams {
  /** Service Id */
  serviceId: number;
}

export interface ApiListPatientGroupsApiPatientGroupsGetParams {
  /**
   * Age Max
   * @max 200
   * @default 150
   */
  age_max?: number;
  /**
   * Age Min
   * @min 0
   * @default 0
   */
  age_min?: number;
  /** Search */
  search?: string | null;
}

export interface ApiUpdateApiPatientGroupsServiceIdPutParams {
  /** Service Id */
  serviceId: number;
}

/** Body_api_create_patient_group_api_patient_groups_post */
export interface BodyApiCreatePatientGroupApiPatientGroupsPost {
  /**
   * Image
   * Файл изображения (обязательно)
   * @format binary
   */
  image: File;
  /**
   * Title
   * Название группы пациентов (обязательно)
   * @minLength 1
   * @maxLength 100
   */
  title: string;
  /**
   * Video
   * Файл короткого видео (обязательно)
   * @format binary
   */
  video: File;
}

/** Body_api_like_api_patient_groups__service_id__like_post */
export interface BodyApiLikeApiPatientGroupsServiceIdLikePost {
  /** Like */
  like: number;
}

/** Body_api_login_api_auth_login_post */
export interface BodyApiLoginApiAuthLoginPost {
  /** Password */
  password: string;
  /** Username */
  username: string;
}

/** Body_api_register_api_auth_register_post */
export interface BodyApiRegisterApiAuthRegisterPost {
  /** Password */
  password: string;
  /** Username */
  username: string;
}

/** Body_api_update_api_patient_groups__service_id__put */
export interface BodyApiUpdateApiPatientGroupsServiceIdPut {
  /** Age */
  age: number;
  /** Description */
  description: string;
  /** Pressure */
  pressure: number;
}

/** Body_create_draft_add_patient_groups_draft_post */
export interface BodyCreateDraftAddPatientGroupsDraftPost {
  /** Title */
  title: string;
}

/** Body_update_draft_add_patient_groups_update_post */
export interface BodyUpdateDraftAddPatientGroupsUpdatePost {
  /** Age */
  age: number;
  /** Description */
  description: string;
  /** Pressure */
  pressure: number;
}

export interface DeleteServiceGridPatientGroupsServiceIdDeletePostParams {
  /** Service Id */
  serviceId: number;
}

export interface FeedPageFeedPatientGroupsGetParams {
  /** Id */
  id?: number;
  /**
   * Next
   * @default false
   */
  next?: boolean;
}

export interface GridPageGridPatientGroupsGetParams {
  /**
   * Filter Age Max
   * @default 100
   */
  filter_age_max?: number;
  /**
   * Filter Age Min
   * @default 0
   */
  filter_age_min?: number;
}

/** HTTPValidationError */
export interface HTTPValidationError {
  /** Detail */
  detail?: ValidationError[];
}

/** LikeResponse */
export interface LikeResponse {
  /** Is Liked */
  is_liked: number;
  /** Likes Count */
  likes_count: number;
  /** Success */
  success: boolean;
}

/** PatientGroupFeedResponse */
export interface PatientGroupFeedResponse {
  /** Age */
  age?: number | null;
  /** Created At */
  created_at?: string | null;
  /** Creator Id */
  creator_id: number;
  /** Description */
  description: string;
  /** Id */
  id: number;
  /** Image Url */
  image_url?: string | null;
  /**
   * Is Liked
   * @default 0
   */
  is_liked?: number;
  /**
   * Likes Count
   * @default 0
   */
  likes_count?: number;
  /** Pressure */
  pressure?: number | null;
  /** Status */
  status: string;
  /** Title */
  title: string;
  /** Updated At */
  updated_at?: string | null;
  /** Video Url */
  video_url?: string | null;
}

/** PatientGroupListResponse */
export interface PatientGroupListResponse {
  /** Age */
  age?: number | null;
  /** Created At */
  created_at?: string | null;
  /** Creator Id */
  creator_id: number;
  /** Description */
  description: string;
  /** Id */
  id: number;
  /** Image Url */
  image_url?: string | null;
  /**
   * Is Creator
   * @default 0
   */
  is_creator?: number;
  /** Pressure */
  pressure?: number | null;
  /** Status */
  status: string;
  /** Title */
  title: string;
  /** Updated At */
  updated_at?: string | null;
  /** Video Url */
  video_url?: string | null;
}

/** PatientGroupResponse */
export interface PatientGroupResponse {
  /** Age */
  age?: number | null;
  /** Created At */
  created_at?: string | null;
  /** Creator Id */
  creator_id: number;
  /** Description */
  description: string;
  /** Id */
  id: number;
  /** Image Url */
  image_url?: string | null;
  /** Pressure */
  pressure?: number | null;
  /** Status */
  status: string;
  /** Title */
  title: string;
  /** Updated At */
  updated_at?: string | null;
  /** Video Url */
  video_url?: string | null;
}

/** SessionResponse */
export interface SessionResponse {
  /** Session */
  session: string;
}

/** UserAuthResponse */
export interface UserAuthResponse {
  /** Message */
  message: string;
  /** Success */
  success: boolean;
  user?: UserResponse | null;
}

/** UserResponse */
export interface UserResponse {
  /** Id */
  id: number;
  /** Username */
  username: string;
}

/** ValidationError */
export interface ValidationError {
  /** Location */
  loc: (string | number)[];
  /** Message */
  msg: string;
  /** Error Type */
  type: string;
}

import type {
  AxiosInstance,
  AxiosRequestConfig,
  AxiosResponse,
  HeadersDefaults,
  ResponseType,
} from "axios";
import axios from "axios";

export type QueryParamsType = Record<string | number, any>;

export interface FullRequestParams
  extends Omit<AxiosRequestConfig, "data" | "params" | "url" | "responseType"> {
  /** set parameter to `true` for call `securityWorker` for this request */
  secure?: boolean;
  /** request path */
  path: string;
  /** content type of request body */
  type?: ContentType;
  /** query params */
  query?: QueryParamsType;
  /** format of response (i.e. response.json() -> format: "json") */
  format?: ResponseType;
  /** request body */
  body?: unknown;
}

export type RequestParams = Omit<
  FullRequestParams,
  "body" | "method" | "query" | "path"
>;

export interface ApiConfig<SecurityDataType = unknown>
  extends Omit<AxiosRequestConfig, "data" | "cancelToken"> {
  securityWorker?: (
    securityData: SecurityDataType | null,
  ) => Promise<AxiosRequestConfig | void> | AxiosRequestConfig | void;
  secure?: boolean;
  format?: ResponseType;
}

export enum ContentType {
  Json = "application/json",
  JsonApi = "application/vnd.api+json",
  FormData = "multipart/form-data",
  UrlEncoded = "application/x-www-form-urlencoded",
  Text = "text/plain",
}

export class HttpClient<SecurityDataType = unknown> {
  public instance: AxiosInstance;
  private securityData: SecurityDataType | null = null;
  private securityWorker?: ApiConfig<SecurityDataType>["securityWorker"];
  private secure?: boolean;
  private format?: ResponseType;

  constructor({
    securityWorker,
    secure,
    format,
    ...axiosConfig
  }: ApiConfig<SecurityDataType> = {}) {
    this.instance = axios.create({
      ...axiosConfig,
      baseURL: axiosConfig.baseURL || "",
    });
    this.secure = secure;
    this.format = format;
    this.securityWorker = securityWorker;
  }

  public setSecurityData = (data: SecurityDataType | null) => {
    this.securityData = data;
  };

  protected mergeRequestParams(
    params1: AxiosRequestConfig,
    params2?: AxiosRequestConfig,
  ): AxiosRequestConfig {
    const method = params1.method || (params2 && params2.method);

    return {
      ...this.instance.defaults,
      ...params1,
      ...(params2 || {}),
      headers: {
        ...((method &&
          this.instance.defaults.headers[
            method.toLowerCase() as keyof HeadersDefaults
          ]) ||
          {}),
        ...(params1.headers || {}),
        ...((params2 && params2.headers) || {}),
      },
    };
  }

  protected stringifyFormItem(formItem: unknown) {
    if (typeof formItem === "object" && formItem !== null) {
      return JSON.stringify(formItem);
    } else {
      return `${formItem}`;
    }
  }

  protected createFormData(input: Record<string, unknown>): FormData {
    if (input instanceof FormData) {
      return input;
    }
    return Object.keys(input || {}).reduce((formData, key) => {
      const property = input[key];
      const propertyContent: any[] =
        property instanceof Array ? property : [property];

      for (const formItem of propertyContent) {
        const isFileType = formItem instanceof Blob || formItem instanceof File;
        formData.append(
          key,
          isFileType ? formItem : this.stringifyFormItem(formItem),
        );
      }

      return formData;
    }, new FormData());
  }

  public request = async <T = any, _E = any>({
    secure,
    path,
    type,
    query,
    format,
    body,
    ...params
  }: FullRequestParams): Promise<AxiosResponse<T>> => {
    const secureParams =
      ((typeof secure === "boolean" ? secure : this.secure) &&
        this.securityWorker &&
        (await this.securityWorker(this.securityData))) ||
      {};
    const requestParams = this.mergeRequestParams(params, secureParams);
    const responseFormat = format || this.format || undefined;

    if (
      type === ContentType.FormData &&
      body &&
      body !== null &&
      typeof body === "object"
    ) {
      body = this.createFormData(body as Record<string, unknown>);
    }

    if (
      type === ContentType.Text &&
      body &&
      body !== null &&
      typeof body !== "string"
    ) {
      body = JSON.stringify(body);
    }

    return this.instance.request({
      ...requestParams,
      headers: {
        ...(requestParams.headers || {}),
        ...(type ? { "Content-Type": type } : {}),
      },
      params: query,
      responseType: responseFormat,
      data: body,
      url: path,
    });
  };
}

/**
 * @title CAVI Мониторинг — REST API
 * @version 4.0.0
 *
 *
 * REST API веб-сервиса **CAVI Мониторинг** (пациентские группы: возраст и давление).
 *
 * ## Авторизация
 *
 * * Пользователь регистрируется через `POST /api/auth/register` и входит через `POST /api/auth/login`.
 * * При успешном входе создаётся сессия в **Redis** (`session:<id>`) и выдаётся HttpOnly-cookie `session_id`.
 * * В Swagger UI после логина cookie подставляется автоматически. Кнопка **Authorize** позволяет вставить
 *   значение cookie вручную (например, скопированное из DevTools → Application → Cookies).
 * * Без авторизации доступны только чтение (`GET /api/patient_groups`, `GET /api/patient_groups/feed`)
 *   и методы аутентификации. Остальные методы требуют активной сессии.
 */
export class Api<
  SecurityDataType extends unknown,
> extends HttpClient<SecurityDataType> {
  /**
   * No description
   *
   * @name RootGet
   * @summary Root
   * @request GET:/
   */
  rootGet = (params: RequestParams = {}) =>
    this.request<any, any>({
      path: `/`,
      method: "GET",
      format: "json",
      ...params,
    });

  feedPatientGroups = {
    /**
     * No description
     *
     * @name FeedPageFeedPatientGroupsGet
     * @summary Feed Page
     * @request GET:/feed_patient_groups
     */
    feedPageFeedPatientGroupsGet: (
      query: FeedPageFeedPatientGroupsGetParams = {},
      params: RequestParams = {},
    ) =>
      this.request<any, HTTPValidationError>({
        path: `/feed_patient_groups`,
        method: "GET",
        query: query,
        format: "json",
        ...params,
      }),
  };
  addPatientGroups = {
    /**
     * No description
     *
     * @name AddPageAddPatientGroupsGet
     * @summary Add Page
     * @request GET:/add_patient_groups
     */
    addPageAddPatientGroupsGet: (params: RequestParams = {}) =>
      this.request<any, any>({
        path: `/add_patient_groups`,
        method: "GET",
        format: "json",
        ...params,
      }),

    /**
     * No description
     *
     * @name CreateDraftAddPatientGroupsDraftPost
     * @summary Create Draft
     * @request POST:/add_patient_groups/draft
     */
    createDraftAddPatientGroupsDraftPost: (
      data: BodyCreateDraftAddPatientGroupsDraftPost,
      params: RequestParams = {},
    ) =>
      this.request<any, HTTPValidationError>({
        path: `/add_patient_groups/draft`,
        method: "POST",
        body: data,
        type: ContentType.UrlEncoded,
        format: "json",
        ...params,
      }),

    /**
     * No description
     *
     * @name UpdateDraftAddPatientGroupsUpdatePost
     * @summary Update Draft
     * @request POST:/add_patient_groups/update
     */
    updateDraftAddPatientGroupsUpdatePost: (
      data: BodyUpdateDraftAddPatientGroupsUpdatePost,
      params: RequestParams = {},
    ) =>
      this.request<any, HTTPValidationError>({
        path: `/add_patient_groups/update`,
        method: "POST",
        body: data,
        type: ContentType.UrlEncoded,
        format: "json",
        ...params,
      }),
  };
  gridPatientGroups = {
    /**
     * No description
     *
     * @name DeleteServiceGridPatientGroupsServiceIdDeletePost
     * @summary Delete Service
     * @request POST:/grid_patient_groups/{service_id}/delete
     */
    deleteServiceGridPatientGroupsServiceIdDeletePost: (
      { serviceId }: DeleteServiceGridPatientGroupsServiceIdDeletePostParams,
      params: RequestParams = {},
    ) =>
      this.request<any, HTTPValidationError>({
        path: `/grid_patient_groups/${serviceId}/delete`,
        method: "POST",
        format: "json",
        ...params,
      }),

    /**
     * No description
     *
     * @name GridPageGridPatientGroupsGet
     * @summary Grid Page
     * @request GET:/grid_patient_groups
     */
    gridPageGridPatientGroupsGet: (
      query: GridPageGridPatientGroupsGetParams = {},
      params: RequestParams = {},
    ) =>
      this.request<any, HTTPValidationError>({
        path: `/grid_patient_groups`,
        method: "GET",
        query: query,
        format: "json",
        ...params,
      }),
  };
  api = {
    /**
     * @description Метод создателя. Требует активную сессию (cookie session_id). Создаёт черновик текущего пользователя. Обязательны только название (title), файл изображения (image) и файл короткого видео (video) — именно как файлы, а не URL. Описание, возраст и давление заполняются позже — методом PUT /patient_groups/{id}. Имена файлов генерируются на латинице, файлы загружаются в Minio, в БД сохраняются их URL. Статус: draft. Поле creator_id заполняется автоматически из сессии, системные поля с клиента не передаются.
     *
     * @tags API
     * @name ApiCreatePatientGroupApiPatientGroupsPost
     * @summary POST добавление группы пациентов (кнопка «Далее»)
     * @request POST:/api/patient_groups
     * @secure
     */
    apiCreatePatientGroupApiPatientGroupsPost: (
      data: BodyApiCreatePatientGroupApiPatientGroupsPost,
      params: RequestParams = {},
    ) =>
      this.request<PatientGroupResponse, void>({
        path: `/api/patient_groups`,
        method: "POST",
        body: data,
        secure: true,
        type: ContentType.FormData,
        format: "json",
        ...params,
      }),

    /**
     * @description Метод создателя. Требует активную сессию (cookie session_id). Логическое удаление группы пациентов текущего пользователя: status меняется на deleted. Физически запись не удаляется, на клиент далее не передаётся.
     *
     * @tags API
     * @name ApiDeleteApiPatientGroupsServiceIdDelete
     * @summary DELETE удаление группы пациентов (soft delete)
     * @request DELETE:/api/patient_groups/{service_id}
     * @secure
     */
    apiDeleteApiPatientGroupsServiceIdDelete: (
      { serviceId }: ApiDeleteApiPatientGroupsServiceIdDeleteParams,
      params: RequestParams = {},
    ) =>
      this.request<PatientGroupResponse, void | HTTPValidationError>({
        path: `/api/patient_groups/${serviceId}`,
        method: "DELETE",
        secure: true,
        format: "json",
        ...params,
      }),

    /**
     * @description Доступно без авторизации (гостю). Лента только опубликованных групп пациентов. Без параметров — первая опубликованная группа пациентов. С параметром id — группа пациентов с этим ид; с id и next=true — следующая за ней (с циклом на первую). Удалённые (status=deleted) на клиент не передаются. Возвращает likes_count, а is_liked (0/1) — для авторизованного пользователя; для гостя is_liked=0.
     *
     * @tags API
     * @name ApiFeedApiPatientGroupsFeedGet
     * @summary GET лента групп пациентов
     * @request GET:/api/patient_groups/feed
     */
    apiFeedApiPatientGroupsFeedGet: (
      query: ApiFeedApiPatientGroupsFeedGetParams = {},
      params: RequestParams = {},
    ) =>
      this.request<PatientGroupFeedResponse[], void | HTTPValidationError>({
        path: `/api/patient_groups/feed`,
        method: "GET",
        query: query,
        format: "json",
        ...params,
      }),

    /**
     * @description Метод создателя. Требует активную сессию (cookie session_id). Возвращает черновик текущего пользователя (status=draft, не более 1 записи). Ид не указывается.
     *
     * @tags API
     * @name ApiGetDraftApiPatientGroupsDraftGet
     * @summary GET получение черновика
     * @request GET:/api/patient_groups/draft
     * @secure
     */
    apiGetDraftApiPatientGroupsDraftGet: (params: RequestParams = {}) =>
      this.request<PatientGroupResponse, void>({
        path: `/api/patient_groups/draft`,
        method: "GET",
        secure: true,
        format: "json",
        ...params,
      }),

    /**
     * @description Требует активную сессию (cookie session_id). Content-Type: multipart/form-data. Поле like: 0|1. like=1 — поставить лайк (если ещё нет), like=0 — отменить (если был). Возвращает success, likes_count и is_liked (0/1). Лайкать можно только опубликованные группы пациентов.
     *
     * @tags API
     * @name ApiLikeApiPatientGroupsServiceIdLikePost
     * @summary POST лайк от текущего пользователя
     * @request POST:/api/patient_groups/{service_id}/like
     * @secure
     */
    apiLikeApiPatientGroupsServiceIdLikePost: (
      { serviceId }: ApiLikeApiPatientGroupsServiceIdLikePostParams,
      data: BodyApiLikeApiPatientGroupsServiceIdLikePost,
      params: RequestParams = {},
    ) =>
      this.request<LikeResponse, void>({
        path: `/api/patient_groups/${serviceId}/like`,
        method: "POST",
        body: data,
        secure: true,
        type: ContentType.UrlEncoded,
        format: "json",
        ...params,
      }),

    /**
     * @description Доступно без авторизации (гостю). Только опубликованные группы пациентов. Фильтр по возрасту (age_min..age_max) и поиск по названию (search). Если передана cookie активной сессии, возвращает is_creator=1 для групп пациентов текущего пользователя; для гостя is_creator=0.
     *
     * @tags API
     * @name ApiListPatientGroupsApiPatientGroupsGet
     * @summary GET список групп пациентов с фильтрацией
     * @request GET:/api/patient_groups
     */
    apiListPatientGroupsApiPatientGroupsGet: (
      query: ApiListPatientGroupsApiPatientGroupsGetParams = {},
      params: RequestParams = {},
    ) =>
      this.request<PatientGroupListResponse[], HTTPValidationError>({
        path: `/api/patient_groups`,
        method: "GET",
        query: query,
        format: "json",
        ...params,
      }),

    /**
     * @description Доступно без авторизации. Content-Type: multipart/form-data. Поля: username, password. При успехе создаёт сессию в Redis (`session:<id>` -> user_id, username), кладёт в ответ HttpOnly-cookie `session_id` и возвращает идентификатор сессии. Cookie автоматически отправляется браузером в последующих запросах Swagger. Для Insomnia/Postman скопируйте значение cookie из вкладки Application (DevTools) или из заголовка Set-Cookie.
     *
     * @tags API
     * @name ApiLoginApiAuthLoginPost
     * @summary POST аутентификация (сессия в Redis + cookie)
     * @request POST:/api/auth/login
     */
    apiLoginApiAuthLoginPost: (
      data: BodyApiLoginApiAuthLoginPost,
      params: RequestParams = {},
    ) =>
      this.request<SessionResponse, void>({
        path: `/api/auth/login`,
        method: "POST",
        body: data,
        type: ContentType.UrlEncoded,
        format: "json",
        ...params,
      }),

    /**
     * @description Удаляет сессию из Redis по cookie `session_id` и очищает cookie на клиенте. Тело и параметры не требуются. Если сессии нет — возвращает успех.
     *
     * @tags API
     * @name ApiLogoutApiAuthLogoutPost
     * @summary POST деавторизация (удаление сессии из Redis)
     * @request POST:/api/auth/logout
     * @secure
     */
    apiLogoutApiAuthLogoutPost: (params: RequestParams = {}) =>
      this.request<UserAuthResponse, any>({
        path: `/api/auth/logout`,
        method: "POST",
        secure: true,
        format: "json",
        ...params,
      }),

    /**
     * @description Доступно без авторизации. Content-Type: multipart/form-data. Поля: username, password. Проверяет уникальность username, хэширует пароль (PBKDF2-SHA256) и создаёт пользователя. Сессия при регистрации не создаётся — после регистрации выполните POST /api/auth/login.
     *
     * @tags API
     * @name ApiRegisterApiAuthRegisterPost
     * @summary POST регистрация пользователя
     * @request POST:/api/auth/register
     */
    apiRegisterApiAuthRegisterPost: (
      data: BodyApiRegisterApiAuthRegisterPost,
      params: RequestParams = {},
    ) =>
      this.request<UserAuthResponse, void>({
        path: `/api/auth/register`,
        method: "POST",
        body: data,
        type: ContentType.UrlEncoded,
        format: "json",
        ...params,
      }),

    /**
     * @description Метод создателя. Требует активную сессию (cookie session_id). Content-Type: multipart/form-data. Переводит черновик текущего пользователя в статус published. Обязательны поля: description, age, pressure. Вернуть группу пациентов в черновик нельзя — только draft -> published. Системные поля (status, creator_id, даты) с клиента не передаются.
     *
     * @tags API
     * @name ApiUpdateApiPatientGroupsServiceIdPut
     * @summary PUT обновление группы пациентов (публикация)
     * @request PUT:/api/patient_groups/{service_id}
     * @secure
     */
    apiUpdateApiPatientGroupsServiceIdPut: (
      { serviceId }: ApiUpdateApiPatientGroupsServiceIdPutParams,
      data: BodyApiUpdateApiPatientGroupsServiceIdPut,
      params: RequestParams = {},
    ) =>
      this.request<PatientGroupResponse, void>({
        path: `/api/patient_groups/${serviceId}`,
        method: "PUT",
        body: data,
        secure: true,
        type: ContentType.UrlEncoded,
        format: "json",
        ...params,
      }),
  };
}
