import { UpdateSettingsRequest } from '../../types/Settings';
import { axiosInstance } from '@/shared/config';
import { ApiRoutes } from '@/shared/config/routes';

export const updateSettings = async (data: UpdateSettingsRequest) => {
	await axiosInstance.patch(ApiRoutes.SETTINGS, data);
};
