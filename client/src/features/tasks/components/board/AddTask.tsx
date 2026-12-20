'use client';

import { useAddTaskController } from '../../hooks/useAddTaskController';
import { TPriority } from '../../types/Priority';
import { ITaskGroupDefaultValues } from '../../types/Task';
import { priorityStyles } from '../../utils/getPriorityStyles';
import { useAddTaskTrigger } from '../AddTaskTriggerContext';
import { PriorityBadge } from '../PriorityBadge';
import { TaskLayout } from './TaskLayout';
import { cn } from '@/lib/utils';
import { Calendar } from '@/shared/components/Calendar';
import { Checkbox } from '@/shared/ui/checkbox';
import { DropdownMenu, DropdownMenuContent, DropdownMenuTrigger } from '@/shared/ui/dropdown-menu';
import { Textarea } from '@/shared/ui/textarea';
import { Calendar as CalendarIcon, Check, GripVertical, Plus, Trash2 } from 'lucide-react';
import { AnimatePresence, motion } from 'motion/react';
import React, { useEffect, useRef } from 'react';

interface Props {
	className?: string;
	groupId?: string;
	defaultValues: ITaskGroupDefaultValues | null;
}

export const AddTask: React.FC<Props> = ({ groupId, defaultValues }) => {
	const {
		mode,
		setMode,
		title,
		date,
		taskRef,
		priority,
		handleTitleUpdate,
		handlePriorityUpdate,
		handleDateUpdate,
		datePopupOpen,
		setDatePopupOpen,
		priorityPopupOpen,
		setPriorityPopupOpen,
		reset,
		formattedDate,
	} = useAddTaskController(defaultValues);

	const { pendingNewTask } = useAddTaskTrigger();
	const handledNonceRef = useRef<number | null>(null);

	useEffect(() => {
		if (
			groupId &&
			pendingNewTask &&
			pendingNewTask.groupId === groupId &&
			handledNonceRef.current !== pendingNewTask.nonce
		) {
			handledNonceRef.current = pendingNewTask.nonce;
			setMode('focused');
		}
	}, [groupId, pendingNewTask, setMode]);

	useEffect(() => {
		if (mode === 'focused' && taskRef.current) {
			taskRef.current.scrollIntoView({ behavior: 'smooth', block: 'nearest' });
		}
	}, [mode, taskRef]);

	return (
		<AnimatePresence
			mode="wait"
			initial={false}
		>
			{mode === 'default' ? (
				<motion.div
					key="add-task-button"
					initial={{ opacity: 0, y: -4 }}
					animate={{ opacity: 1, y: 0 }}
					exit={{ opacity: 0, y: -4 }}
					transition={{ duration: 0.15, ease: 'easeOut' }}
					className="w-full"
				>
					<button
						type="button"
						onClick={() => setMode('focused')}
						className="border-border-subtle text-text-muted hover:border-border-strong hover:bg-surface-hover hover:text-text-primary flex h-10 w-full items-center justify-center gap-2 rounded-lg border border-dashed px-3 text-sm font-medium transition-colors"
					>
						<Plus className="size-4" />
						<span>Add task</span>
					</button>
				</motion.div>
			) : (
				<motion.div
					key="add-task-wrapper"
					initial={{ opacity: 0, y: -4 }}
					animate={{ opacity: 1, y: 0 }}
					exit={{ opacity: 0, y: -4 }}
					transition={{ duration: 0.15, ease: 'easeOut' }}
				>
					<TaskLayout
						disableAnimation
						taskRef={taskRef}
					>
						<div className="flex items-start gap-2.5">
							<div className="flex shrink-0 items-center gap-1 pt-0.5">
								<Checkbox disabled />
							</div>

							<Textarea
								autoCapitalize="on"
								autoFocus
								placeholder="Task title..."
								value={title}
								onChange={e => handleTitleUpdate(e.target.value)}
								className="text-text-primary min-h-0 flex-1 rounded-none border-none bg-transparent p-0 text-base leading-snug font-medium focus-visible:border-none focus-visible:ring-0"
							/>

							<div className="text-text-subtle flex size-7 shrink-0 cursor-not-allowed items-center justify-center opacity-40">
								<GripVertical className="size-4" />
							</div>
						</div>

						<div className="flex items-center justify-between gap-2">
							<div className="flex min-w-0 flex-wrap items-center gap-2">
								<DropdownMenu
									open={datePopupOpen}
									onOpenChange={setDatePopupOpen}
								>
									<DropdownMenuTrigger className="text-text-muted hover:bg-surface-hover hover:text-text-primary flex items-center gap-1.5 rounded-md px-2 py-1 text-sm transition-colors outline-none">
										<CalendarIcon className="text-text-subtle size-4 shrink-0" />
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
											selected={date ? new Date(date) : undefined}
											onSelect={handleDateUpdate}
										/>
									</DropdownMenuContent>
								</DropdownMenu>

								<DropdownMenu
									open={priorityPopupOpen}
									onOpenChange={setPriorityPopupOpen}
								>
									<DropdownMenuTrigger className="hover:bg-surface-hover flex items-center rounded-md px-1 py-0.5 transition-colors outline-none">
										<PriorityBadge priority={priority} />
									</DropdownMenuTrigger>

									<DropdownMenuContent
										onPointerDown={e => {
											e.preventDefault();
											e.stopPropagation();
										}}
										className="flex min-w-48 flex-col gap-1 p-1.5"
									>
										{Object.keys(priorityStyles).map(key => {
											const currentPriority = Number(key) as TPriority;
											const isSelected = currentPriority === priority;

											return (
												<button
													key={key}
													type="button"
													onClick={() => handlePriorityUpdate(currentPriority)}
													className={cn(
														'hover:bg-surface-hover flex w-full items-center justify-between rounded-lg px-2.5 py-2 text-sm transition-colors',
													)}
												>
													<PriorityBadge priority={currentPriority} />
													{isSelected && <Check className="text-accent size-4" />}
												</button>
											);
										})}
									</DropdownMenuContent>
								</DropdownMenu>
							</div>

							<button
								type="button"
								onClick={() => reset()}
								aria-label="Discard task"
								className="text-text-subtle hover:bg-danger-subtle hover:text-danger flex size-8 shrink-0 items-center justify-center rounded-lg transition-colors"
							>
								<Trash2 className="size-4" />
							</button>
						</div>
					</TaskLayout>
				</motion.div>
			)}
		</AnimatePresence>
	);
};
