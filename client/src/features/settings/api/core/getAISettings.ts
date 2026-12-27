import { GetAISettingsResponse } from '../../types/Settings';
import { axiosInstance } from '@/shared/config';
import { ApiRoutes } from '@/shared/config/routes';

export const getAISettings = async () => {
	return (await axiosInstance.get<GetAISettingsResponse>(`${ApiRoutes.AI_SETTINGS}`)).data;
};
