import { TPriority } from '../types/Priority';

export const priorityStyles: Record<TPriority, string> = {
	3: 'bg-priority-high-bg text-priority-high-fg',
	2: 'bg-priority-medium-bg text-priority-medium-fg',
	1: 'bg-priority-low-bg text-priority-low-fg',
	0: 'bg-priority-none-bg text-priority-none-fg',
};

export const getPriorityStyles = (priority: TPriority) => {
	return priorityStyles[priority];
};
