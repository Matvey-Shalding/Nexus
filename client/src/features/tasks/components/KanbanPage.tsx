'use client';

import { AddTaskTriggerProvider, useAddTaskTrigger } from './AddTaskTriggerContext';
import { useTaskView } from './KanbanProvider';
import { Kanban } from '@/features/tasks';
import { TaskViewSelector } from '@/features/tasks/components/TaskViewSelector';
import { cn } from '@/lib/utils';
import { AppHeaderActions } from '@/shared/components/AppHeaderContext';
import { Button } from '@/shared/ui/button';
import { Plus } from 'lucide-react';

const TasksHeaderActions = () => {
	const { triggerNewTask, canCreateTask } = useAddTaskTrigger();

	return (
		<AppHeaderActions>
			<TaskViewSelector />
			<Button
				type="button"
				size="sm"
				disabled={!canCreateTask}
				onClick={triggerNewTask}
				className="px-4"
			>
				<Plus className="size-4" />
				<span>New task</span>
			</Button>
		</AppHeaderActions>
	);
};

export const KanbanPage = () => {
	const taskView = useTaskView(s => s.taskView);

	return (
		<AddTaskTriggerProvider>
			<div
				className={cn(
					'flex w-full flex-col',
					taskView === 'list' ? 'mx-auto max-w-5xl px-8 py-6' : 'min-h-0 flex-1 overflow-x-auto p-6',
				)}
			>
				<TasksHeaderActions />
				<Kanban />
			</div>
		</AddTaskTriggerProvider>
	);
};
