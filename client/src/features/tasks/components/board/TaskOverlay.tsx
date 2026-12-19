import { ITask } from '@/features/tasks/types/Task';
import { formatPriority } from '@/features/tasks/utils/formatPriority';
import { getPriorityStyles } from '@/features/tasks/utils/getPriorityStyles';
import { mapDateToClient } from '@/features/tasks/utils/mapDateToClient';
import { cn } from '@/lib/utils';
import { Checkbox } from '@/shared/ui/checkbox';
import { GripVertical } from 'lucide-react';
import React from 'react';

interface Props {
	task: ITask;
}

export const TaskOverlay: React.FC<Props> = ({ task }) => {
	const priorityLabel = formatPriority(task.priority);
	const styleClass = getPriorityStyles(task.priority);
	const date = mapDateToClient(task.due_date);

	return (
		<div className="border-border-strong bg-surface flex w-72 cursor-grabbing flex-col gap-3 rounded-xl border p-3 shadow-xl select-none">
			<div className="flex items-start gap-2">
				<div className="flex shrink-0 items-center gap-1 pt-0.5">
					<GripVertical className="text-text-subtle size-3.5" />
					<Checkbox
						checked={task.completed}
						disabled
						className="pointer-events-none size-4"
					/>
				</div>
				<span
					className={cn(
						'text-text-primary text-sm leading-snug font-medium',
						task.completed && 'text-text-muted line-through',
					)}
				>
					{task.title}
				</span>
			</div>

			<div className="flex items-center gap-1.5 pl-5">
				<span className="text-text-muted px-2 py-0.5 text-xs font-medium">{date}</span>
				{task.priority === 0 ? (
					<span className="text-text-subtle px-2 py-0.5 text-xs">{priorityLabel}</span>
				) : (
					<span className={cn('inline-flex items-center rounded-md px-2 py-0.5 text-xs font-medium', styleClass)}>
						{priorityLabel}
					</span>
				)}
			</div>
		</div>
	);
};
