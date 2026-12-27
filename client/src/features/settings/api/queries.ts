import { getAISettings } from './core/getAISettings';
import { getProviders } from './providers/getProviders';
import { getTelegramAccount } from './telegram/getTelegramAccount';
import { queryOptions } from '@tanstack/react-query';

export const telegramAccountOptions = () => {
	return queryOptions({
		queryKey: ['account'],
		queryFn: getTelegramAccount,
	});
};

export const providerOptions = () => {
	return queryOptions({
		queryKey: ['ai_providers'],
		queryFn: getProviders,
	});
};

export const aiSettingsOptions = () => {
	return queryOptions({
		queryKey: ['settings'],
		queryFn: getAISettings,
	});
};
