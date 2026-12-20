'use client';

import { navigation } from '../config/navigation';
import { LogoutDialog } from './LogoutDialog';
import { UserInfo } from './UserInfo';
import { cn } from '@/lib/utils';
import { Routes } from '@/shared/config/routes';
import {
	DropdownMenu,
	DropdownMenuContent,
	DropdownMenuGroup,
	DropdownMenuItem,
	DropdownMenuLabel,
	DropdownMenuSeparator,
	DropdownMenuTrigger,
} from '@/shared/ui/dropdown-menu';
import { Logo } from '@/shared/ui/logo';
import { ChevronDown, LogOut, Settings } from 'lucide-react';
import Link from 'next/link';
import { usePathname, useRouter, useSearchParams } from 'next/navigation';
import React, { Suspense, useEffect, useState } from 'react';

function TelegramConnectRedirect() {
	const searchParams = useSearchParams();
	const router = useRouter();
	const shouldConnectTelegram = searchParams.get('connect') === 'telegram';

	useEffect(() => {
		if (shouldConnectTelegram) {
			router.replace(Routes.SETTINGS_TELEGRAM);
		}
	}, [router, shouldConnectTelegram]);

	return null;
}

export const TopNavbar: React.FC = () => {
	const pathname = usePathname();
	const router = useRouter();
	const [dropdownOpen, setDropdownOpen] = useState(false);
	const [isDialogOpen, setIsDialogOpen] = useState(false);

	return (
		<header className="bg-sidebar border-border-subtle sticky top-0 z-30 flex h-14 w-full shrink-0 items-center justify-between border-b px-6">
			<Suspense fallback={null}>
				<TelegramConnectRedirect />
			</Suspense>

			<div className="flex min-w-0 items-center">
				<Link
					href={Routes.TASKS}
					className="flex shrink-0 items-center rounded-lg py-1 transition-opacity hover:opacity-90"
				>
					<Logo showText />
				</Link>

				<span
					aria-hidden="true"
					className="bg-border-subtle mx-4 h-5 w-px shrink-0"
				/>

				<nav
					aria-label="Primary navigation"
					className="flex items-center gap-1"
				>
					{navigation.map(item => {
						const isActive =
							pathname.startsWith(item.href) ||
							(item.href === Routes.TASKS && (pathname === Routes.DASHBOARD || pathname === Routes.KANBAN));

						return (
							<Link
								key={item.title}
								href={item.href}
								className={cn(
									'inline-flex h-9 items-center gap-2 rounded-lg px-3 text-sm font-medium transition-colors',
									isActive
										? 'bg-surface-hover text-text-primary'
										: 'text-text-muted hover:bg-surface-hover/60 hover:text-text-primary',
								)}
							>
								<item.icon
									className={cn(
										'size-4 shrink-0 transition-colors',
										isActive ? 'text-text-primary' : 'text-text-subtle',
									)}
								/>
								<span>{item.title}</span>
							</Link>
						);
					})}
				</nav>
			</div>

			<div className="flex shrink-0 items-center">
				<DropdownMenu
					open={dropdownOpen}
					onOpenChange={setDropdownOpen}
				>
					<DropdownMenuTrigger className="hover:bg-surface-hover flex h-9 items-center gap-2.5 rounded-lg px-2.5 transition-colors outline-none">
						<UserInfo
							showDetails={false}
							avatarClassName="size-7"
						/>
						<ChevronDown
							className={cn(
								'text-text-subtle size-4 shrink-0 transition-transform duration-200',
								dropdownOpen && 'rotate-180',
							)}
						/>
					</DropdownMenuTrigger>
					<DropdownMenuContent
						className="min-w-60"
						side="bottom"
						align="end"
						sideOffset={8}
					>
						<DropdownMenuLabel className="p-0 font-normal">
							<UserInfo
								className="px-2.5 py-2"
								showDetails
							/>
						</DropdownMenuLabel>
						<DropdownMenuSeparator />
						<DropdownMenuGroup>
							<DropdownMenuItem
								className="py-2"
								onClick={() => router.push(Routes.SETTINGS_PROFILE)}
							>
								<Settings />
								<span>Settings</span>
							</DropdownMenuItem>
						</DropdownMenuGroup>
						<DropdownMenuSeparator />
						<DropdownMenuItem
							className="py-2"
							variant="destructive"
							onClick={() => setIsDialogOpen(true)}
						>
							<LogOut />
							<span>Log out</span>
						</DropdownMenuItem>
					</DropdownMenuContent>
				</DropdownMenu>

				<LogoutDialog
					isDialogOpen={isDialogOpen}
					setIsDialogOpen={setIsDialogOpen}
				/>
			</div>
		</header>
	);
};
