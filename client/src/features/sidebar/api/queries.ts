import { getCurrentUser } from '@/features/auth/api/getCurrentUser';
import { queryOptions } from '@tanstack/react-query';

export const userOptions = queryOptions({ queryKey: ['user'], queryFn: getCurrentUser });
