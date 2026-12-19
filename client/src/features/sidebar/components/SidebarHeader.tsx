'use client';

import { Routes } from '@/shared/config/routes';
import { Logo } from '@/shared/ui/logo';
import { SidebarHeader as Header, useSidebar } from '@/shared/ui/sidebar';
import Link from 'next/link';
import React from 'react';

export const SidebarHeader: React.FC = () => {
	const { open, isMobile } = useSidebar();
	const isCollapsed = !open && !isMobile;

	return (
		<Header className="border-border-subtle border-b">
			<Link
				href={Routes.TASKS}
				className={
					isCollapsed
						? 'flex size-9 items-center justify-center rounded-lg transition-opacity hover:opacity-90'
						: 'flex items-center rounded-lg px-1.5 py-1 transition-opacity hover:opacity-90'
				}
			>
				<Logo showText={!isCollapsed} />
			</Link>
		</Header>
	);
};
