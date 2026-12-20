'use client';

import { AddTaskTriggerProvider, useAddTaskTrigger } from './AddTaskTriggerContext';
import { useTaskView } from './KanbanProvider';
import { Kanban } from '@/features/tasks';
import { TaskViewSelector } from '@/features/tasks/components/TaskViewSelector';
import { cn } from '@/lib/utils';
import { Button } from '@/shared/ui/button';
import { Plus } from 'lucide-react';

const TasksPageHeader = ({ isListView }: { isListView: boolean }) => {
	const { triggerNewTask, canCreateTask } = useAddTaskTrigger();

	return (
		<div
			className={cn(
				'flex w-full items-center justify-between gap-4 py-5',
				isListView ? 'mx-auto max-w-5xl px-6' : 'px-6',
			)}
		>
			<h1 className="font-heading text-text-primary text-2xl font-semibold tracking-tight">Tasks</h1>

			<div className="flex shrink-0 items-center gap-2.5">
				<TaskViewSelector />
				<Button
					type="button"
					size="sm"
					disabled={!canCreateTask}
					onClick={triggerNewTask}
					className="h-9 px-4"
				>
					<Plus className="size-4" />
					<span>New task</span>
				</Button>
			</div>
		</div>
	);
};

export const KanbanPage = () => {
	const taskView = useTaskView(s => s.taskView);
	const isListView = taskView === 'list';

	return (
		<AddTaskTriggerProvider>
			<div className={cn('flex w-full flex-col', !isListView && 'min-h-0 flex-1')}>
				<TasksPageHeader isListView={isListView} />

				<div
					className={cn(
						'flex w-full flex-col',
						isListView ? 'mx-auto max-w-5xl px-6 pb-10' : 'min-h-0 flex-1 overflow-x-auto px-6 pb-6',
					)}
				>
					<Kanban />
				</div>
			</div>
		</AddTaskTriggerProvider>
	);
};
