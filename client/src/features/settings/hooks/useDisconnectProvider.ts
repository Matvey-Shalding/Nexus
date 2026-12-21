import { disconnectProvider } from '../api/providers/disconnectProvider';
import { providerOptions } from '../api/queries';
import { ProviderItem } from '../types/Provider';
import { useMutation, useQueryClient } from '@tanstack/react-query';
import { useState } from 'react';
import { toast } from 'sonner';

export const useDisconnectProvider = (user_providers: ProviderItem[], id: number) => {
	const isConnected = user_providers.length > 0;
	const activeConfig = user_providers[0];
	const keyHint = activeConfig?.key_hint;
	const [isDialogOpen, setIsDialogOpen] = useState(false);

	const queryClient = useQueryClient();

	const { mutateAsync: disconnect, isPending } = useMutation({
		mutationKey: [providerOptions().queryKey],
		mutationFn: () => {
			const promise = disconnectProvider(id);

			toast.promise(promise, {
				loading: 'Disconnecting provider...',
				success: 'Provider disconnected successfully!',
				error: 'Something went wrong. Try again',
			});

			return promise;
		},
		onSuccess: () => {
			queryClient.invalidateQueries({
				queryKey: providerOptions().queryKey,
			});
		},
	});

	return { isConnected, keyHint, isDialogOpen, setIsDialogOpen, disconnectProvider: disconnect, isPending };
};
