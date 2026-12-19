'use client';

import React, { createContext, useContext, useEffect, useState } from 'react';

interface AppHeaderContextValue {
	actions: React.ReactNode;
	setActions: React.Dispatch<React.SetStateAction<React.ReactNode>>;
}

const AppHeaderContext = createContext<AppHeaderContextValue | null>(null);

export const AppHeaderProvider: React.FC<{ children: React.ReactNode }> = ({ children }) => {
	const [actions, setActions] = useState<React.ReactNode>(null);

	return <AppHeaderContext.Provider value={{ actions, setActions }}>{children}</AppHeaderContext.Provider>;
};

export function useAppHeader() {
	const context = useContext(AppHeaderContext);
	if (!context) {
		throw new Error('useAppHeader must be used within an AppHeaderProvider.');
	}
	return context;
}

export const AppHeaderActions: React.FC<{ children: React.ReactNode }> = ({ children }) => {
	const { setActions } = useAppHeader();

	useEffect(() => {
		setActions(children);
		return () => setActions(null);
	}, [children, setActions]);

	return null;
};
