'use client';

import { settingsTabs } from '../config/settingsTabs';
import { cn } from '@/lib/utils';
import { Routes } from '@/shared/config/routes';
import { SidebarContent, SidebarHeader, useSidebar } from '@/shared/ui/sidebar';
import { ArrowLeft } from 'lucide-react';
import Link from 'next/link';
import { usePathname } from 'next/navigation';
import React from 'react';

export const SettingsSidebar: React.FC = () => {
	const pathname = usePathname();
	const { open, isMobile } = useSidebar();
	const isCollapsed = !open && !isMobile;

	return (
		<>
			<SidebarHeader className="border-border-subtle border-b">
				<Link
					href={Routes.TASKS}
					title={isCollapsed ? 'Back to app' : undefined}
					className={cn(
						'text-text-muted hover:bg-surface-hover hover:text-text-primary flex h-10 w-full items-center gap-3 rounded-lg px-3 text-sm font-medium transition-colors',
						isCollapsed && 'mx-auto size-10 justify-center p-0',
					)}
				>
					<ArrowLeft className="size-4 shrink-0" />
					{!isCollapsed && <span className="truncate">Back to app</span>}
				</Link>
			</SidebarHeader>

			<SidebarContent className="p-2.5">
				<nav
					aria-label="Settings navigation"
					className="flex flex-col gap-1"
				>
					{settingsTabs.map(tab => {
						const Icon = tab.icon;
						const isActive = pathname === tab.href;

						return (
							<Link
								key={tab.value}
								href={tab.href}
								title={isCollapsed ? tab.label : undefined}
								className={cn(
									'flex h-10 items-center gap-3 rounded-lg px-3 text-sm font-medium transition-colors',
									isActive
										? 'bg-surface-hover text-text-primary'
										: 'text-text-muted hover:bg-surface-hover hover:text-text-primary',
									isCollapsed && 'mx-auto size-10 justify-center p-0',
								)}
							>
								<Icon
									className={cn(
										'size-5 shrink-0 transition-colors',
										isActive ? 'text-text-primary' : 'text-text-subtle',
									)}
								/>
								{!isCollapsed && <span className="truncate">{tab.label}</span>}
							</Link>
						);
					})}
				</nav>
			</SidebarContent>
		</>
	);
};
