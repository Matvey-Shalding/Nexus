import { Account } from '../../types/Account';
import { axiosInstance } from '@/shared/config';
import { ApiRoutes } from '@/shared/config/routes';

export const getTelegramAccount = async () => {
	return await axiosInstance.get<Account | null>(ApiRoutes.ACCOUNT);
};
