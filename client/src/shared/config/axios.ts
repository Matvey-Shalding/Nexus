import { AUTH_PREFIX, ApiRoutes, Routes } from './routes';
import { refresh, useAuthStore } from '@/features/auth';
import axios, { CanceledError, InternalAxiosRequestConfig } from 'axios';

export const axiosInstance = axios.create({
	baseURL: process.env.NEXT_PUBLIC_API_URL,
	withCredentials: true,
});

const normalizePath = (url: string) => url.split('?')[0].replace(/\/+$/, '');

const AUTH_ROUTES = new Set([ApiRoutes.LOGIN, ApiRoutes.REGISTER, ApiRoutes.REFRESH].map(normalizePath));

const isAuthRoute = (url?: string) => !!url && AUTH_ROUTES.has(normalizePath(url));

let refreshPromise: Promise<string | null> | null = null;
let isRedirectingToLogin = false;

const redirectToLogin = () => {
	if (typeof window === 'undefined' || isRedirectingToLogin) return;
	if (window.location.pathname.startsWith(AUTH_PREFIX)) return;

	isRedirectingToLogin = true;
	window.location.replace(Routes.LOGIN);
};

const refreshAccessToken = (): Promise<string | null> => {
	if (isRedirectingToLogin) return Promise.resolve(null);

	if (!refreshPromise) {
		refreshPromise = refresh()
			.then(response => {
				const token: string = response.data.access_token;
				useAuthStore.getState().setAccessToken(token);
				return token;
			})
			.catch(() => {
				useAuthStore.getState().clearAccessToken();
				redirectToLogin();
				return null;
			})
			.finally(() => {
				refreshPromise = null;
			});
	}

	return refreshPromise;
};

axiosInstance.interceptors.request.use(async config => {
	// Do not gate auth endpoints on having a token (prevents deadlock)
	if (isAuthRoute(config.url)) return config;

	const token = useAuthStore.getState().accessToken ?? (await refreshAccessToken());

	if (!token) {
		return Promise.reject(new CanceledError('Session expired'));
	}

	config.headers.Authorization = `Bearer ${token}`;
	return config;
});

type RetriableConfig = InternalAxiosRequestConfig & { _retry?: boolean };

axiosInstance.interceptors.response.use(
	response => response,
	async error => {
		const config = error.config as RetriableConfig | undefined;

		// Non-401 errors (including CanceledError from the request interceptor)
		// and auth routes should not wipe a valid token or trigger another refresh.
		if (error.response?.status !== 401 || !config || isAuthRoute(config.url)) {
			return Promise.reject(error);
		}

		// If the retried request still comes back 401, the session is invalid.
		if (config._retry) {
			useAuthStore.getState().clearAccessToken();
			redirectToLogin();
			return Promise.reject(error);
		}

		config._retry = true;

		const token = await refreshAccessToken();

		if (!token) {
			return Promise.reject(error);
		}

		return axiosInstance(config);
	},
);
