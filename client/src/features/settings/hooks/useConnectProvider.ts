'use client';

import { connectProvider } from '../api/providers/connectProvider';
import { providerOptions } from '../api/queries';
import { TConnectProviderSchema, connectProviderSchema } from '../schemas/connectProviderSchema';
import { ConnectProviderRequest } from '../types/Provider';
import { zodResolver } from '@hookform/resolvers/zod';
import { useMutation, useQueryClient } from '@tanstack/react-query';
import { useForm } from 'react-hook-form';
import { toast } from 'sonner';

export const useConnectProvider = (
	handleOpenChange: (open: boolean) => void,
	id: number,
	requires_api_key: boolean,
	requires_base_url: boolean,
	requires_model_name: boolean,
) => {
	const queryClient = useQueryClient();

	const {
		handleSubmit,
		control,
		formState: { isSubmitting },
		reset,
	} = useForm<TConnectProviderSchema>({
		resolver: zodResolver(connectProviderSchema(requires_api_key, requires_base_url, requires_model_name)),
	});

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

	return { connectProvider: connect, isSubmitting, reset, handleSubmit, control };
};
