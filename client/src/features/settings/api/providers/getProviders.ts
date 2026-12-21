import { GetProviderResponse } from '../../types/Provider';
import { axiosInstance } from '@/shared/config';
import { ApiRoutes } from '@/shared/config/routes';

export const getProviders = async () => {
	return (await axiosInstance.get<GetProviderResponse>(ApiRoutes.PROVIDERS)).data;
};
