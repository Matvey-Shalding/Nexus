'use client';

import { useTaskActions } from '../../hooks/useTaskActions';
import { useTaskController } from '../../hooks/useTaskController';
import { TPriority } from '../../types/Priority';
import { ITask } from '../../types/Task';
import { formatPriority } from '../../utils/formatPriority';
import { getPriorityStyles, priorityStyles } from '../../utils/getPriorityStyles';
import { TaskLayout } from './TaskLayout';
import { cn } from '@/lib/utils';
import { Calendar } from '@/shared/components/Calendar';
import { Checkbox } from '@/shared/ui/checkbox';
import { DropdownMenu, DropdownMenuContent, DropdownMenuTrigger } from '@/shared/ui/dropdown-menu';
import { Input } from '@/shared/ui/input';
import { Check, GripVertical, Trash2 } from 'lucide-react';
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
		priorityLabel,
		styleClass,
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

	return (
		<TaskLayout
			isDragging={isDragging}
			ref={ref}
			isCompleted={task.completed}
		>
			<div className="col-span-7 flex min-w-0 items-center gap-2">
				<div className="text-text-subtle hover:text-text-muted flex size-5 shrink-0 cursor-grab items-center justify-center rounded-md opacity-0 transition-opacity group-hover/task:opacity-100">
					<GripVertical className="size-4" />
				</div>

				<Checkbox
					checked={task.completed}
					onCheckedChange={checked => updateCompleted(checked)}
					className="size-4"
				/>

				<Input
					autoCapitalize="on"
					value={title}
					onChange={e => updateTitle(e.target.value)}
					className={cn(
						'text-text-primary h-8 flex-1 rounded-none border-none bg-transparent px-1 text-sm font-medium shadow-none focus-visible:border-none focus-visible:ring-0',
						task.completed && 'text-text-muted line-through',
					)}
				/>
			</div>

			<div className="col-span-2 flex min-w-0 items-center">
				<DropdownMenu
					open={datePopupOpen}
					onOpenChange={setDatePopupOpen}
				>
					<DropdownMenuTrigger
						disabled={task.completed}
						className={cn(
							'text-text-muted flex h-8 w-full items-center rounded-md px-2 text-left text-sm transition-colors outline-none',
							!task.completed && 'hover:bg-surface-hover hover:text-text-primary',
							task.completed && 'cursor-default',
						)}
					>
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
							'flex h-8 w-full items-center rounded-md px-2 text-left transition-colors outline-none',
							!task.completed && 'hover:bg-surface-hover',
							task.completed && 'cursor-default',
						)}
					>
						{task.priority === 0 ? (
							<span className="text-text-subtle text-sm">{priorityLabel}</span>
						) : (
							<span className={cn('inline-flex items-center rounded-md px-2 py-0.5 text-xs font-medium', styleClass)}>
								{priorityLabel}
							</span>
						)}
					</DropdownMenuTrigger>

					<DropdownMenuContent
						onPointerDown={e => {
							e.preventDefault();
							e.stopPropagation();
						}}
						className="flex min-w-44 flex-col gap-1 p-1.5"
					>
						{Object.keys(priorityStyles).map(key => {
							const priority = Number(key) as TPriority;
							const isSelected = task.priority === priority;

							return (
								<button
									key={key}
									type="button"
									onClick={() => updatePriority(priority)}
									className="hover:bg-surface-hover flex w-full items-center justify-between rounded-lg px-2.5 py-1.5 text-sm transition-colors"
								>
									{priority === 0 ? (
										<span className="text-text-subtle">{formatPriority(priority)}</span>
									) : (
										<span
											className={cn(
												'inline-flex items-center rounded-md px-2 py-0.5 text-xs font-medium',
												getPriorityStyles(priority),
											)}
										>
											{formatPriority(priority)}
										</span>
									)}
									{isSelected && <Check className="text-accent size-4" />}
								</button>
							);
						})}
					</DropdownMenuContent>
				</DropdownMenu>
			</div>

			<div className="col-span-1 flex items-center justify-end pr-1">
				<button
					type="button"
					onClick={() => deleteTask()}
					aria-label="Delete task"
					className="text-text-subtle hover:bg-danger-subtle hover:text-danger flex size-7 items-center justify-center rounded-lg opacity-0 transition-all group-hover/task:opacity-100 focus-visible:opacity-100"
				>
					<Trash2 className="size-4" />
				</button>
			</div>
		</TaskLayout>
	);
};
