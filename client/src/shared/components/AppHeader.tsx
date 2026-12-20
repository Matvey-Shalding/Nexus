'use client';

import { useAppHeader } from '@/shared/components/AppHeaderContext';
import { Routes } from '@/shared/config/routes';
import {
	Breadcrumb,
	BreadcrumbItem,
	BreadcrumbLink,
	BreadcrumbList,
	BreadcrumbPage,
	BreadcrumbSeparator,
} from '@/shared/ui/breadcrumb';
import { Separator } from '@/shared/ui/separator';
import { SidebarTrigger } from '@/shared/ui/sidebar';
import Link from 'next/link';
import { usePathname } from 'next/navigation';
import React from 'react';

interface Crumb {
	label: string;
	href?: string;
}

const SETTINGS_LABELS: Record<string, string> = {
	[Routes.SETTINGS_PROFILE]: 'Profile',
	[Routes.SETTINGS_APPEARANCE]: 'Appearance',
	[Routes.SETTINGS_AI]: 'AI',
	[Routes.SETTINGS_TELEGRAM]: 'Telegram',
};

function getBreadcrumbs(pathname: string): Crumb[] {
	if (pathname.startsWith(Routes.TASKS) || pathname === Routes.DASHBOARD || pathname === Routes.KANBAN) {
		return [{ label: 'Tasks' }];
	}

	if (pathname.startsWith(Routes.SETTINGS)) {
		const section = SETTINGS_LABELS[pathname];
		if (section) {
			return [{ label: 'Settings', href: Routes.SETTINGS_PROFILE }, { label: section }];
		}
		return [{ label: 'Settings' }];
	}

	const segment = pathname.split('/').filter(Boolean).pop();
	if (!segment) {
		return [{ label: 'Tasks' }];
	}

	return [
		{
			label: segment.replace(/-/g, ' ').replace(/\b\w/g, char => char.toUpperCase()),
		},
	];
}

export const AppHeader: React.FC = () => {
	const pathname = usePathname();
	const { setActionsContainer } = useAppHeader();
	const crumbs = getBreadcrumbs(pathname);

	return (
		<header className="border-border-subtle bg-canvas/90 sticky top-0 z-20 flex h-14 shrink-0 items-center justify-between gap-4 border-b px-6 backdrop-blur-sm">
			<div className="flex min-w-0 items-center gap-3">
				<SidebarTrigger className="text-text-muted hover:bg-surface-hover hover:text-text-primary size-9 rounded-lg [&_svg]:size-5" />
				<Separator
					orientation="vertical"
					className="h-5"
				/>
				<Breadcrumb>
					<BreadcrumbList className="gap-2 text-base sm:gap-2">
						{crumbs.map((crumb, index) => {
							const isLast = index === crumbs.length - 1;

							return (
								<React.Fragment key={crumb.label}>
									<BreadcrumbItem>
										{isLast || !crumb.href ? (
											<BreadcrumbPage className="text-text-primary text-base font-semibold">
												{crumb.label}
											</BreadcrumbPage>
										) : (
											<BreadcrumbLink
												className="text-text-muted hover:text-text-primary text-base font-medium"
												render={<Link href={crumb.href} />}
											>
												{crumb.label}
											</BreadcrumbLink>
										)}
									</BreadcrumbItem>
									{!isLast && <BreadcrumbSeparator className="text-text-subtle [&>svg]:size-4" />}
								</React.Fragment>
							);
						})}
					</BreadcrumbList>
				</Breadcrumb>
			</div>

			<div
				ref={setActionsContainer}
				className="flex shrink-0 items-center gap-2.5"
			/>
		</header>
	);
};
