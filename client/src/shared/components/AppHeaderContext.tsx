'use client';

import React, { createContext, useContext, useState } from 'react';
import { createPortal } from 'react-dom';

interface AppHeaderContextValue {
	actionsContainer: HTMLDivElement | null;
	setActionsContainer: React.Dispatch<React.SetStateAction<HTMLDivElement | null>>;
}

const AppHeaderContext = createContext<AppHeaderContextValue | null>(null);

export const AppHeaderProvider: React.FC<{ children: React.ReactNode }> = ({ children }) => {
	const [actionsContainer, setActionsContainer] = useState<HTMLDivElement | null>(null);

	return (
		<AppHeaderContext.Provider value={{ actionsContainer, setActionsContainer }}>{children}</AppHeaderContext.Provider>
	);
};

export function useAppHeader() {
	const context = useContext(AppHeaderContext);
	if (!context) {
		throw new Error('useAppHeader must be used within an AppHeaderProvider.');
	}
	return context;
}

export const AppHeaderActions: React.FC<{ children: React.ReactNode }> = ({ children }) => {
	const { actionsContainer } = useAppHeader();

	if (!actionsContainer) {
		return null;
	}

	return createPortal(children, actionsContainer);
};
