'use client';

import { navigation } from '../config/navigation';
import { cn } from '@/lib/utils';
import { useSidebar } from '@/shared/ui/sidebar';
import Link from 'next/link';
import { usePathname } from 'next/navigation';
import React from 'react';

export const SidebarNavigation: React.FC = () => {
	const { open, isMobile } = useSidebar();
	const isCollapsed = !open && !isMobile;
	const pathname = usePathname();

	return (
		<nav
			aria-label="Workspace navigation"
			className="flex flex-col gap-0.5"
		>
			{navigation.map(item => {
				const isActive = pathname.startsWith(item.href);

				return (
					<Link
						href={item.href}
						key={item.title}
						title={isCollapsed ? item.title : undefined}
						className={cn(
							'group/nav flex items-center gap-2.5 rounded-lg px-2.5 py-2 text-sm font-medium transition-colors',
							isActive
								? 'bg-surface-hover text-text-primary'
								: 'text-text-muted hover:bg-surface-hover hover:text-text-primary',
							isCollapsed && 'mx-auto size-9 justify-center p-0',
						)}
					>
						<item.icon
							className={cn(
								'size-4 shrink-0 transition-colors',
								isActive ? 'text-text-primary' : 'text-text-subtle group-hover/nav:text-text-primary',
							)}
						/>
						{!isCollapsed && <span className="truncate">{item.title}</span>}
					</Link>
				);
			})}
		</nav>
	);
};
