import { TestConnectionResponse } from '../../types/Provider';
import { axiosInstance } from '@/shared/config';
import { ApiRoutes } from '@/shared/config/routes';

export const testConnection = async (provider_id: number): Promise<TestConnectionResponse> => {
	return (await axiosInstance.post<TestConnectionResponse>(`${ApiRoutes.PROVIDERS}/${provider_id}/test-connection`))
		.data;
};
