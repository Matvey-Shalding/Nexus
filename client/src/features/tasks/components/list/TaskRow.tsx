'use client';

import { DND_KIT_TYPES } from '../../config/dnd-kit';
import { ITask, ITaskGroupDefaultValues } from '../../types/Task';
import { formatGroupTitle } from '../../utils/formatGroupTitle';
import { List } from './List';
import { TaskLayout } from './TaskLayout';
import { cn } from '@/lib/utils';
import { CollisionPriority } from '@dnd-kit/abstract';
import { useDragOperation, useDroppable } from '@dnd-kit/react';
import { ChevronDown } from 'lucide-react';
import { AnimatePresence, motion } from 'motion/react';
import React from 'react';

interface Props {
	className?: string;
	id: string;
	title: string;
	tasks: ITask[];
	creationEnabled: boolean;
	defaultValues: ITaskGroupDefaultValues | null;
}

export const TaskRow: React.FC<Props> = ({ title, tasks, creationEnabled, defaultValues, id }) => {
	const { ref, isDropTarget } = useDroppable({
		id,
		type: DND_KIT_TYPES.COLUMN,
		accept: DND_KIT_TYPES.TASK,
		collisionPriority: CollisionPriority.Low,
		data: {
			defaults: defaultValues,
		},
		disabled: id === 'expired',
	});

	const [isGroupOpen, setIsGroupOpen] = React.useState(true);
	const { source } = useDragOperation();
	const { label, isOverdue } = formatGroupTitle(id, title);

	return (
		<div
			ref={ref}
			className="flex w-full flex-col"
		>
			<button
				type="button"
				onClick={() => setIsGroupOpen(prev => !prev)}
				className="border-border-subtle hover:bg-surface/40 flex w-full items-center justify-between border-b px-2 py-2.5 text-left transition-colors"
			>
				<div className="flex items-center gap-2">
					<ChevronDown
						className={cn(
							'text-text-subtle size-4 shrink-0 transition-transform duration-200',
							!isGroupOpen && '-rotate-90',
						)}
					/>
					<span className={cn('text-sm font-semibold', isOverdue ? 'text-danger/80' : 'text-text-primary')}>
						{label}
					</span>
					<span className="text-text-subtle text-xs tabular-nums">{tasks.length}</span>
				</div>
			</button>

			<AnimatePresence initial={false}>
				{isGroupOpen && (
					<motion.div
						style={{ overflow: 'hidden' }}
						initial={{ height: 0 }}
						animate={{ height: 'auto' }}
						transition={{ duration: 0.25, ease: 'easeOut' }}
						exit={{ height: 0 }}
						key="container"
					>
						<AnimatePresence initial={false}>
							{tasks.map(task => (
								<List.Task
									groupId={id}
									key={task.id}
									task={task}
								/>
							))}

							<AnimatePresence key={id}>
								{source && isDropTarget && source?.data.groupId != id && <TaskLayout isDropPreview />}
							</AnimatePresence>

							{creationEnabled && <List.AddTask defaultValues={defaultValues} />}
						</AnimatePresence>
					</motion.div>
				)}
			</AnimatePresence>
		</div>
	);
};
