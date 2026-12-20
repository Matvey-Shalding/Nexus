'use client';

import React, { createContext, useCallback, useContext, useRef, useState } from 'react';

interface PendingNewTask {
	groupId: string;
	nonce: number;
}

interface AddTaskTriggerContextValue {
	pendingNewTask: PendingNewTask | null;
	registerCreatableGroups: (groupIds: string[]) => void;
	triggerNewTask: () => void;
	canCreateTask: boolean;
}

const AddTaskTriggerContext = createContext<AddTaskTriggerContextValue | null>(null);

const PREFERRED_GROUP_ORDER = ['today', 'no_date'];

export const AddTaskTriggerProvider: React.FC<{ children: React.ReactNode }> = ({ children }) => {
	const [creatableGroupIds, setCreatableGroupIds] = useState<string[]>([]);
	const [pendingNewTask, setPendingNewTask] = useState<PendingNewTask | null>(null);
	const nonceRef = useRef(0);

	const registerCreatableGroups = useCallback((groupIds: string[]) => {
		setCreatableGroupIds(prev => {
			if (prev.length === groupIds.length && prev.every((id, index) => id === groupIds[index])) {
				return prev;
			}
			return groupIds;
		});
	}, []);

	const triggerNewTask = useCallback(() => {
		if (creatableGroupIds.length === 0) {
			return;
		}

		const preferred = PREFERRED_GROUP_ORDER.find(id => creatableGroupIds.includes(id)) ?? creatableGroupIds[0];
		nonceRef.current += 1;
		setPendingNewTask({ groupId: preferred, nonce: nonceRef.current });
	}, [creatableGroupIds]);

	return (
		<AddTaskTriggerContext.Provider
			value={{
				pendingNewTask,
				registerCreatableGroups,
				triggerNewTask,
				canCreateTask: creatableGroupIds.length > 0,
			}}
		>
			{children}
		</AddTaskTriggerContext.Provider>
	);
};

export function useAddTaskTrigger() {
	const context = useContext(AddTaskTriggerContext);
	if (!context) {
		throw new Error('useAddTaskTrigger must be used within an AddTaskTriggerProvider.');
	}
	return context;
}
