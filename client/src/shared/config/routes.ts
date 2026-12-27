export const AUTH_PREFIX = '/auth';
export const APP_PREFIX = '/app';

export const Routes = {
	LOGIN: `${AUTH_PREFIX}/login`,
	REGISTER: `${AUTH_PREFIX}/register`,

	DASHBOARD: `${APP_PREFIX}/dashboard`,
	KANBAN: `${APP_PREFIX}/kanban`,
	TASKS: `${APP_PREFIX}/tasks`,
	TIME_BLOCKING: `${APP_PREFIX}/time-blocking`,
	POMODORO: `${APP_PREFIX}/pomodoro`,
	NOTES: `${APP_PREFIX}/notes`,
	PROFILE: `${APP_PREFIX}/profile`,
	SETTINGS: `${APP_PREFIX}/settings`,
	SETTINGS_PROFILE: `${APP_PREFIX}/settings/profile`,
	SETTINGS_APPEARANCE: `${APP_PREFIX}/settings/appearance`,
	SETTINGS_AI: `${APP_PREFIX}/settings/ai`,
	SETTINGS_TELEGRAM: `${APP_PREFIX}/settings/telegram`,

	DEFAULT: `${APP_PREFIX}/tasks`,
} as const;

export const ApiRoutes = {
	REGISTER: `${AUTH_PREFIX}/register`,
	LOGIN: `${AUTH_PREFIX}/login`,
	LOGOUT: `${AUTH_PREFIX}/logout`,
	REFRESH: `${AUTH_PREFIX}/refresh`,
	USER: '/users/me',
	TASKS: '/tasks/',
	LINK: '/telegram/link',
	ACCOUNT: '/telegram/account',
	PROVIDERS: '/ai/providers',
	SETTINGS: '/settings',
	AI_SETTINGS: '/settings/ai',
} as const;
