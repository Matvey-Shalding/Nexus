'use client';

import { ITaskGroup } from '../../types/Task';
import { useAddTaskTrigger } from '../AddTaskTriggerContext';
import { Board } from './Board';
import React, { useEffect } from 'react';

interface Props {
	taskGroups: ITaskGroup[];
}

export const TaskView: React.FC<Props> = ({ taskGroups }) => {
	const { registerCreatableGroups } = useAddTaskTrigger();

	useEffect(() => {
		registerCreatableGroups(taskGroups.filter(group => group.creation.enabled).map(group => group.id));
	}, [taskGroups, registerCreatableGroups]);

	return (
		<div className="flex min-h-0 flex-1 items-start gap-5 overflow-x-auto pb-4">
			{taskGroups.map(taskGroup => (
				<Board.TaskColumn
					key={taskGroup.id}
					id={taskGroup.id}
					title={taskGroup.title}
					tasks={taskGroup.tasks}
					creationEnabled={taskGroup.creation.enabled}
					defaultValues={taskGroup.creation.defaults}
				/>
			))}
		</div>
	);
};
