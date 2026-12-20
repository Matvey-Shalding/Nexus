'use client';

import { DND_KIT_TYPES } from '../../config/dnd-kit';
import { ITask, ITaskGroupDefaultValues } from '../../types/Task';
import { GroupHeader } from '../GroupHeader';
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

	return (
		<div
			ref={droppableRef}
			className={cn(
				'border-border-subtle bg-surface/40 flex h-fit w-80 shrink-0 flex-col space-y-3 rounded-xl border p-3.5 transition-colors',
				source && isDropTarget && source.data.groupId !== id && 'border-accent/40 bg-accent-subtle/30',
			)}
		>
			<div className="px-0.5 py-0.5">
				<GroupHeader
					id={id}
					title={title}
					count={tasks.length}
				/>
			</div>

			{(tasks.length > 0 || creationEnabled || (source && isDropTarget && source?.data.groupId != id)) && (
				<div className="flex flex-col gap-3">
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

						{creationEnabled && (
							<Board.AddTask
								groupId={id}
								defaultValues={defaultValues}
							/>
						)}
					</AnimatePresence>
				</div>
			)}
		</div>
	);
};
