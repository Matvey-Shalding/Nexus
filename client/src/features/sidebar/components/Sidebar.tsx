'use client';

import { SidebarContent } from './SidebarContent';
import { SidebarFooter } from './SidebarFooter';
import { SidebarHeader } from './SidebarHeader';
import { SettingsSidebar } from '@/features/settings/components/SettingsSidebar';
import { Routes } from '@/shared/config/routes';
import { Sidebar as CoreSidebar } from '@/shared/ui/sidebar';
import { usePathname } from 'next/navigation';
import React from 'react';

export function Sidebar() {
	const pathname = usePathname();
	const isSettings = pathname.startsWith(Routes.SETTINGS);

	return (
		<CoreSidebar collapsible="icon">
			{isSettings ? (
				<SettingsSidebar />
			) : (
				<>
					<SidebarHeader />
					<SidebarContent />
					<SidebarFooter />
				</>
			)}
		</CoreSidebar>
	);
}
