import { PriorityBadge } from '../PriorityBadge';
import { ITask } from '@/features/tasks/types/Task';
import { mapDateToClient } from '@/features/tasks/utils/mapDateToClient';
import { Checkbox } from '@/shared/ui/checkbox';
import { Calendar as CalendarIcon, GripVertical } from 'lucide-react';
import React from 'react';

interface Props {
	task: ITask;
}

export const TaskOverlay: React.FC<Props> = ({ task }) => {
	const date = mapDateToClient(task.due_date);

	return (
		<div className="border-border-strong bg-surface grid min-h-13 w-full cursor-grabbing grid-cols-12 items-center gap-4 rounded-xl border px-3 py-3.5 shadow-xl select-none">
			<div className="col-span-6 flex min-w-0 items-center gap-3">
				<div className="flex size-8 shrink-0 items-center justify-center">
					<GripVertical className="text-text-subtle size-4" />
				</div>
				<Checkbox
					checked={task.completed}
					disabled
					className="pointer-events-none"
				/>
				<span className="text-text-primary truncate px-1 text-base font-medium">{task.title}</span>
			</div>

			<div className="col-span-3 flex items-center gap-2 px-2.5">
				<CalendarIcon className="text-text-subtle size-4 shrink-0" />
				<span className="text-text-muted truncate text-sm">{date}</span>
			</div>

			<div className="col-span-2 px-2.5">
				<PriorityBadge priority={task.priority} />
			</div>

			<div className="col-span-1" />
		</div>
	);
};
