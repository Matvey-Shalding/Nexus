import { axiosInstance } from '@/shared/config';
import { ApiRoutes } from '@/shared/config/routes';

export const disconnectProvider = async (providerId: number) => {
	await axiosInstance.delete(ApiRoutes.PROVIDERS + '/' + providerId);
};
