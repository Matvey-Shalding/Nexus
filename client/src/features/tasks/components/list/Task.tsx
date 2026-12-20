'use client';

import { useTaskActions } from '../../hooks/useTaskActions';
import { useTaskController } from '../../hooks/useTaskController';
import { TPriority } from '../../types/Priority';
import { ITask } from '../../types/Task';
import { priorityStyles } from '../../utils/getPriorityStyles';
import { isTaskOverdue } from '../../utils/isTaskOverdue';
import { PriorityBadge } from '../PriorityBadge';
import { TaskLayout } from './TaskLayout';
import { cn } from '@/lib/utils';
import { Calendar } from '@/shared/components/Calendar';
import { Checkbox } from '@/shared/ui/checkbox';
import { DropdownMenu, DropdownMenuContent, DropdownMenuTrigger } from '@/shared/ui/dropdown-menu';
import { Input } from '@/shared/ui/input';
import { Calendar as CalendarIcon, Check, GripVertical, Trash2 } from 'lucide-react';
import React from 'react';

interface Props {
	className?: string;
	task: ITask;
	groupId: string;
}

export const Task: React.FC<Props> = ({ task, groupId }) => {
	const {
		ref,
		isDragging,
		updateTitle,
		title,
		prevServerTitle,
		setPrevServerTitle,
		formattedDate,
		datePopupOpen,
		setDatePopupOpen,
		priorityPopupOpen,
		setPriorityPopupOpen,
	} = useTaskController(task, groupId);

	const { updateDate, updatePriority, updateCompleted, deleteTask } = useTaskActions(
		task,
		setDatePopupOpen,
		setPriorityPopupOpen,
		updateTitle,
		prevServerTitle,
		setPrevServerTitle,
		title,
	);

	const overdue = isTaskOverdue(task.due_date, task.completed, groupId);

	return (
		<TaskLayout
			isDragging={isDragging}
			ref={ref}
			isCompleted={task.completed}
		>
			<div className="col-span-6 flex min-w-0 items-center gap-3">
				<div className="text-text-subtle hover:text-text-muted flex size-8 shrink-0 cursor-grab items-center justify-center rounded-lg opacity-0 transition-opacity group-hover/task:opacity-100">
					<GripVertical className="size-4" />
				</div>

				<Checkbox
					checked={task.completed}
					onCheckedChange={checked => updateCompleted(checked)}
				/>

				<Input
					autoCapitalize="on"
					value={title}
					onChange={e => updateTitle(e.target.value)}
					className={cn(
						'text-text-primary h-9 flex-1 rounded-none border-none bg-transparent px-1 text-base font-medium shadow-none focus-visible:border-none focus-visible:ring-0',
						task.completed && 'text-text-muted line-through',
					)}
				/>
			</div>

			<div className="col-span-3 flex min-w-0 items-center">
				<DropdownMenu
					open={datePopupOpen}
					onOpenChange={setDatePopupOpen}
				>
					<DropdownMenuTrigger
						disabled={task.completed}
						className={cn(
							'flex h-9 w-full items-center gap-2 rounded-lg px-2.5 text-left text-sm transition-colors outline-none',
							overdue ? 'text-danger/85' : 'text-text-muted',
							!task.completed && 'hover:bg-surface hover:text-text-primary',
							!task.completed && overdue && 'hover:text-danger',
							task.completed && 'cursor-default',
						)}
					>
						<CalendarIcon className={cn('size-4 shrink-0', overdue ? 'text-danger/80' : 'text-text-subtle')} />
						<span className="truncate">{formattedDate}</span>
					</DropdownMenuTrigger>
					<DropdownMenuContent
						onPointerDown={e => {
							e.preventDefault();
							e.stopPropagation();
						}}
						className="w-auto p-0"
						align="start"
					>
						<Calendar
							selected={task.due_date ? new Date(task.due_date) : undefined}
							onSelect={updateDate}
						/>
					</DropdownMenuContent>
				</DropdownMenu>
			</div>

			<div className="col-span-2 flex min-w-0 items-center">
				<DropdownMenu
					open={priorityPopupOpen}
					onOpenChange={setPriorityPopupOpen}
				>
					<DropdownMenuTrigger
						disabled={task.completed}
						className={cn(
							'flex h-9 w-full items-center rounded-lg px-2.5 text-left transition-colors outline-none',
							!task.completed && 'hover:bg-surface',
							task.completed && 'cursor-default',
						)}
					>
						<PriorityBadge priority={task.priority} />
					</DropdownMenuTrigger>

					<DropdownMenuContent
						onPointerDown={e => {
							e.preventDefault();
							e.stopPropagation();
						}}
						className="flex min-w-48 flex-col gap-1 p-1.5"
					>
						{Object.keys(priorityStyles).map(key => {
							const priority = Number(key) as TPriority;
							const isSelected = task.priority === priority;

							return (
								<button
									key={key}
									type="button"
									onClick={() => updatePriority(priority)}
									className="hover:bg-surface-hover flex w-full items-center justify-between rounded-lg px-2.5 py-2 text-sm transition-colors"
								>
									<PriorityBadge priority={priority} />
									{isSelected && <Check className="text-accent size-4" />}
								</button>
							);
						})}
					</DropdownMenuContent>
				</DropdownMenu>
			</div>

			<div className="col-span-1 flex items-center justify-end">
				<button
					type="button"
					onClick={() => deleteTask()}
					aria-label="Delete task"
					className="text-text-subtle hover:bg-danger-subtle hover:text-danger flex size-8 items-center justify-center rounded-lg opacity-0 transition-all group-hover/task:opacity-100 focus-visible:opacity-100"
				>
					<Trash2 className="size-4" />
				</button>
			</div>
		</TaskLayout>
	);
};
