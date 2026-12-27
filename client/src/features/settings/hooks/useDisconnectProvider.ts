'use client';

import { disconnectProvider } from '../api/providers/disconnectProvider';
import { aiSettingsOptions, providerOptions } from '../api/queries';
import { ProviderItem } from '../types/Provider';
import { useMutation, useQueryClient } from '@tanstack/react-query';
import { AxiosError } from 'axios';
import { useState } from 'react';
import { toast } from 'sonner';

export const useDisconnectProvider = (user_providers: ProviderItem[], id: number) => {
	const activeConfig = user_providers[0];
	const isConnected = Boolean(activeConfig);
	const [isDialogOpen, setIsDialogOpen] = useState(false);

	const queryClient = useQueryClient();

	const { mutateAsync: disconnect, isPending } = useMutation({
		mutationKey: ['disconnect_provider', id],
		mutationFn: () => {
			const promise = disconnectProvider(id);

			toast.promise(promise, {
				loading: 'Disconnecting provider...',
				success: 'Provider disconnected',
				error: (error: unknown) => {
					if (error instanceof AxiosError && typeof error.response?.data?.detail === 'string') {
						return error.response.data.detail;
					}
					return 'Failed to disconnect provider. Please try again.';
				},
			});

			return promise;
		},
		onSuccess: () => {
			return Promise.all([
				queryClient.invalidateQueries({ queryKey: providerOptions().queryKey }),
				queryClient.invalidateQueries({ queryKey: aiSettingsOptions().queryKey }),
			]);
		},
	});

	return {
		isConnected,
		activeConfig,
		isDialogOpen,
		setIsDialogOpen,
		disconnectProvider: disconnect,
		isPending,
	};
};
