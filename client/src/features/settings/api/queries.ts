import { getAccount } from './getAccount';
import { getProviders } from './getProviders';
import { queryOptions } from '@tanstack/react-query';

export const accountOptions = () => {
	return queryOptions({ queryKey: ['account'], queryFn: getAccount });
};

export const providerOptions = () => {
	return queryOptions({
		queryKey: ['ai_providers'],
		queryFn: getProviders,
	});
};
