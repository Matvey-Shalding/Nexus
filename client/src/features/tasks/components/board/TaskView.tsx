import { ITaskGroup } from '../../types/Task';
import { Board } from './Board';
import React from 'react';

interface Props {
	taskGroups: ITaskGroup[];
}

export const TaskView: React.FC<Props> = ({ taskGroups }) => {
	return (
		<div className="flex min-h-0 flex-1 items-start gap-4 overflow-x-auto pb-4">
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
