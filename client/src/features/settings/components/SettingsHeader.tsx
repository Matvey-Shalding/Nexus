'use client';

import { settingsTabs } from '../config/settingsTabs';
import { cn } from '@/lib/utils';
import { Routes } from '@/shared/config/routes';
import Link from 'next/link';
import { usePathname } from 'next/navigation';
import React from 'react';

export const SettingsHeader: React.FC = () => {
	const pathname = usePathname();
	const activeTab = settingsTabs.find(tab => pathname === tab.href) ?? settingsTabs[0];

	return (
		<div className="space-y-5">
			<nav
				aria-label="Breadcrumb"
				className="flex items-center gap-2 text-sm"
			>
				<Link
					href={Routes.TASKS}
					className="text-text-muted hover:text-text-primary transition-colors"
				>
					Nexus
				</Link>
				<span
					aria-hidden="true"
					className="text-text-subtle"
				>
					/
				</span>
				<span className="text-text-subtle cursor-default">Settings</span>
				<span
					aria-hidden="true"
					className="text-text-subtle"
				>
					/
				</span>
				<span className="text-text-primary font-medium">{activeTab.label}</span>
			</nav>

			<div
				role="tablist"
				aria-label="Settings sections"
				className="border-border-subtle flex items-center gap-1 overflow-x-auto border-b"
			>
				{settingsTabs.map(tab => {
					const Icon = tab.icon;
					const isActive = pathname === tab.href;

					return (
						<Link
							key={tab.value}
							href={tab.href}
							role="tab"
							aria-selected={isActive}
							className={cn(
								'-mb-px inline-flex h-10 shrink-0 items-center gap-2 border-b-2 px-3.5 text-sm font-medium whitespace-nowrap transition-colors',
								isActive
									? 'border-accent text-text-primary'
									: 'text-text-muted hover:border-border-strong hover:text-text-primary border-transparent',
							)}
						>
							<Icon
								className={cn('size-4 shrink-0 transition-colors', isActive ? 'text-text-primary' : 'text-text-subtle')}
							/>
							<span>{tab.label}</span>
						</Link>
					);
				})}
			</div>
		</div>
	);
};
