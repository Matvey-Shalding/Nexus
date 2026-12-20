import { TPriority } from '../types/Priority';
import { formatPriority } from '../utils/formatPriority';
import { getPriorityStyles, priorityDotStyles } from '../utils/getPriorityStyles';
import { cn } from '@/lib/utils';
import React from 'react';

interface Props {
	priority: TPriority;
	className?: string;
}

export const PriorityBadge: React.FC<Props> = ({ priority, className }) => {
	const label = formatPriority(priority);

	return (
		<span
			className={cn(
				'inline-flex h-7 items-center gap-2 rounded-md border px-3 text-xs font-medium whitespace-nowrap transition-colors',
				getPriorityStyles(priority),
				className,
			)}
		>
			<span
				aria-hidden="true"
				className={cn('size-2 shrink-0 rounded-full', priorityDotStyles[priority])}
			/>
			<span>{label}</span>
		</span>
	);
};
