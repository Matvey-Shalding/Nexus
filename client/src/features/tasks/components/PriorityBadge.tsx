import { TPriority } from '../types/Priority';
import { formatPriority } from '../utils/formatPriority';
import { getPriorityStyles } from '../utils/getPriorityStyles';
import { cn } from '@/lib/utils';
import { ArrowDown, ArrowUp, Minus } from 'lucide-react';
import React from 'react';

interface Props {
	priority: TPriority;
	className?: string;
}

export const PriorityBadge: React.FC<Props> = ({ priority, className }) => {
	const label = formatPriority(priority);

	if (priority === 0) {
		return <span className={cn('text-text-subtle text-sm', className)}>{label}</span>;
	}

	const Icon = priority === 3 ? ArrowUp : priority === 2 ? Minus : ArrowDown;

	return (
		<span
			className={cn(
				'inline-flex items-center gap-1.5 rounded-md px-2.5 py-1 text-xs font-medium whitespace-nowrap',
				getPriorityStyles(priority),
				className,
			)}
		>
			<Icon className="size-3.5 shrink-0" />
			<span>{label}</span>
		</span>
	);
};
