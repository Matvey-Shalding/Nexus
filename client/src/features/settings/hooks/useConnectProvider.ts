'use client';

import { connectProvider } from '../api/providers/connectProvider';
import { aiSettingsOptions, providerOptions } from '../api/queries';
import { TConnectProviderSchema, connectProviderSchema } from '../schemas/connectProviderSchema';
import { ConnectProviderRequest } from '../types/Provider';
import { zodResolver } from '@hookform/resolvers/zod';
import { useMutation, useQueryClient } from '@tanstack/react-query';
import { AxiosError } from 'axios';
import { useMemo } from 'react';
import { useForm } from 'react-hook-form';
import { toast } from 'sonner';

const DEFAULT_VALUES: TConnectProviderSchema = {
	api_key: '',
	base_url: '',
	default_model: '',
};

function getErrorMessage(error: unknown): string {
	if (error instanceof AxiosError) {
		const detail = error.response?.data?.detail;
		if (typeof detail === 'string' && detail.trim()) {
			return detail;
		}
	}
	return 'Failed to connect provider. Please try again.';
}

export const useConnectProvider = (
	handleOpenChange: (open: boolean) => void,
	id: number,
	requires_api_key: boolean,
	requires_base_url: boolean,
	requires_model_name: boolean,
) => {
	const queryClient = useQueryClient();

	const schema = useMemo(
		() => connectProviderSchema(requires_api_key, requires_base_url, requires_model_name),
		[requires_api_key, requires_base_url, requires_model_name],
	);

	const { handleSubmit, control, reset } = useForm<TConnectProviderSchema>({
		resolver: zodResolver(schema),
		defaultValues: DEFAULT_VALUES,
	});

	const { mutate: connect, isPending } = useMutation({
		mutationFn: (data: TConnectProviderSchema) => {
			const apiKey = data.api_key?.trim();
			const baseUrl = data.base_url?.trim();
			const defaultModel = data.default_model?.trim();

			const payload: ConnectProviderRequest = {
				...(apiKey ? { api_key: apiKey } : {}),
				...(baseUrl ? { base_url: baseUrl } : {}),
				...(defaultModel ? { default_model: defaultModel } : {}),
			};

			return connectProvider(payload, id);
		},
		onMutate: () => {
			return { toastId: toast.loading('Connecting provider...') };
		},
		onSuccess: (_data, _variables, context) => {
			toast.success('Provider connected successfully', { id: context?.toastId });
			handleOpenChange(false);
			reset(DEFAULT_VALUES);

			return Promise.all([
				queryClient.invalidateQueries({ queryKey: providerOptions().queryKey }),
				queryClient.invalidateQueries({ queryKey: aiSettingsOptions().queryKey }),
			]);
		},
		onError: (error, _variables, context) => {
			toast.error(getErrorMessage(error), { id: context?.toastId });
		},
	});

	return {
		connectProvider: connect,
		isPending,
		reset: () => reset(DEFAULT_VALUES),
		handleSubmit,
		control,
	};
};
