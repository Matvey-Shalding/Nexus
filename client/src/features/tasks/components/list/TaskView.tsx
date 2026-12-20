'use client';

import { ITaskGroup } from '../../types/Task';
import { useAddTaskTrigger } from '../AddTaskTriggerContext';
import { List } from './List';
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
		<div className="flex flex-col">
			<List.TaskViewTitle />
			<div className="mt-6 flex w-full flex-col space-y-8">
				{taskGroups.map(taskGroup => (
					<List.TaskRow
						key={taskGroup.id}
						id={taskGroup.id}
						title={taskGroup.title}
						tasks={taskGroup.tasks}
						creationEnabled={taskGroup.creation.enabled}
						defaultValues={taskGroup.creation.defaults}
					/>
				))}
			</div>
		</div>
	);
};
