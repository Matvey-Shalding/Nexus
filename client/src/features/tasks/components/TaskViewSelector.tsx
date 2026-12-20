'use client';

import { taskGroupByOptions, taskSortByOptions, taskSortOrderOptions, taskViewOptions } from '../config/taskViewConfig';
import { useTaskView } from './KanbanProvider';
import { TaskViewSelectorFilter } from './TaskViewSelectorFilter';
import { cn } from '@/lib/utils';
import { Popover, PopoverContent, PopoverTrigger } from '@/shared/ui/popover';
import { Separator } from '@/shared/ui/separator';
import { ChevronDown, Layers3, ListOrdered, SlidersHorizontal, SortAsc } from 'lucide-react';
import { motion } from 'motion/react';
import React from 'react';

export const TaskViewSelector: React.FC = () => {
	const [open, setOpen] = React.useState(false);

	const { taskView, setTaskView, groupBy, setGroupBy, sortBy, setSortBy, sortOrder, setSortOrder } = useTaskView(
		state => state,
	);

	return (
		<Popover
			open={open}
			onOpenChange={setOpen}
		>
			<PopoverTrigger
				className={cn(
					'border-border-subtle bg-surface text-text-primary flex h-9 items-center gap-2 rounded-lg border px-3.5',
					'text-sm font-medium transition-colors',
					'hover:border-border-strong hover:bg-surface-hover',
					'focus-visible:ring-accent/40 focus-visible:ring-2 focus-visible:outline-none',
					open && 'border-border-strong bg-surface-hover',
				)}
			>
				<SlidersHorizontal className="text-text-muted size-4" />
				<span>View</span>
				<ChevronDown
					className={cn('text-text-subtle size-4 transition-transform duration-200', open && 'rotate-180')}
				/>
			</PopoverTrigger>

			<PopoverContent
				align="end"
				sideOffset={8}
				className="w-80 p-5 shadow-xl"
			>
				<div className="flex flex-col gap-5">
					<section className="flex flex-col gap-2.5">
						<span className="text-text-muted px-0.5 text-xs font-semibold tracking-wider uppercase">Layout</span>

						<div className="bg-canvas border-border-subtle grid grid-cols-2 gap-1 rounded-lg border p-1">
							{taskViewOptions.map(option => {
								const isActive = taskView === option.value;

								return (
									<button
										key={option.value}
										type="button"
										onClick={() => setTaskView(option.value)}
										className={cn(
											'relative flex h-9 items-center justify-center gap-2 rounded-md',
											'text-sm font-medium transition-colors',
											'focus-visible:ring-accent/40 focus-visible:ring-2 focus-visible:outline-none',
											isActive ? 'text-text-primary' : 'text-text-muted hover:text-text-primary',
										)}
									>
										{isActive && (
											<motion.span
												layoutId="task-view-active-pill"
												transition={{ type: 'spring', stiffness: 500, damping: 35 }}
												className="bg-surface-hover absolute inset-0 rounded-md"
											/>
										)}
										<option.icon className="relative z-10 size-4" />
										<span className="relative z-10">{option.label}</span>
									</button>
								);
							})}
						</div>
					</section>

					<Separator />

					<section className="flex flex-col gap-3.5">
						<TaskViewSelectorFilter
							title="Group by"
							icon={Layers3}
							value={groupBy}
							onChange={setGroupBy}
							options={taskGroupByOptions}
						/>

						<TaskViewSelectorFilter
							title="Sort by"
							icon={ListOrdered}
							value={sortBy}
							onChange={setSortBy}
							options={taskSortByOptions}
						/>

						<TaskViewSelectorFilter
							title="Order"
							icon={SortAsc}
							value={sortOrder}
							onChange={setSortOrder}
							options={taskSortOrderOptions}
						/>
					</section>
				</div>
			</PopoverContent>
		</Popover>
	);
};
