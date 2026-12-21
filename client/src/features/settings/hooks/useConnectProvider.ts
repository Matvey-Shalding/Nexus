'use client';

import { connectProvider } from '../api/providers/connectProvider';
import { providerOptions } from '../api/queries';
import { ConnectProviderRequest } from '../types/Provider';
import { useMutation, useQueryClient } from '@tanstack/react-query';
import { useState } from 'react';
import { toast } from 'sonner';

export const useConnectProvider = (handleOpenChange: (open: boolean) => void, id: number) => {
	const [config, setConfig] = useState<ConnectProviderRequest>({});

	const reset = () => {
		setConfig({});
	};

	const queryClient = useQueryClient();

	const { mutate: connect, isPending } = useMutation({
		mutationFn: (data: ConnectProviderRequest) => {
			const promise = connectProvider(data, id);

			toast.promise(promise, {
				loading: 'Connecting provider...',
				success: () => {
					handleOpenChange(false);
					reset();
					return 'Provider connected successfully!';
				},
				error: 'Something went wrong. Try again',
			});

			return promise;
		},
		onSuccess: () => {
			return queryClient.invalidateQueries({
				queryKey: providerOptions().queryKey,
			});
		},
	});

	return { connectProvider: connect, isPending, config, setConfig, reset };
};
