'use client';

import { updateSettings } from '../api/core/updateSettings';
import { aiSettingsOptions } from '../api/queries';
import { UpdateSettingsRequest } from '../types/Settings';
import { useMutation, useQueryClient } from '@tanstack/react-query';
import { AxiosError } from 'axios';
import { toast } from 'sonner';

function getSuccessMessage(data: UpdateSettingsRequest): string {
	if (typeof data.ai_enabled === 'boolean') {
		return data.ai_enabled ? 'AI features enabled' : 'AI features disabled';
	}
	if (data.default_user_provider_id !== undefined) {
		return 'Default AI provider updated';
	}
	return 'Settings updated';
}

function getErrorMessage(error: unknown): string {
	if (error instanceof AxiosError) {
		const detail = error.response?.data?.detail;
		if (typeof detail === 'string' && detail.trim()) {
			return detail;
		}
	}
	return 'Failed to update settings. Please try again.';
}

export const useUpdateSettings = () => {
	const queryClient = useQueryClient();
	const settingsKey = aiSettingsOptions().queryKey;

	const { mutate: update, isPending } = useMutation({
		mutationFn: (data: UpdateSettingsRequest) => updateSettings(data),
		onMutate: async data => {
			await queryClient.cancelQueries({ queryKey: settingsKey });
			const previousSettings = queryClient.getQueryData(settingsKey);

			queryClient.setQueryData(settingsKey, prev => {
				if (!prev) return prev;
				return {
					...prev,
					...(data.ai_enabled !== undefined && { ai_enabled: data.ai_enabled }),
					...(data.default_user_provider_id !== undefined && {
						default_user_provider_id: data.default_user_provider_id,
					}),
				};
			});

			return { previousSettings };
		},
		onSuccess: (_result, variables) => {
			toast.success(getSuccessMessage(variables));
		},
		onError: (error, _variables, context) => {
			if (context?.previousSettings !== undefined) {
				queryClient.setQueryData(settingsKey, context.previousSettings);
			}
			toast.error(getErrorMessage(error));
		},
		onSettled: () => {
			return queryClient.invalidateQueries({ queryKey: settingsKey });
		},
	});

	return { update, isUpdating: isPending };
};
