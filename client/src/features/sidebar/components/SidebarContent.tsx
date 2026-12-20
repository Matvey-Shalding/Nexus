'use client';

import { SidebarNavigation } from './SidebarNavigation';
import { SidebarContent as Content, SidebarGroup } from '@/shared/ui/sidebar';
import React from 'react';

export const SidebarContent: React.FC = () => {
	return (
		<Content>
			<SidebarGroup className="p-2.5">
				<SidebarNavigation />
			</SidebarGroup>
		</Content>
	);
};
