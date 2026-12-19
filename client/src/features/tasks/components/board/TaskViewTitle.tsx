import React from 'react';

export const TaskViewTitle: React.FC = () => {
	return (
		<div className="border-border-subtle text-text-subtle grid w-full grid-cols-12 items-center gap-2 border-b px-2 py-2 text-xs font-medium">
			<span className="col-span-7 pl-11">Task</span>
			<span className="col-span-2 px-2">Due date</span>
			<span className="col-span-2 px-2">Priority</span>
			<span className="col-span-1" />
		</div>
	);
};
