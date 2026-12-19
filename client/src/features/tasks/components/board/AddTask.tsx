'use client';

import { useAddTaskController } from '../../hooks/useAddTaskController';
import { TPriority } from '../../types/Priority';
import { ITaskGroupDefaultValues } from '../../types/Task';
import { formatPriority } from '../../utils/formatPriority';
import { getPriorityStyles, priorityStyles } from '../../utils/getPriorityStyles';
import { TaskLayout } from './TaskLayout';
import { cn } from '@/lib/utils';
import { Calendar } from '@/shared/components/Calendar';
import { Checkbox } from '@/shared/ui/checkbox';
import { DropdownMenu, DropdownMenuContent, DropdownMenuTrigger } from '@/shared/ui/dropdown-menu';
import { Textarea } from '@/shared/ui/textarea';
import { Check, GripVertical, Plus, Trash2 } from 'lucide-react';
import { AnimatePresence, motion } from 'motion/react';
import React from 'react';

interface Props {
	className?: string;
	defaultValues: ITaskGroupDefaultValues | null;
}

export const AddTask: React.FC<Props> = ({ defaultValues }) => {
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
		priorityLabel,
		styleClass,
	} = useAddTaskController(defaultValues);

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
						className="border-border-subtle text-text-subtle hover:border-border-strong hover:bg-surface-hover/60 hover:text-text-primary flex w-full items-center gap-2 rounded-lg border border-dashed px-3 py-2 text-sm transition-colors"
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
						<div className="flex items-start gap-2">
							<div className="flex shrink-0 items-center gap-1 pt-0.5">
								<div className="text-text-subtle flex size-4 cursor-not-allowed items-center justify-center opacity-40">
									<GripVertical className="size-3.5" />
								</div>

								<Checkbox
									disabled
									className="size-4"
								/>
							</div>

							<Textarea
								autoCapitalize="on"
								autoFocus
								placeholder="Task title..."
								value={title}
								onChange={e => handleTitleUpdate(e.target.value)}
								className="text-text-primary min-h-0 flex-1 rounded-none border-none bg-transparent p-0 text-sm leading-snug font-medium focus-visible:border-none focus-visible:ring-0"
							/>
						</div>

						<div className="flex items-center justify-between gap-2 pl-5">
							<div className="flex min-w-0 flex-wrap items-center gap-1.5">
								<DropdownMenu
									open={datePopupOpen}
									onOpenChange={setDatePopupOpen}
								>
									<DropdownMenuTrigger className="text-text-muted hover:bg-surface-hover hover:text-text-primary flex items-center rounded-md px-2 py-0.5 text-xs font-medium transition-colors outline-none">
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
									<DropdownMenuTrigger
										className={cn(
											'hover:bg-surface-hover flex items-center rounded-md px-2 py-0.5 text-xs transition-colors outline-none',
											priority !== 0 && 'font-medium',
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
											const currentPriority = Number(key) as TPriority;
											const isSelected = currentPriority === priority;

											return (
												<button
													key={key}
													type="button"
													onClick={() => handlePriorityUpdate(currentPriority)}
													className="hover:bg-surface-hover flex w-full items-center justify-between rounded-lg px-2.5 py-1.5 text-sm transition-colors"
												>
													{currentPriority === 0 ? (
														<span className="text-text-subtle">{formatPriority(currentPriority)}</span>
													) : (
														<span
															className={cn(
																'inline-flex items-center rounded-md px-2 py-0.5 text-xs font-medium',
																getPriorityStyles(currentPriority),
															)}
														>
															{formatPriority(currentPriority)}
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
								onClick={() => reset()}
								aria-label="Discard task"
								className="text-text-subtle hover:bg-danger-subtle hover:text-danger flex size-6 shrink-0 items-center justify-center rounded-lg transition-colors"
							>
								<Trash2 className="size-3.5" />
							</button>
						</div>
					</TaskLayout>
				</motion.div>
			)}
		</AnimatePresence>
	);
};
