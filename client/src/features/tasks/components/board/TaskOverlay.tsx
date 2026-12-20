import { PriorityBadge } from '../PriorityBadge';
import { ITask } from '@/features/tasks/types/Task';
import { mapDateToClient } from '@/features/tasks/utils/mapDateToClient';
import { cn } from '@/lib/utils';
import { Checkbox } from '@/shared/ui/checkbox';
import { Calendar as CalendarIcon, GripVertical } from 'lucide-react';
import React from 'react';

interface Props {
	task: ITask;
}

export const TaskOverlay: React.FC<Props> = ({ task }) => {
	const date = mapDateToClient(task.due_date);

	return (
		<div className="border-border-strong bg-surface flex w-80 cursor-grabbing flex-col space-y-3 rounded-xl border p-4 shadow-xl select-none">
			<div className="flex items-start gap-2.5">
				<Checkbox
					checked={task.completed}
					disabled
					className="pointer-events-none mt-0.5"
				/>
				<span
					className={cn(
						'text-text-primary flex-1 text-base leading-snug font-medium',
						task.completed && 'text-text-muted line-through',
					)}
				>
					{task.title}
				</span>
				<GripVertical className="text-text-subtle size-4 shrink-0" />
			</div>

			<div className="flex items-center gap-2">
				<span className="text-text-muted -ml-2 inline-flex h-7 items-center gap-1.5 px-2 text-xs font-medium">
					<CalendarIcon className="text-text-subtle size-3.5 shrink-0" />
					{date}
				</span>
				<PriorityBadge priority={task.priority} />
			</div>
		</div>
	);
};
