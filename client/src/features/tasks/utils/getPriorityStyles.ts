import { TPriority } from '../types/Priority';

export const priorityStyles: Record<TPriority, string> = {
	3: 'border-danger/25 bg-priority-high-bg text-priority-high-fg',
	2: 'border-warning/25 bg-priority-medium-bg text-priority-medium-fg',
	1: 'border-accent/25 bg-priority-low-bg text-priority-low-fg',
	0: 'border-border-subtle bg-surface text-text-muted',
};

export const priorityDotStyles: Record<TPriority, string> = {
	3: 'bg-priority-high-fg',
	2: 'bg-priority-medium-fg',
	1: 'bg-priority-low-fg',
	0: 'bg-text-subtle',
};

export const PRIORITY_ORDER: TPriority[] = [0, 1, 2, 3];

export const getPriorityStyles = (priority: TPriority) => {
	return priorityStyles[priority];
};
