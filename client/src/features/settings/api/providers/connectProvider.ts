import { ConnectProviderRequest } from '../../types/Provider';
import { axiosInstance } from '@/shared/config';
import { ApiRoutes } from '@/shared/config/routes';

export const connectProvider = async (request: ConnectProviderRequest, providerId: number) => {
	await axiosInstance.post(ApiRoutes.PROVIDERS + '/' + providerId, request);
};
