'use client';

import { TPriority } from '../types/Priority';
import { formatPriority } from '../utils/formatPriority';
import { PRIORITY_ORDER, priorityDotStyles } from '../utils/getPriorityStyles';
import { cn } from '@/lib/utils';
import { DropdownMenuContent } from '@/shared/ui/dropdown-menu';
import { Check } from 'lucide-react';
import React from 'react';

interface Props {
	selectedPriority: TPriority;
	onSelect: (priority: TPriority) => void;
}

export const PriorityMenuContent: React.FC<Props> = ({ selectedPriority, onSelect }) => {
	return (
		<DropdownMenuContent
			onPointerDown={e => {
				e.preventDefault();
				e.stopPropagation();
			}}
			className="border-border-subtle bg-surface w-44 min-w-44 space-y-0.5 rounded-xl border p-1.5 shadow-lg"
		>
			{PRIORITY_ORDER.map(priority => {
				const isSelected = selectedPriority === priority;

				return (
					<button
						key={priority}
						type="button"
						onClick={() => onSelect(priority)}
						className="text-text-primary hover:bg-surface-hover flex h-9 w-full items-center justify-between rounded-lg px-2.5 text-sm font-medium transition-colors"
					>
						<span className="flex items-center gap-2.5">
							<span
								aria-hidden="true"
								className={cn('size-2 shrink-0 rounded-full', priorityDotStyles[priority])}
							/>
							<span>{formatPriority(priority)}</span>
						</span>
						{isSelected && <Check className="text-accent size-4 shrink-0" />}
					</button>
				);
			})}
		</DropdownMenuContent>
	);
};
