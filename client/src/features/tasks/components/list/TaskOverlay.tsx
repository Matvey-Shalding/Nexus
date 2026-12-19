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
		<div className="border-border-strong bg-surface grid min-h-11 w-full cursor-grabbing grid-cols-12 items-center gap-2 rounded-xl border px-2 py-1.5 shadow-xl select-none">
			<div className="col-span-7 flex min-w-0 items-center gap-2">
				<GripVertical className="text-text-subtle size-4 shrink-0" />
				<Checkbox
					checked={task.completed}
					disabled
					className="pointer-events-none size-4"
				/>
				<span className="text-text-primary truncate px-1 text-sm font-medium">{task.title}</span>
			</div>

			<div className="col-span-2 px-2">
				<span className="text-text-muted truncate text-sm">{date}</span>
			</div>

			<div className="col-span-2 px-2">
				{task.priority === 0 ? (
					<span className="text-text-subtle text-sm">{priorityLabel}</span>
				) : (
					<span className={cn('inline-flex items-center rounded-md px-2 py-0.5 text-xs font-medium', styleClass)}>
						{priorityLabel}
					</span>
				)}
			</div>

			<div className="col-span-1" />
		</div>
	);
};
