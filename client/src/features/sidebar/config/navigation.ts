import { Routes } from '@/shared/config/routes';
import { CheckSquare } from 'lucide-react';

export const navigation = [
	{
		title: 'Tasks',
		href: Routes.TASKS,
		icon: CheckSquare,
	},
] as const;
