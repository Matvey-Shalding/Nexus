'use client';

import { DND_KIT_TYPES } from '../../config/dnd-kit';
import { ITask, ITaskGroupDefaultValues } from '../../types/Task';
import { formatGroupTitle } from '../../utils/formatGroupTitle';
import { Board } from './Board';
import { TaskLayout } from './TaskLayout';
import { cn } from '@/lib/utils';
import { CollisionPriority } from '@dnd-kit/abstract';
import { useDragOperation, useDroppable } from '@dnd-kit/react';
import { AnimatePresence } from 'motion/react';
import React from 'react';

interface Props {
	className?: string;
	id: string;
	title: string;
	tasks: ITask[];
	creationEnabled: boolean;
	defaultValues: ITaskGroupDefaultValues | null;
}

export const TaskColumn: React.FC<Props> = ({ title, tasks, creationEnabled, defaultValues, id }) => {
	const { ref: droppableRef, isDropTarget } = useDroppable({
		id,
		type: DND_KIT_TYPES.COLUMN,
		accept: DND_KIT_TYPES.TASK,
		collisionPriority: CollisionPriority.Low,
		data: {
			defaults: defaultValues,
		},
		disabled: id === 'expired',
	});

	const { source } = useDragOperation();
	const { label, isOverdue } = formatGroupTitle(id, title);

	return (
		<div
			className={cn(
				'border-border-subtle bg-surface/40 flex min-w-72 flex-1 flex-col gap-3 rounded-xl border p-3 transition-colors',
				source && isDropTarget && source.data.groupId !== id && 'border-accent/40 bg-accent-subtle/30',
			)}
		>
			<div className="flex items-center justify-between px-1 py-0.5">
				<div className="flex items-center gap-2">
					<span className={cn('text-sm font-semibold', isOverdue ? 'text-danger/80' : 'text-text-primary')}>
						{label}
					</span>
					<span className="text-text-subtle text-xs tabular-nums">{tasks.length}</span>
				</div>
			</div>

			<div
				ref={droppableRef}
				className="flex min-h-24 flex-1 flex-col gap-2.5"
			>
				<AnimatePresence initial={false}>
					{tasks.map(task => (
						<Board.Task
							groupId={id}
							key={task.id}
							task={task}
						/>
					))}

					<AnimatePresence key={id}>
						{source && isDropTarget && source?.data.groupId != id && <TaskLayout isDropPreview />}
					</AnimatePresence>

					{creationEnabled && <Board.AddTask defaultValues={defaultValues} />}
				</AnimatePresence>
			</div>
		</div>
	);
};
