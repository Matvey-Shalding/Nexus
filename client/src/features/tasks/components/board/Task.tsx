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
import { Textarea } from '@/shared/ui/textarea';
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
			<div className="flex items-start gap-2">
				<div className="flex shrink-0 items-center gap-1 pt-0.5">
					<div className="text-text-subtle hover:text-text-muted flex size-4 cursor-grab items-center justify-center rounded-md opacity-0 transition-opacity group-hover/task:opacity-100">
						<GripVertical className="size-3.5" />
					</div>

					<Checkbox
						checked={task.completed}
						onCheckedChange={updateCompleted}
						className="size-4"
					/>
				</div>

				<Textarea
					autoCapitalize="on"
					value={title}
					onChange={e => updateTitle(e.target.value)}
					className={cn(
						'text-text-primary min-h-0 flex-1 rounded-none border-none bg-transparent p-0 text-sm leading-snug font-medium focus-visible:border-none focus-visible:ring-0',
						task.completed && 'text-text-muted line-through',
					)}
				/>
			</div>

			<div className="flex items-center justify-between gap-2 pl-5">
				<div className="flex min-w-0 flex-wrap items-center gap-1.5">
					<DropdownMenu
						open={datePopupOpen}
						onOpenChange={setDatePopupOpen}
					>
						<DropdownMenuTrigger
							disabled={task.completed}
							className={cn(
								'text-text-muted flex items-center rounded-md px-2 py-0.5 text-xs font-medium transition-colors outline-none',
								!task.completed && 'hover:bg-surface-hover hover:text-text-primary',
								task.completed && 'cursor-default',
							)}
						>
							<span>{formattedDate}</span>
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

					<DropdownMenu
						open={priorityPopupOpen}
						onOpenChange={setPriorityPopupOpen}
					>
						<DropdownMenuTrigger
							disabled={task.completed}
							className={cn(
								'flex items-center rounded-md transition-colors outline-none',
								task.priority === 0 ? 'px-2 py-0.5 text-xs' : 'px-2 py-0.5 text-xs font-medium',
								!task.completed && 'hover:bg-surface-hover',
								task.completed && 'cursor-default',
								styleClass,
							)}
						>
							<span>{priorityLabel}</span>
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

				<button
					type="button"
					onClick={() => deleteTask()}
					aria-label="Delete task"
					className="text-text-subtle hover:bg-danger-subtle hover:text-danger flex size-6 shrink-0 items-center justify-center rounded-lg opacity-0 transition-all group-hover/task:opacity-100 focus-visible:opacity-100"
				>
					<Trash2 className="size-3.5" />
				</button>
			</div>
		</TaskLayout>
	);
};
