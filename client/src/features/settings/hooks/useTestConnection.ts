'use client';

import { testConnection } from '../api/providers/testConnection';
import { useMutation } from '@tanstack/react-query';

export const useTestConnection = (providerId: number) => {
	const {
		mutate: runTest,
		data,
		isPending,
		isError: isRequestError,
		reset,
	} = useMutation({
		mutationFn: () => testConnection(providerId),
	});

	return {
		runTest,
		data,
		isPending,
		isRequestError,
		reset,
	};
};
