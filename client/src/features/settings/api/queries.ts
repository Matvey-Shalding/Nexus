import { getAccount } from './getAccount';
import { queryOptions } from '@tanstack/react-query';

export const accountOptions = () => {
	return queryOptions({ queryKey: ['account'], queryFn: getAccount });
};
