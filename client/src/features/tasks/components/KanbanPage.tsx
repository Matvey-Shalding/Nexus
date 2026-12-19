'use client';

import { useTaskView } from './KanbanProvider';
import { Kanban } from '@/features/tasks';
import { TaskViewSelector } from '@/features/tasks/components/TaskViewSelector';
import { cn } from '@/lib/utils';
import { AppHeaderActions } from '@/shared/components/AppHeaderContext';

export const KanbanPage = () => {
	const state = useTaskView(state => state);

	return (
		<div
			className={cn(
				'flex w-full flex-col',
				state.taskView === 'list' ? 'px-6 py-4' : 'min-h-0 flex-1 overflow-x-auto px-6 py-4',
			)}
		>
			<AppHeaderActions>
				<TaskViewSelector state={state} />
			</AppHeaderActions>

			<Kanban />
		</div>
	);
};
