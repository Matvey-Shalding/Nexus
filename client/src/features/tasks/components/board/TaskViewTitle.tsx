import React from 'react';

export const TaskViewTitle: React.FC = () => {
	return (
		<div className="border-border-subtle text-text-subtle grid w-full grid-cols-12 items-center gap-4 border-b px-3 pb-3 text-xs font-semibold tracking-wider uppercase">
			<span className="col-span-6 pl-16">Task</span>
			<span className="col-span-3 px-2.5">Due date</span>
			<span className="col-span-2 px-2.5">Priority</span>
			<span className="col-span-1" />
		</div>
	);
};
